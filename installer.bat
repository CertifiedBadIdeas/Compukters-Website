@echo off
setlocal DisableDelayedExpansion
set "CPK_SCRIPT=%~f0"
"%SystemRoot%\System32\WindowsPowerShell\v1.0\powershell.exe" -NoProfile -Command "$source = [IO.File]::ReadAllText($env:CPK_SCRIPT); & ([scriptblock]::Create(($source -split '(?m)^# Installer\r?$',2)[1]))"
set "result=%errorlevel%"
pause
exit /b %result%

# Installer
$ErrorActionPreference = 'Stop'
$root = Split-Path -LiteralPath $env:CPK_SCRIPT
$mods = Join-Path $root 'mods'
$plan = ConvertFrom-Json @'
{{plan}}
'@
$embedded = ConvertFrom-Json @'
{{catalog}}
'@
$plan = @($plan | Where-Object { $_ })
$automatic = $plan.Count -eq 0
Add-Type -AssemblyName System.IO.Compression.FileSystem

function Read-Mod($path) {
    $jar = [IO.Compression.ZipFile]::OpenRead($path)
    try {
        $entry = $jar.GetEntry('META-INF/neoforge.mods.toml')
        if (!$entry) { $entry = $jar.GetEntry('META-INF/mods.toml') }
        if (!$entry) { return }
        $reader = [IO.StreamReader]::new($entry.Open())
        try { $metadata = $reader.ReadToEnd() } finally { $reader.Dispose() }
        $sections = @([regex]::Matches($metadata, '(?ms)^\s*\[\[mods\]\](.*?)(?=^\s*\[|\z)'))
        foreach ($section in $sections) {
            $id = [regex]::Match($section.Value, '(?m)^\s*modId\s*=\s*["'']([^"'']+)').Groups[1].Value
            if ($id -match '^compukters(_|$)' -and $sections.Count -gt 1) { throw "Review multi-mod JAR manually: $path" }
            $version = [regex]::Match($section.Value, '(?m)^\s*version\s*=\s*["'']([^"'']+)').Groups[1].Value
            if ($version -like '*file.jarVersion*') {
                $manifest = $jar.GetEntry('META-INF/MANIFEST.MF')
                if ($manifest) {
                    $reader = [IO.StreamReader]::new($manifest.Open())
                    try {
                        $version = [regex]::Match($reader.ReadToEnd(), '(?m)^Implementation-Version: (.+)$').Groups[1].Value.Trim()
                    } finally { $reader.Dispose() }
                }
            }
            [pscustomobject]@{ id=$id; version=$version; path=$path }
            if ($id -eq 'aeronautics_bundled') {
                $nested = $jar.GetEntry('META-INF/jarjar/metadata.json')
                if (!$nested) { continue }
                $reader = [IO.StreamReader]::new($nested.Open())
                try { $bundle = ConvertFrom-Json $reader.ReadToEnd() } finally { $reader.Dispose() }
                foreach ($part in $bundle.jars) {
                    if ($part.identifier.artifact -eq "simulated-neoforge-$mc" -and $jar.GetEntry($part.path)) {
                        [pscustomobject]@{ id='simulated'; version=$part.version.artifactVersion; path=$path }
                    }
                }
            }
        }
    } finally { $jar.Dispose() }
}

function Compare-Release($left, $right) {
    $parts = @()
    foreach ($value in $left,$right) {
        if ($value -notmatch '^(\d+\.\d+(?:\.\d+){0,2})(-SNAPSHOT)?(?:-mc[\d.]+)?$') { return }
        $numbers = $Matches[1].Split('.')
        $parts += [version](($numbers + @('0','0'))[0..3] -join '.')
    }
    $delta = $parts[0].CompareTo($parts[1])
    if ($delta -eq 0) { return [int]($right -like '*-SNAPSHOT') - [int]($left -like '*-SNAPSHOT') }
    return $delta
}

function Test-Range($value, $range) {
    if (!$range -or $range.Length -lt 3) { return $false }
    $bounds = $range.Substring(1, $range.Length-2).Split(',')
    if ($bounds.Count -eq 1) { return (Compare-Release $value $bounds[0]) -eq 0 }
    if ($bounds.Count -ne 2) { return $false }
    if ($bounds[0]) {
        $low = Compare-Release $value $bounds[0]
        if ($null -eq $low -or $low -lt 0 -or ($low -eq 0 -and $range.StartsWith('('))) { return $false }
    }
    if ($bounds[1]) {
        $high = Compare-Release $value $bounds[1]
        if ($null -eq $high -or $high -gt 0 -or ($high -eq 0 -and $range.EndsWith(')'))) { return $false }
    }
    return $true
}

function Check-Dependencies($dependencies, $coreVersion) {
    foreach ($dep in $dependencies) {
        $id = $dep.modId
        if ($id -eq 'neoforge') { continue }
        if ($id -eq 'minecraft') { $actual = $mc }
        elseif ($id -eq 'compukters') { $actual = $coreVersion }
        else {
            $found = @($installed | Where-Object { $_.id -eq $id })
            if ($found.Count -ne 1) {
                "Expected one $id $($dep.versionRange), found $($found.Count)"
                continue
            }
            $actual = $found[0].version
        }
        if (!(Test-Range $actual $dep.versionRange)) {
            "$id $actual does not match $($dep.versionRange)"
        }
    }
}

function Get-Catalog($url) {
    Invoke-RestMethod -Uri $url -TimeoutSec 12 -UseBasicParsing -Headers @{'Cache-Control'='no-cache'}
}

function Get-MinecraftVersion {
    $games = @()
    $log = Join-Path (Join-Path $root 'logs') 'latest.log'
    if (Test-Path -LiteralPath $log) {
        $head = (Get-Content -LiteralPath $log -TotalCount 3000) -join [Environment]::NewLine
        if ($head -match 'NeoForge mod loading, version [^,]+, for MC ([0-9.]+)') { $games += $Matches[1] }
        if ($head -match '--fml.mcVersion[, =]+([0-9.]+)') { $games += $Matches[1] }
        if ($head -match '(?m)^\s*Minecraft ([0-9.]+) \(minecraft\)') { $games += $Matches[1] }
    }
    foreach ($dir in @($root, (Split-Path -Parent $root))) {
        if (!$dir -or ($dir -ne $root -and (Split-Path -Leaf $root) -notin 'minecraft','.minecraft')) { continue }
        $pack = Join-Path $dir 'mmc-pack.json'
        if (Test-Path -LiteralPath $pack) {
            $components = (Get-Content -LiteralPath $pack -Raw | ConvertFrom-Json).components
            $games += ($components | Where-Object { $_.uid -eq 'net.minecraft' }).version
            break
        }
    }
    $curse = Join-Path $root 'minecraftinstance.json'
    if (Test-Path -LiteralPath $curse) {
        $instance = Get-Content -LiteralPath $curse -Raw | ConvertFrom-Json
        $games += $instance.gameVersion
    }
    $versions = @($games | Where-Object { $_ } | Select-Object -Unique)
    if ($versions.Count -gt 1) {
        throw "Conflicting Minecraft versions: $($versions -join ', '). Launch the correct profile and retry."
    }
    $game = $versions[0]
    if (!$game) {
        $game = (Read-Host 'Minecraft version (Enter to cancel)').Trim()
        if (!$game) { exit 0 }
    }
    if ($game -notin '1.21.1','26.1.2') { throw "Unsupported Minecraft $game" }
    return $game
}

function Select-Addons($items) {
    if (!$items.Count) { Write-Host 'No compatible addons found. Core only.'; return }
    for ($i = 0; $i -lt $items.Count; $i++) {
        $entry = $items[$i]
        $current = @($installed | Where-Object { $_.id -eq $entry.id })
        $label = if ($current.Count) { " (installed: $($current.version -join ', '))" } else { '' }
        Write-Host ("{0,3}) {1} {2}{3}" -f ($i+1),$entry.id.Substring(11),$entry.version,$label)
    }
    Write-Host 'Select: 1 3-5 | Exclude: ^2 ^4-6 | Enter: all | 0: core only | q: cancel'
    while ($true) {
        $text = (Read-Host 'Addons').Trim()
        if ($text -eq 'q') { exit 0 }
        if ($text -eq '0') { return }
        if (!$text) { return $items }
        $include = @{}
        $exclude = @{}
        $valid = $true
        foreach ($token in ($text -split '[,\s]+')) {
            if ($token -notmatch '^(\^?)([1-9]\d{0,5})(?:-([1-9]\d{0,5}))?$') { $valid = $false; break }
            $first = [int]$Matches[2]
            $last = if ($Matches[3]) { [int]$Matches[3] } else { $first }
            if ($last -lt $first -or $last -gt $items.Count) { $valid = $false; break }
            foreach ($number in $first..$last) {
                if ($Matches[1]) { $exclude[$number] = $true } else { $include[$number] = $true }
            }
        }
        if (!$valid) { Write-Warning 'Invalid selection. Check the numbers and ranges.'; continue }
        for ($i = 1; $i -le $items.Count; $i++) {
            if ((!$include.Count -or $include[$i]) -and !$exclude[$i]) { $items[$i-1] }
        }
        return
    }
}

function Find-Updates {
    $site = $embedded
    try {
        $remote = Get-Catalog 'https://certifiedbadideas.github.io/Compukters-Website/index.json'
        if ($remote.core | Where-Object { $_.jars.$mc }) { $site = $remote }
    } catch { Write-Warning 'Core catalog unavailable. Using embedded versions.' }
    $line = ($core.version.Split('.')[0..1] -join '.') + '.'
    $candidate = $core
    foreach ($release in $site.core) {
        $file = $release.jars.$mc
        if (!$file -or $release.version -notmatch '^\d+\.\d+\.\d+$') { continue }
        if ((Compare-Release $release.version $candidate.version) -le 0) { continue }
        if (!$automatic -and !$release.version.StartsWith($line)) {
            Write-Host "New Compukters line $($release.version) available. Select it in the website builder."
            continue
        }
        $name = "compukters-$mc-neoforge-$($release.version).jar"
        if ($file.name -ne $name -or $file.sha256 -notmatch '^[a-f0-9]{64}$') { continue }
        if ($file.url -ne "https://github.com/CertifiedBadIdeas/Compukters/releases/download/v$($release.version)/$name") { continue }
        $candidate = [pscustomobject]@{id='compukters'; version=$release.version; name=$name; url=$file.url; sha256=$file.sha256}
    }
    if ($candidate.version -eq '0.0.0') { throw "No verified Compukters release for Minecraft $mc." }
    $line = ($candidate.version.Split('.')[0..1] -join '.') + '.'
    $rows = @($site.addons | Where-Object { $_ })
    if ($automatic -or $plan.Count -gt 1) {
        try {
            $feed = Get-Catalog 'https://raw.githubusercontent.com/CertifiedBadIdeas/Compukters-Addons/catalog/addons.json'
            if ($feed.schema -ne 1) { throw 'Unsupported catalog' }
            $rows = $feed.addons
        } catch { Write-Warning 'Addon catalog unavailable. Using saved release data.' }
    }
    $result = @($candidate)
    $wanted = $plan
    if ($automatic) {
        $wanted = foreach ($key in ($rows.id | Sort-Object -Unique)) {
            if ($key -match '^[a-z0-9_-]+$') {
                [pscustomobject]@{id="compukters_$key"; version='0.0'; pinned=$false}
            }
        }
    }
    foreach ($item in $wanted) {
        if ($item.id -eq 'compukters') { continue }
        $best = $item
        foreach ($row in $rows) {
            if ($item.pinned -or "compukters_$($row.id)" -ne $item.id -or $row.minecraft -ne $mc) { continue }
            if ($row.version -notmatch '^\d+\.\d+$' -or (Compare-Release $row.version $best.version) -le 0) { continue }
            if (!$row.core.StartsWith($line) -or $row.tag -notmatch '^v\d{4}\.\d{2}\.\d+$') { continue }
            $file = $row.files.production
            if ($file.name -notmatch '^compukters-[a-zA-Z0-9._+-]+\.jar$' -or $file.sha256 -notmatch '^[a-f0-9]{64}$') { continue }
            if ($file.url -ne "https://github.com/CertifiedBadIdeas/Compukters-Addons/releases/download/$($row.tag)/$($file.name)") { continue }
            $deps = @($row.dependencies | Where-Object { $_.type -eq 'required' })
            if ($automatic -and !($deps | Where-Object { $_.modId -notin 'minecraft','compukters','neoforge' })) { continue }
            if ('compukters' -notin $deps.modId -or (Check-Dependencies $deps $candidate.version)) { continue }
            $best = [pscustomobject]@{id=$item.id; version=$row.version; name=$file.name; url=$file.url; sha256=$file.sha256; dependencies=$deps}
        }
        if (!$automatic -or $best.version -ne '0.0') { $result += $best }
    }
    return $result
}

if (![IO.Directory]::Exists($mods)) {
    if ((Split-Path -Leaf $root) -eq '.minecraft' -or (Test-Path -LiteralPath (Join-Path $root 'logs')) -or !$env:APPDATA) {
        throw "Missing mods folder in $root."
    }
    $default = Join-Path $env:APPDATA '.minecraft'
    if (![IO.Directory]::Exists((Join-Path $default 'mods'))) { throw 'No mods folder found. Place this BAT beside mods.' }
    if ((Read-Host "Use $default instead? [y/N]") -ne 'y') { exit 0 }
    $root = $default
    $mods = Join-Path $root 'mods'
}
Write-Host "Minecraft folder: $root"
$lock = [IO.FileStream]::new((Join-Path $root '.compukters-install.lock'), 'OpenOrCreate', 'ReadWrite', 'None', 4096, 'DeleteOnClose')
try {
    $jars = @(Get-ChildItem -LiteralPath $mods -Filter '*.jar' -File -Force)
    if (!$jars.Count) { throw 'The mods folder has no JARs. Install your mods first.' }
    $mc = Get-MinecraftVersion
    Write-Host "Minecraft $mc"
    if (!$automatic -and $plan[0].minecraft -ne $mc) { throw 'This build targets a different Minecraft version.' }
    $installed = @($jars | ForEach-Object { Read-Mod $_.FullName })
    if (!$installed.Count) { throw 'No supported mod metadata found in the JARs.' }
    $detected = @($installed.id | Sort-Object -Unique)
    Write-Host "Detected $($detected.Count) mod IDs."
    $core = if ($automatic) { [pscustomobject]@{version='0.0.0'} } else { $plan[0] }
    [Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
    $updates = @(Find-Updates)
    if ($automatic) {
        Write-Host "Compukters $($updates[0].version)"
        $choices = @($updates | Select-Object -Skip 1)
        $plan = @($updates[0]) + @(Select-Addons $choices)
    } else {
        $changed = $false
        for ($i = 0; $i -lt $plan.Count; $i++) {
            if ($plan[$i].version -ne $updates[$i].version) {
                Write-Host "Update available: $($plan[$i].id) $($plan[$i].version) -> $($updates[$i].version)"
                $changed = $true
            }
        }
        if ($changed -and (Read-Host 'Use proposed versions? [y/N]') -eq 'y') { $plan = $updates }
    }
    $issues = @()
    foreach ($item in $plan) {
        $issues += @(Check-Dependencies $item.dependencies $plan[0].version)
    }
    if ($issues.Count) {
        $issues | Sort-Object -Unique | ForEach-Object { Write-Warning $_ }
        throw 'Resolve dependency issues before installing.'
    }
    $replace = @()
    $download = @()
    foreach ($item in $plan) {
        $target = Join-Path $mods $item.name
        $matchesForId = @($installed | Where-Object { $_.id -eq $item.id })
        if ((Test-Path -LiteralPath $target) -and $target -notin $matchesForId.path) {
            throw "Destination occupied by an unknown file: $target"
        }
        $verified = $false
        foreach ($old in $matchesForId) {
            if (!$verified -and (Get-FileHash -LiteralPath $old.path -Algorithm SHA256).Hash -eq $item.sha256) {
                Write-Host "Already installed: $($old.path)"
                $verified = $true
            } else {
                Write-Host "Replace $($old.id) $($old.version) -> $($item.version)  [$($old.path)]"
                $replace += $old.path
            }
        }
        if (!$verified) {
            Write-Host "Install $($item.name)"
            $download += $item
        }
    }
    foreach ($old in $installed) {
        if ($old.id -like 'compukters_*' -and $old.id -notin $plan.id) {
            Write-Host "Outside selection, kept: $($old.id) $($old.version)"
        }
    }
    if (!$download.Count -and !$replace.Count) { Write-Host 'Already up to date.'; exit 0 }
    if (!$replace.Count -and (Read-Host 'Install listed JARs? [y/N]') -ne 'y') { exit 0 }
    $archive = $false
    if ($replace.Count) {
        Write-Host '1  Replace without keeping old files'
        Write-Host '2  Archive old files in a ZIP and replace'
        Write-Host '3  Cancel all changes'
        $choice = Read-Host 'Choose [3]'
        if ($choice -notin '1','2') { Write-Host 'Cancelled. No JARs changed.'; exit 0 }
        $archive = $choice -eq '2'
    }

    $run = [Guid]::NewGuid().ToString()
    $stage = Join-Path $root ('.compukters-' + $run)
    $backup = Join-Path $stage 'previous'
    $archives = Join-Path $root 'compukters-backups'
    [void][IO.Directory]::CreateDirectory($stage)
    $recovering = $false
    $moved = @()
    $added = @()
    try {
        foreach ($item in $download) {
            $file = Join-Path $stage $item.name
            $client = New-Object Net.WebClient
            try { $client.DownloadFile($item.url, $file) } finally { $client.Dispose() }
            if ((Get-FileHash -LiteralPath $file -Algorithm SHA256).Hash -ne $item.sha256) {
                throw "SHA-256 mismatch: $file"
            }
            $metadata = Read-Mod $file
            if ($metadata.id -ne $item.id -or $metadata.version -ne $item.version) { throw "Unexpected mod or version: $file" }
        }
        if ($replace.Count) {
            [void][IO.Directory]::CreateDirectory($backup)
        }
        foreach ($path in $replace) {
            [IO.File]::Move($path, (Join-Path $backup ([IO.Path]::GetFileName($path))))
            $moved += $path
        }
        if ($archive) {
            [void][IO.Directory]::CreateDirectory($archives)
            $zip = Join-Path $archives ("compukters-" + (Get-Date -Format 'yyyyMMdd-HHmmss') + "-" + $run + ".zip")
            $tempZip = Join-Path $stage 'backup.zip'
            [IO.Compression.ZipFile]::CreateFromDirectory($backup, $tempZip, 'NoCompression', $false)
            [IO.File]::Move($tempZip, $zip)
            Write-Host "Backup: $zip"
        }
        foreach ($item in $download) {
            $target = Join-Path $mods $item.name
            [IO.File]::Move((Join-Path $stage $item.name), $target)
            $added += $target
        }
        Write-Host 'Installation complete.'
    } catch {
        $recovering = $true
        foreach ($path in $added) { [IO.File]::Move($path, (Join-Path $stage ([IO.Path]::GetFileName($path)))) }
        foreach ($path in $moved) { [IO.File]::Move((Join-Path $backup ([IO.Path]::GetFileName($path))), $path) }
        $recovering = $false
        throw
    } finally {
        if ($recovering) { Write-Warning "Recovery files retained in $stage" }
        else { Remove-Item -LiteralPath $stage -Recurse -Force }
    }
} finally { $lock.Dispose() }

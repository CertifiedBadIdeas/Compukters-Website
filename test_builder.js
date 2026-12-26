const test = require("node:test");
const assert = require("node:assert/strict");
const vm = require("node:vm");
const fs = require("node:fs");

const context = {};
vm.runInNewContext(fs.readFileSync("public/builder.js", "utf8"), context);
const {compatibleRows, matchesMods, matchesVersion, requirementText} = context;

test("mod release boundaries and the Connected Minecraft suffix", () => {
  const range = "[1.3.3-mc1.21.1,1.4)";
  assert.ok(matchesVersion("1.3.3", range, "1.21.1"));
  assert.ok(matchesVersion("1.3.4-mc1.21.1", range, "1.21.1"));
  assert.ok(!matchesVersion("1.3.4-mc1.20.1", range, "1.21.1"));
  assert.ok(!matchesVersion("1.4.0", range, "1.21.1"));
  assert.ok(!matchesVersion("", range, "1.21.1"));
  assert.ok(matchesVersion("0.2.0", "[0.2.0-SNAPSHOT,)"));
  assert.equal(requirementText(["[21.1.250,)", "[21.1.252,)"]), "≥ 21.1.252");
});

test("latest compatible update follows the target line and all selected mods", () => {
  function addon(version, sable) {
    return {version, minecraft: "1.21.1", core: "0.7.0", compatible: ["0.7.1", "0.8.0"],
      dependencies: [
        {modId: "simulated", type: "required", versionRange: "[1.3.3]"},
        {modId: "sable", type: "required", versionRange: "[" + sable + "]"}
      ]};
  }
  const rows = [addon("2.9", "2.0.7"), addon("2.10", "2.0.7"), addon("3.0", "2.0.8")];
  const mods = new Map([["simulated", "1.3.3"]]);
  const available = compatibleRows(rows, "0.7.1", "1.21.1");
  assert.equal(available.find(row => matchesMods(row, mods)).version, "3.0");
  mods.set("sable", "2.0.7");
  assert.deepEqual(available.filter(row => matchesMods(row, mods)).map(row => row.version), ["2.10", "2.9"]);
  assert.equal(compatibleRows(rows, "0.8.0", "1.21.1").length, 0);
  assert.equal(compatibleRows(rows, "0.7.1", "26.1.2").length, 0);
  assert.equal(compatibleRows(rows, "0.7.0", "1.21.1").length, 0);
});

context.batchTemplate = fs.readFileSync("installer.bat", "utf8").replace("{{catalog}}", "{}");
vm.runInNewContext(fs.readFileSync("public/downloaders.js", "utf8"), context);

test("download scripts use literal production release URLs and verified identities", () => {
  const name = "compukters-create-1.21.1-neoforge-0.7-3.2.jar";
  const file = {id: "compukters_create", name, version: "3.2", sha256: "a".repeat(64),
    url: "https://github.com/CertifiedBadIdeas/Compukters-Addons/releases/download/v2026.12.1/" + name};
  const bat = context.downloadScript([file], "bat");
  assert.ok(bat.startsWith("@echo off\r\n"));
  assert.ok(bat.includes(file.url));
  assert.ok(context.downloadScript([file], "sh").includes(file.sha256));
  for (const invalid of [{name: "../bad.jar"}, {id: "invalid'"}, {url: file.url + "?other"}, {sha256: ""}]) {
    assert.throws(() => context.downloadScript([{...file, ...invalid}], "bat"));
  }
});

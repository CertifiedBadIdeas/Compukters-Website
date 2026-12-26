---
layout: default
title: "Keep published contracts compatible"
permalink: /SDK/abi/
---

# Keep published contracts compatible

The file `src/contract/addon.lock` records which operation each selector identifies. Keep it alongside your Guest declarations.

## Review a deliberate change

After adding a new public operation, run this task in the addon project.

```shell
./gradlew updateCompuktersAddonAbiLock
```

Compare the lock with the previous revision. Existing operations should keep their selectors. A removed operation leaves its selector reserved.

## Package the change

Commit the reviewed lock together with the contract. Run `./gradlew assembleCompuktersAddon` again. If a method changed its binding accidentally, fix the declaration before distributing the addon.

# Security policy

Device tree for the POCO F3, Redmi K40 and Mi 11X (`alioth`): product settings, overlays, camera license, vendor file fixes and a small vendor policy. Most of the attack surface is in the [common tree](https://github.com/Synkaeon-Devices/device_xiaomi_sm8250-common-alioth/blob/cnb/SECURITY.md) and the [kernel](https://github.com/Synkaeon-Devices/kernel_xiaomi_sm8250-alioth/blob/cnb/SECURITY.md).

The [threat model](docs/security/threat-model.md) describes assets, entry points and trust boundaries. This file says how to judge a finding.

## Report a vulnerability

Use [private vulnerability reporting](https://github.com/Synkaeon-Devices/device_xiaomi_alioth/security/advisories/new). Do not open a public issue or pull request for it.

Send the commit ID, the affected file and function, who can reach it, what happens, and how to reproduce it. A crash log or a small test program helps. Leave out serial numbers, accounts and personal data. This is a volunteer project without a bounty and without fixed response times.

Supported: the newest commit of the default branch and the newest public ROM built from it.

## Security invariants

Report any code that breaks one of these rules.

- The scripts that patch closed files (`*_fixup.py`, `extract-files.py`) accept only the exact file versions they were written for and stop on anything else.
- Thermal profiles are changed only through `thermal_game_fixup.py`. A profile that Xiaomi's service cannot read removes all heat limits.
- `sepolicy/vendor` adds only rules for hardware of this phone, without `permissive` and without access for apps.
- Repositories in `synkaeon.dependencies` point to our own or the ROM's organizations.
- No signing keys, tokens or personal data in this repository.

## Reportable findings

- A patch or setting that removes a security check in a closed file.
- A heat, charging or brightness limit that can be exceeded.
- SELinux rules that are wider than the hardware needs.
- A dependency that somebody else could take over.

A finding needs a concrete path: the attacker, the entry point, the missing check and the effect. Name the assumption if something could not be verified.

## Severity context

| Severity | Effect |
| --- | --- |
| High | An app gains rights through a setting or rule of this tree, or the build takes code from an untrusted place |
| Medium | A safety limit for heat or charging is lost without the user choosing it |
| Low | Affects only builders, or needs a changed input file |

## Out of scope and accepted risks

- The bootloader is unlocked. Verified Boot is off on purpose (`--flags 3` in the common `BoardConfigCommon.mk`), and the AVB keys there are the public AOSP test keys. Users install root and custom kernels.
- Physical access to an unlocked phone, and anything that needs root, Magisk or a permissive SELinux state first.

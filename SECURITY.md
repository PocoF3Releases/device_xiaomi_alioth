# Security policy

## Report a vulnerability

Contact an Alioth maintainer through an established private channel. If you
need a private channel, ask a maintainer to arrange one before sharing details.
Keep vulnerability details out of public issues and pull requests.

Include the affected device and ROM build, build variant and recovery variant,
source commit IDs, expected and observed behavior, and relevant sanitized
logs or policy evidence. Keep personal data and credentials out of reports.

## Alioth policy inputs

[`BoardConfig.mk`](BoardConfig.mk) includes the
[SM8250 common BoardConfig](https://github.com/PocoF3Releases/device_xiaomi_sm8250-common/blob/aosp-17/BoardConfigCommon.mk)
and adds [`sepolicy/vendor`](sepolicy/vendor) through
`BOARD_VENDOR_SEPOLICY_DIRS`. The
[SM8250 common security policy](https://github.com/PocoF3Releases/device_xiaomi_sm8250-common/blob/aosp-17/SECURITY.md) documents the inherited
system_ext private and public policy and shared vendor policy.

Use the [kernel security policy](https://github.com/PocoF3Releases/kernel_xiaomi_sm8250/blob/aosp-17/SECURITY.md) for the ROM manifest
and the other repositories required for a complete SELinux review. Match
source and built policy to the exact shipped build. The public Alioth ROM
uses stock recovery. Review optional enhanced recovery changes separately.

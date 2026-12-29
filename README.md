# POCO F3 device tree

The settings that make Android fit one phone: `alioth`, sold as POCO F3, Redmi K40 and Mi 11X. It holds what only this phone needs, such as the screen, camera, sound and vibration setup. Everything shared with similar phones is in the [common tree](https://github.com/Synkaeon-Devices/device_xiaomi_sm8250-common-alioth).

[Build guide](https://github.com/PocoF3Releases) · [Telegram](https://t.me/PocoF3_Updates) · [Project notes](https://github.com/PocoF3Releases/Agents.md) · [Security policy](SECURITY.md)

## What is different here

- **Smoother 120 Hz.** The screen changes its rate by what it shows, and stays at 120 Hz for a moment after each touch and at low brightness. The Smooth Display switch is in Settings.
- **Brightness like Xiaomi's software.** Same curve and range, with high brightness mode in sunlight. HDR raises the brightness only when it fills at least half of the screen.
- **Xiaomi Camera is included.** The tree adds our [camera package](https://github.com/PocoF3Releases/device_xiaomi_camera) and fixes the buffer sizes of each lens for 4K stabilization. A camera request without an input stream returns an error instead of crashing the camera service.
- **Sound from the stock software.** Xiaomi's audio files, the Dolby speaker tuning for portrait and landscape, and MiSound headphone choices that match the factory calibration.
- **Better vibration.** The AW8697 motor driver plays Xiaomi's own short effects. Keyboard vibration follows the touch strength you set.
- **Longer full speed in games.** The Gaming thermal profile no longer limits the processor while the phone is cool.
- **Screen recording at up to 60 fps**, with blur turned off while recording.
- **More honest battery numbers.** The charging current has the sign Android expects, and mobile data and the fastest processor core count in battery usage.
- **Quieter proximity sensor.** Its driver library waits again after an idle timeout instead of reporting an error.

## Use it

Run this at the top of your Synkaeon source tree. The folder must not exist yet.

```sh
git clone -b cnb https://github.com/Synkaeon-Devices/device_xiaomi_alioth device/xiaomi/alioth
```

The other repositories are listed in [`synkaeon.dependencies`](synkaeon.dependencies). The Synkaeon build tools fetch them when you select the phone:

```sh
source build/envsetup.sh
breakfast alioth user
```

Everything in that list is for this phone. The ROM's own repositories stay as Synkaeon has them. [Optional ROM changes and all steps](https://github.com/PocoF3Releases)

## What is in it

| Path | What it holds |
| --- | --- |
| [`lineage_alioth.mk`](lineage_alioth.mk), [`device.mk`](device.mk) | The product and its packages |
| [`BoardConfig.mk`](BoardConfig.mk) | Kernel configuration and screen density |
| [`rro_overlays`](rro_overlays) | Android settings for this phone: brightness, refresh rate, camera cutout, power use |
| [`configs/display`](configs/display) | Brightness curve and high brightness mode |
| [`audio`](audio) | Sound routes and microphones |
| [`health`](health) | Battery service |
| [`libinit`](libinit) | Picks the name and model of the three variants at start |
| [`proprietary-files.txt`](proprietary-files.txt), [`extract-files.py`](extract-files.py) | List of Xiaomi's files and the fixes applied to them |

## Good to know

- NFC is on for POCO F3 and Redmi K40 and off for Mi 11X.
- The `*_fixup.py` scripts accept only the exact file versions they were written for. A different stock version needs a new check, not a skipped one.
- Edit thermal profiles only through `thermal_game_fixup.py`. The files are encrypted, and Xiaomi's thermal service drops all limits if it cannot read one.

## Credits

Based on [LineageOS/android_device_xiaomi_alioth](https://github.com/LineageOS/android_device_xiaomi_alioth). The authors are kept in the commits.

Licensed under Apache-2.0, as stated in the files. Xiaomi's own files are not part of this repository; they are in [vendor_xiaomi_alioth](https://github.com/Synkaeon-Devices/vendor_xiaomi_alioth).

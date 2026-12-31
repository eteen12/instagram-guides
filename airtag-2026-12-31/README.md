# Build a rechargeable Find My tracker

One small Bluetooth board, one rechargeable cell and a self-hosted Macless Haystack endpoint. The board broadcasts a Bluetooth identifier. Nearby participating Apple devices can relay a location report. The dashboard shows the last report, which can be hours or days old.

This is an independent hardware experiment. It has no GPS, Precision Finding or guaranteed update interval. Use it only with your own belongings. This firmware broadcasts a static identifier that nearby observers can recognize.

## Parts for one tracker

| Part | What to select | Link |
|---|---|---|
| Controller | Black nRF52840 SuperMini, nice!nano V2 compatible, USB-C with battery charging | [AliExpress board](https://www.aliexpress.com/item/1005008896605856.html) |
| Battery | EASYLANDER 301230, 3.7 V, 110 mAh LiPo with silicone leads. The listing is a ten-pack. | [AliExpress batteries](https://www.aliexpress.com/item/1005010246943602.html) · [Listing record](https://no.pricearchive.org/aliexpress.com/item/1005010246943602) |

These links match the parts shown in the AliExpress screenshots. The board listing uses the same gallery photos in a different order. Check the variant and pack size before buying. The blue ESP32 boards and 100 mAh cells in the reel are illustrative. This kit targets the black nRF52840 board.

Also have a USB-C data cable, soldering tools, insulation, a nonconductive enclosure and a computer that can run Docker. Test over USB first.

## Your part

Check your board and battery against the parts list, handle the Apple sign-in yourself and keep your device files private. Use the manual instructions below or give this prompt to your coding agent.

> Follow https://github.com/eteen12/instagram-guides/tree/main/airtag-2026-12-31 to build a tracker for my own belongings. Copy the guide folder into a fresh local workspace outside Git. Check the board and bootloader before building. Let me handle account sign-in and physical wiring. Keep keys, backups and device files local. Never print their contents or upload them. Stop before flashing so I can confirm the correct drive.

### Get the source

Run these commands once from a fresh directory. The last command puts you inside a separate, private working copy.

```bash
umask 077
git clone --depth 1 https://github.com/eteen12/instagram-guides.git
mkdir tracker-kit && cp -R instagram-guides/airtag-2026-12-31/. tracker-kit/ && cd tracker-kit
```

## What runs where

- **On the board** — This kit includes the customized [OpenHaystack Zephyr source](https://github.com/koenvervloesem/openhaystack-zephyr/tree/86c4ea5219602eac8a7a800eccf4164ba865aa6e) with battery reporting on compatible power circuits and USB bootloader support. The upstream repository alone omits these local changes.
- **On your computer** — [Macless Haystack v3.1.0](https://github.com/dchristl/macless-haystack/tree/v3.1.0) provides the key generator and endpoint setup. The endpoint handles Apple account authentication and retrieves reports.
- **In your browser** — [Macless Haystack dashboard](https://dchristl.github.io/macless-haystack/) displays your accessories. You need a working endpoint and your own device file.

## 1. Check the board before flashing

Use the board vendor’s documented procedure to enter UF2 mode. Open INFO_UF2.TXT on the removable drive. The reference hardware reported **nRF52840-nicenano** and **S140 version 6.1.1**. Back up CURRENT.UF2 privately. Stop if the bootloader, flash layout or chip differs. This package assumes application offset 0x26000 and leaves the bootloader alone.

## 2. Set up the endpoint

Follow the [versioned Docker setup](https://github.com/dchristl/macless-haystack/blob/v3.1.0/docs/endpoint.md). You need Docker, an Apple account with two-factor authentication and access to its verification method. Review the licensing prompt before continuing. For a local-only setup bind the Docker port to `127.0.0.1:6176:6176`. Keep the data volume private. For remote access follow the project's HTTPS and authentication instructions.

## 3. Build the firmware

From the copied tracker-kit directory on Linux, use Python 3.11, Git, an ARM bare-metal GCC toolchain with newlib, and the device tree compiler. The reference build used GCC 13.2.1 and Zephyr 2.6.0. The Feather build target is intentional for this custom configuration.

```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install 'cmake<4' ninja west==0.14.0 pyelftools PyYAML pykwalify packaging intelhex cryptography setuptools
set -e
fetch_module() {
  mkdir "$1"
  curl -fL "https://codeload.github.com/zephyrproject-rtos/$1/tar.gz/$2" -o "$1.tar.gz"
  tar -xzf "$1.tar.gz" --strip-components=1 -C "$1"
}
fetch_module zephyr v2.6.0
fetch_module cmsis c3bd2094f92d574377f7af2aec147ae181aa5f8e
fetch_module hal_nordic 574493fe29c79140df4827ab5d4a23df79d03681
fetch_module tinycrypt 3e9a49d2672ec01435ffbf0d788db6d95ef28de0
export ZEPHYR_BASE="$PWD/zephyr"
export ZEPHYR_TOOLCHAIN_VARIANT=cross-compile
export CROSS_COMPILE="$(command -v arm-none-eabi-gcc | sed 's/gcc$//')"
cmake -GNinja -S app -B build -DBOARD=adafruit_feather_nrf52840 \
  -DDTC_OVERLAY_FILE="$PWD/app/app.overlay" \
  -DZEPHYR_MODULES="$PWD/cmsis;$PWD/hal_nordic;$PWD/tinycrypt;$PWD/modules/openhaystack"
ninja -C build
```

Run this in a fresh workspace outside any existing west project. The build produces `build/zephyr/zephyr.bin`. It still contains a placeholder. Do not flash it directly.

## 4. Create a unique tag

Download and review the [v3.1.0 key generator](https://github.com/dchristl/macless-haystack/blob/v3.1.0/generate_keys.py). The commands below download the same file. **Use a new directory each time.** This version removes any existing output directory in its working folder.

```bash
umask 077
curl -fL https://raw.githubusercontent.com/dchristl/macless-haystack/v3.1.0/generate_keys.py -o generate_keys.py
mkdir tag01 && (
  cd tag01 &&
  python ../generate_keys.py --prefix tag01 &&
  python ../package_uf2.py ../build/zephyr/zephyr.bin output/tag01_keyfile tag01.uf2
)
```

Keep the entire tag01 folder private. For another board repeat this step with a different name throughout. Never share the generated JSON, key files, personalized firmware or board backups.

## 5. Flash and verify on USB

1. With the matching UF2 drive mounted, copy only `tag01/tag01.uf2` to the drive. Let the board restart.
2. Open the [dashboard](https://dchristl.github.io/macless-haystack/), configure the endpoint under Settings and import `tag01/output/tag01_devices.json` under Accessories. See the [frontend guide](https://github.com/dchristl/macless-haystack/blob/v3.1.0/docs/frontend.md).
3. Refresh Locations and check the device timestamp. An endpoint error means the dashboard could not fetch reports. An older pin alone does not tell you whether the battery is dead.

## 6. Switch to battery power

Check your exact board’s battery pad markings, charger current and the cell’s allowed charge rate against their datasheets. Use a protected single cell with compatible limits. If you cannot verify those limits, stay on USB. With USB disconnected, confirm polarity with a meter, connect the insulated leads one at a time to the matching battery pads and isolate exposed joints. Never solder directly to the pouch. Protect the cell from punctures and strain. See [Adafruit’s battery protection guidance](https://learn.adafruit.com/li-ion-and-lipoly-batteries/protection-circuitry).

Test again unplugged. Some board variants cannot measure cell voltage, so battery status may be unknown. Verify a fresh report before relying on the tracker.

---

The kit contains source and a local UF2 packaging tool. It excludes personal keys and preconfigured devices. The firmware source follows the included MIT license. Macless Haystack and Zephyr are separate projects with their own licenses.

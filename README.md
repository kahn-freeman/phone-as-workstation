# Phone as a Workstation · 手机工作站

**Preview downloads · 1.5.5 Preview 1**

[Windows MSI (x64)](https://github.com/kahn-freeman/phone-as-workstation/releases/download/phone-as-workstation-1.5.5-preview.1/phone-as-workstation-1.5.5-windows-x64.msi) · [Windows EXE (x64)](https://github.com/kahn-freeman/phone-as-workstation/releases/download/phone-as-workstation-1.5.5-preview.1/phone-as-workstation-1.5.5-windows-x64.exe) · [Android APK (ARM64)](https://github.com/kahn-freeman/phone-as-workstation/releases/download/phone-as-workstation-1.5.5-preview.1/phone-as-workstation-1.5.5-android-arm64-release.apk)

**Remote work with just a phone and Bluetooth keyboard.** Leave the laptop behind and work on a computer you already have.

This is an independent fork of [RustDesk 1.5.5](https://github.com/rustdesk/rustdesk/tree/1.5.5), focused on a better mobile controller for a cross-platform remote desktop.

[Fork releases](https://github.com/kahn-freeman/phone-as-workstation/releases) · [AGPL-3.0 license](LICENCE) · [Upstream documentation](https://github.com/rustdesk/rustdesk/tree/1.5.5#readme)

## Languages

English · [Українська](docs/README-UA.md) · [Česky](docs/README-CS.md) · [中文](docs/README-ZH.md) · [Magyar](docs/README-HU.md) · [Español](docs/README-ES.md) · [فارسی](docs/README-FA.md) · [Français](docs/README-FR.md) · [Deutsch](docs/README-DE.md) · [Polski](docs/README-PL.md) · [Bahasa Indonesia](docs/README-ID.md) · [Suomi](docs/README-FI.md) · [മലയാളം](docs/README-ML.md) · [বাংলা](docs/README-BN.md) · [日本語](docs/README-JP.md) · [Nederlands](docs/README-NL.md) · [Italiano](docs/README-IT.md) · [Русский](docs/README-RU.md) · [Português (Portugal)](docs/README-PTPT.md) · [Português (Brasil)](docs/README-PTBR.md) · [Esperanto](docs/README-EO.md) · [한국어](docs/README-KR.md) · [العربية](docs/README-AR.md) · [Tiếng Việt](docs/README-VN.md) · [Dansk](docs/README-DA.md) · [Ελληνικά](docs/README-GR.md) · [Türkçe](docs/README-TR.md) · [Norsk](docs/README-NO.md) · [Română](docs/README-RO.md) · [ქართული](docs/README-KA.md)

## What this fork improves

- **Android keyboard input.** Bluetooth keyboard input is sent as key events instead of precomposed text, so the input method on the remote Windows PC can handle it.
- **Two-hop keyboard forwarding.** When the middle PC is Windows, this fork improves forwarding to the final PC, including Ctrl or Shift with a mouse click and Space key press/release events.
- **Cursor-following zoom on mobile.** A full-width horizontal strip follows the cursor, with smooth transitions above and below it. Off by default. Choose a magnification from 1× to 10× and a strip height as a percentage of the screen (default: 50%).

## Demo: cursor-following zoom

![Android remote session showing the full-width zoom strip and its magnification and height controls](docs/mobile-cursor-zoom-demo.gif)

## Downloads and source builds

Use [this fork's Releases page](https://github.com/kahn-freeman/phone-as-workstation/releases) for the installers available for each platform. Upstream app-store listings and RustDesk's official downloads are not builds of this fork.

The [release workflow](.github/workflows/flutter-tag.yml) reuses the upstream build matrix and collects packages in a draft for review. For local builds:

- **Android ARM64:** [`build_android.py`](build_android.py) builds the APK from matching native libraries and bridge files. Run `python build_android.py -release` for a release build.
- **Windows x64:** [`build_pc.py`](build_pc.py) builds an EXE installer. Run `python build_pc.py`.

Run `--help` to see the build options, including how to pass SDK and dependency paths:

```sh
python build_android.py --help
python build_pc.py --help
```

Initialize the Git submodules before building: `git submodule update --init --recursive`. See the [upstream build documentation](https://github.com/rustdesk/rustdesk/tree/1.5.5#raw-steps-to-build) for platform prerequisites.

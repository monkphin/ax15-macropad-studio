# AX15 MacroPad Studio — Bazzite edition

Linux/KDE adaptation of [MacroPadStudio](https://github.com/fabiodalez-dev/MacroPadStudio), using [ch57x-keyboard-tool](https://github.com/kriomant/ch57x-keyboard-tool) for USB programming.

## Tested hardware

- AX15 KEY 3KNOB 20230525: 15 MX keys and three rotary encoders.
- USB VID:PID `1189:8840`; Bluetooth name `MINI_KEYBOARD`.
- CLI version 1.8.0; firmware protocol `ch57x-1`.
- Bazzite x86_64, KDE Plasma 6.

## Features

- Linux USB detection and direct, unprivileged hardware upload.
- Save & apply, corrected LED syntax, blank-binding validation and named action metadata.
- Three-layer desktop, gaming/audio and system-management profile (45 key mappings and 27 encoder actions).
- Batch KDE global shortcut registration with conflict checks.
- Per-application audio and output selection.
- Printable keycap labels, including actual-size three-layer 14 mm and 16 mm SVG sheets.

## Getting started

Read the [Bazzite installation guide](docs/INSTALL.md) for dependencies and USB permissions. Clone this repository, generate the supplied preset with the orientation that matches your hardware, then launch the GUI.

```bash
git clone https://github.com/monkphin/ax15-macropad-studio.git
cd ax15-macropad-studio
python3 tools/anton-ax15/install.py --app "$PWD" --orientation normal
python3 app/macropad_studio.py
```

Select Editor > anton > anton-gaming > Save & apply. Then register KDE shortcuts in your active Plasma session:

```bash
python3 tools/ax15-kde-install.py --preset "$PWD/presets/anton/anton-gaming.yaml"
```

## Documentation

- [Installation and setup](docs/INSTALL.md)
- [Architecture and troubleshooting](docs/ARCHITECTURE.md)
- [All three keymaps and shortcut commands](docs/KEYMAPS.md)
- [Printable keycap sheets](keycaps/README.md)
- [Patch provenance and known limitations](docs/PATCHES.md)

## Status

The final delivered cumulative application patch, all 21 GUI icons, three-layer layout, preset installer, audio helper and KDE registrar are now in this repository. The four application Python files, three preset-tool files and 21 GUI icon blobs were checked against the original recovered artifacts. The optional upstream stock preset collection and original decorative photo are not mirrored here. The custom preset installer creates the required preset directory.

USB detection and programming, GUI Save & apply, LED control, Bluetooth input, KDE launcher and batch shortcut registration were confirmed on the original installation. Physical layer switching and every individual audio/system action have not been independently verified. A fresh clone has not been tested against live hardware.

## Credits

Original MacroPadStudio by Fabio Dal Ez (MIT). The original copyright and licence notice is retained in [LICENSE](LICENSE). CH57x Keyboard Tool is a separate upstream dependency.

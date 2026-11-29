# AX15 MacroPad Studio — Bazzite edition

Linux/KDE adaptation of [MacroPadStudio](https://github.com/fabiodalez-dev/MacroPadStudio), using [ch57x-keyboard-tool](https://github.com/kriomant/ch57x-keyboard-tool) for USB programming.

## Tested hardware

- AX15 KEY 3KNOB 20230525: 15 MX keys and three rotary encoders.
- USB VID:PID `1189:8840`; Bluetooth name `MINI_KEYBOARD`.
- CLI version 1.8.0; firmware protocol `ch57x-1`.
- Bazzite x86_64, KDE Plasma 6.

USB detection and programming, GUI Save & apply, LED control, Bluetooth input, KDE launcher and batch shortcut registration worked on the original installation. Physical layer switching and every individual audio/system action have not been independently verified.

The three-layer layout covers desktop, gaming/audio and system management: 45 key assignments and 27 encoder actions. See [Keymaps](docs/KEYMAPS.md), [Installation](docs/INSTALL.md), and [Keycap labels](keycaps/README.md).

## Status

Initial public documentation and standalone resources. The complete application source and upstream assets still need to be imported from the tested installation; this is not yet an installable release.

## Credits

Original MacroPadStudio by Fabio Dal Ez (MIT). Preserve the original copyright and licence notice when importing the upstream source. CH57x Keyboard Tool is a separate upstream project.

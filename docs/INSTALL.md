# Bazzite installation

The full application import is required before these steps can be used for a fresh installation. The tested configuration uses x86_64 Bazzite, KDE Plasma 6, Python 3, Tkinter, CustomTkinter, PyYAML, Pillow and ch57x-keyboard-tool 1.8.0.

If Tkinter is missing:

```bash
sudo rpm-ostree install python3-tkinter
systemctl reboot
```

Install missing Python dependencies using the same interpreter that runs the GUI. On the tested installation, user-site packages worked:

```bash
python3 -m pip install --user customtkinter pyyaml pillow
python3 -c 'import tkinter, customtkinter, yaml, PIL'
```

Install CLI 1.8.0 from upstream, using the correct x86_64 architecture. Place the executable in ~/.cargo/bin/ch57x-keyboard-tool, or use Cargo if its build dependencies are available.

## USB access

Connect the pad by USB for programming. Bluetooth is for ordinary input. Grant access to only this USB device, using the current account:

```bash
sudo tee /etc/udev/rules.d/99-ax15.rules >/dev/null <<EOF_RULE
SUBSYSTEM=="usb", ENV{DEVTYPE}=="usb_device", ATTR{idVendor}=="1189", ATTR{idProduct}=="8840", OWNER:="$(id -un)", MODE:="0660"
EOF_RULE
sudo udevadm control --reload-rules
```

Unplug and reconnect. Test without sudo:

```bash
lsusb -d 1189:8840
~/.cargo/bin/ch57x-keyboard-tool --product-id 34880 led 0 "backlight white"
```

## Profile and shortcuts

Once the application and preset tools are imported, from the repository root:

```bash
python3 tools/anton-ax15/install.py --app "$PWD" --orientation normal
python3 app/macropad_studio.py
```

Use the orientation confirmed for your device instead of normal if necessary. Choose Editor > anton > anton-gaming > Save & apply. This changes onboard mappings; readback is not supported.

Preview KDE registration, then apply in a running Plasma session:

```bash
python3 tools/ax15-kde-install.py --preset "$PWD/presets/anton/anton-gaming.yaml" --dry-run
python3 tools/ax15-kde-install.py --preset "$PWD/presets/anton/anton-gaming.yaml"
```

Review any skipped conflicts. The registrar is specific to the supplied profile. It leaves native media and game-local controls alone. See [keymaps](KEYMAPS.md). The audio helper needs pactl, wpctl and kdialog.

## Lighting

```bash
~/.cargo/bin/ch57x-keyboard-tool --product-id 34880 led 0 "backlight white"
~/.cargo/bin/ch57x-keyboard-tool --product-id 34880 led 1 "backlight blue"
~/.cargo/bin/ch57x-keyboard-tool --product-id 34880 led 2 "backlight orange"
```

Layer numbering is zero-based; mode and colour are one argument. Confirm physical layer switching and Bluetooth persistence on your particular unit.

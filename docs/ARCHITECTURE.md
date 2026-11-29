# Architecture and troubleshooting

AX15 HID firmware sends USB/Bluetooth key events to KDE or the focused application. The GUI generates YAML and uses ch57x-keyboard-tool to program the pad. Linux discovery uses sysfs. The named-action metadata is stored separately in .yaml.ax15.json sidecars, not uploaded to firmware. The tested device uses model ch57x-1 and USB IDs 1189:8840 with CLI 1.8.0.

| Symptom | Fix |
|---|---|
| ARM loader error | Download x86_64 binary, not AArch64 |
| CustomTkinter import fails | Check underlying Tkinter RPM |
| No device despite lsusb detection | Ensure Linux sysfs detection patch is installed |
| USB access denied | Apply device-specific udev owner rule and reconnect |
| Unexpected LED colour argument | Pass mode and colour together, e.g. "backlight white" |
| LED mode parsed as layer | Supply numeric layer first |
| Blank knob mapping fails validation | Encode unassigned actions as null |
| No known preferred endpoint | Use ch57x-1 on the tested 8840 revision with CLI 1.8.0 |
| Preset saves but hardware unchanged | Use Save & apply |
| Custom app shortcuts do nothing | Run KDE batch registrar |

The batch registrar uses the running Plasma session's KGlobalAccel D-Bus service, checks conflicts and preserves existing shortcuts. The audio helper matches application properties rather than transient stream IDs.

## Limitations

Hardware readback, per-key static RGB and physical layer switching are not confirmed. Upstream presets can use incompatible geometries or obsolete model names. Empty fields preserve previous firmware assignments, not necessarily disable them. The three-layer label sheet reflects the supplied profile, not later edits. Application-specific audio targets may need re-selection when changing games.

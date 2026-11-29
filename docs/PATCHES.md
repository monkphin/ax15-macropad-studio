# Patch provenance

This repository contains the cumulative final application files, rather than requiring users to install a chain of superseded tarball patches.

The original uploaded upstream source was matched to the following Git blobs in the upstream MacroPadStudio repository:

| File | Baseline blob |
|---|---|
| app/devices.py | b7ffa5fe38f33a29142be180920cdfdfd1ddd362 |
| app/keymap.py | d93564bf908e4f7db1220fa8f2526333d7565933 |
| app/macropad_studio.py | 3abe464e9b761e285ada6431f8169398e659e232 |

Changes consolidated from the Linux detection, LED, mapping, Save & apply, AX15 protocol and Named Actions patches:

- USB sysfs detection and AX15-specific geometry.
- Linux modifier recording, polling and direct CLI access.
- Null values for unassigned controls, rotated geometry support.
- Correct LED command syntax and selected layer.
- Direct preset application from editor, enforcing ch57x-1 for AX15 uploads.
- Host-only named actions, label metadata, KDE setup overview and SVG export.
- Original 21 named-action icon images.

Final application blobs were verified against the delivered archives:

| File | Final blob |
|---|---|
| app/devices.py | 03a23dffcdf90182baf4410910f43aca62a57203 |
| app/keymap.py | d05a66ed738cac496bdf0aa43a05d8c948b61abf |
| app/macropad_studio.py | b9c5655158e9a776dfbd730803cf51bff4299c56 |
| app/ax15_actions.py | 271f86fea2980b756a0b6a46bb01f6d6050954b6 |

The three-layer profile bundle, helper and installer were also recovered and verified byte-for-byte; KDE shortcut setup and two measured SVG keycap sheets are included separately. The GUI's built-in action catalog predates the final profile: some example catalog commands still reference the old ax15-audio helper. Use the supplied Anton profile and its ax15-control helper for the configured layout. The discovery profile retains an earlier model field; the Linux uploader explicitly validates and uses ch57x-1, as confirmed on the actual device.

## Applying to an existing upstream installation

With the application closed, back up your existing app folder, then overlay the app directory from this repository. The stock preset library and assets in the upstream installation can remain in place. Use the documented preset installer with an explicit --app path and --orientation to generate the three-layer profile. Avoid rerunning the macOS-focused upstream installer on Bazzite.

No personal live-session audio targets, user shortcut backup files, or test presets were imported.

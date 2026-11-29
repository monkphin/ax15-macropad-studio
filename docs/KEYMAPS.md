# Anton AX15 — KDE registration

Use MacroPad Studio → KDE setup / all layers. In KDE select existing action or Add New → Application / Command or Script. Enter the displayed shortcut using the MX keyboard or the active AX15 layer. Keep existing shortcuts; if there is a conflict, do not overwrite it blindly.

The editor is 5 rows × 3 columns; orientation is copied from the known working reference.

## Layer 1

| Position | Label | Token | KDE setup / command |
|---|---|---|---|
| R1C1 | Firefox | `ctrl-alt-shift-b` | Add New → Application → Firefox  |
| R1C2 | Dolphin | `win-e` | Dolphin → Launch; verify existing Meta+E  |
| R1C3 | Discord | `ctrl-alt-shift-d` | Add New → Application → Discord  |
| R2C1 | Steam | `ctrl-alt-shift-g` | Add New → Application → Steam  |
| R2C2 | Big Picture | `ctrl-alt-shift-p` | Add New → Command or Script `~/.local/bin/ax15-control bigpicture` |
| R2C3 | Move monitor | `ctrl-alt-shift-m` | KWin → Move Window to Next Screen; add or verify shortcut  |
| R3C1 | Tile left | `win-left` | KWin → Quick Tile Window to the Left; add or verify shortcut  |
| R3C2 | Tile right | `win-right` | KWin → Quick Tile Window to the Right; add or verify shortcut  |
| R3C3 | Maximise | `ctrl-alt-shift-x` | KWin → Maximize Window; add or verify shortcut  |
| R4C1 | Overview | `win-w` | KWin → Overview; add or verify shortcut  |
| R4C2 | Mute mic | `ctrl-alt-shift-u` | Add New → Command or Script `wpctl set-mute @DEFAULT_AUDIO_SOURCE@ toggle` |
| R4C3 | Region screenshot | `ctrl-alt-shift-s` | Spectacle → Capture Rectangular Region  |
| R5C1 | Record region | `ctrl-alt-shift-r` | Spectacle → Record Region; if missing assign to launch Spectacle and use Record tab  |
| R5C2 | Audio output | `ctrl-alt-shift-a` | Add New → Command or Script `~/.local/bin/ax15-control output` |
| R5C3 | Lock | `win-l` | Session Management → Lock Session; verify existing Meta+L  |
| K1 ccw | Volume down | `volumedown` | Native media/mouse key; no KDE registration  |
| K1 press | Mute output | `mute` | Native media/mouse key; no KDE registration  |
| K1 cw | Volume up | `volumeup` | Native media/mouse key; no KDE registration  |
| K2 ccw | Game down | `ctrl-alt-shift-1` | Add New → Command or Script `~/.local/bin/ax15-control game down` |
| K2 press | Game mute | `ctrl-alt-shift-2` | Add New → Command or Script `~/.local/bin/ax15-control game mute` |
| K2 cw | Game up | `ctrl-alt-shift-3` | Add New → Command or Script `~/.local/bin/ax15-control game up` |
| K3 ccw | Music down | `ctrl-alt-shift-4` | Add New → Command or Script `~/.local/bin/ax15-control music down` |
| K3 press | Music mute | `ctrl-alt-shift-5` | Add New → Command or Script `~/.local/bin/ax15-control music mute` |
| K3 cw | Music up | `ctrl-alt-shift-6` | Add New → Command or Script `~/.local/bin/ax15-control music up` |

## Layer 2

| Position | Label | Token | KDE setup / command |
|---|---|---|---|
| R1C1 | Steam overlay | `shift-tab` | Steam → Settings → In Game → Overlay shortcut; no KDE binding  |
| R1C2 | MangoHud | `rshift-f12` | MangoHud default Right Shift+F12; must be enabled in game; no KDE binding  |
| R1C3 | Steam screenshot | `f12` | Steam → Settings → In Game → Screenshot shortcut F12; no KDE binding  |
| R2C1 | Recording marker | `ctrl-f12` | Steam → Settings → Game Recording → Timeline marker Ctrl+F12; no KDE binding  |
| R2C2 | Do Not Disturb | `ctrl-alt-shift-h` | Notifications → Toggle Do Not Disturb; if not listed use notification tray manually  |
| R2C3 | Previous track | `prev` | Native media/mouse key; no KDE registration  |
| R3C1 | Play / pause | `play` | Native media/mouse key; no KDE registration  |
| R3C2 | Next track | `next` | Native media/mouse key; no KDE registration  |
| R3C3 | Pick game | `ctrl-alt-shift-j` | Add New → Command or Script `~/.local/bin/ax15-control pick game` |
| R4C1 | Pick music | `ctrl-alt-shift-k` | Add New → Command or Script `~/.local/bin/ax15-control pick music` |
| R4C2 | Pick voice | `ctrl-alt-shift-l` | Add New → Command or Script `~/.local/bin/ax15-control pick voice` |
| R4C3 | Audio output | `ctrl-alt-shift-a` | Add New → Command or Script `~/.local/bin/ax15-control output` |
| R5C1 | Mute mic | `ctrl-alt-shift-u` | Add New → Command or Script `wpctl set-mute @DEFAULT_AUDIO_SOURCE@ toggle` |
| R5C2 | Fullscreen | `ctrl-alt-shift-f` | KWin → Make Window Fullscreen; add or verify shortcut  |
| R5C3 | Discord | `ctrl-alt-shift-d` | Add New → Application → Discord  |
| K1 ccw | Volume down | `volumedown` | Native media/mouse key; no KDE registration  |
| K1 press | Mute output | `mute` | Native media/mouse key; no KDE registration  |
| K1 cw | Volume up | `volumeup` | Native media/mouse key; no KDE registration  |
| K2 ccw | Game down | `ctrl-alt-shift-1` | Add New → Command or Script `~/.local/bin/ax15-control game down` |
| K2 press | Game mute | `ctrl-alt-shift-2` | Add New → Command or Script `~/.local/bin/ax15-control game mute` |
| K2 cw | Game up | `ctrl-alt-shift-3` | Add New → Command or Script `~/.local/bin/ax15-control game up` |
| K3 ccw | Voice down | `ctrl-alt-shift-7` | Add New → Command or Script `~/.local/bin/ax15-control voice down` |
| K3 press | Voice mute | `ctrl-alt-shift-8` | Add New → Command or Script `~/.local/bin/ax15-control voice mute` |
| K3 cw | Voice up | `ctrl-alt-shift-9` | Add New → Command or Script `~/.local/bin/ax15-control voice up` |

## Layer 3

| Position | Label | Token | KDE setup / command |
|---|---|---|---|
| R1C1 | System Monitor | `win-ctrl-shift-s` | Add New → Application → System Monitor  |
| R1C2 | OpenRGB | `win-ctrl-shift-r` | Add New → Application → OpenRGB  |
| R1C3 | GPU monitor | `win-ctrl-shift-g` | Add New → Command or Script `~/.local/bin/ax15-control gpu` |
| R2C1 | System Settings | `win-ctrl-shift-c` | Add New → Application → System Settings  |
| R2C2 | Discover | `win-ctrl-shift-d` | Add New → Application → Discover  |
| R2C3 | Network settings | `win-ctrl-shift-n` | Add New → Command or Script `kcmshell6 kcm_networkmanagement` |
| R3C1 | Display settings | `win-ctrl-shift-v` | Add New → Command or Script `kcmshell6 kcm_kscreen` |
| R3C2 | Bluetooth settings | `win-ctrl-shift-b` | Add New → Command or Script `kcmshell6 kcm_bluetooth` |
| R3C3 | Konsole | `ctrl-alt-t` | Add New → Application → Konsole  |
| R4C1 | System logs | `win-ctrl-shift-j` | Add New → Command or Script `~/.local/bin/ax15-control logs` |
| R4C2 | Storage browser | `win-ctrl-shift-f` | Add New → Command or Script `~/.local/bin/ax15-control storage` |
| R4C3 | Displays off | `win-ctrl-shift-o` | Add New → Command or Script `~/.local/bin/ax15-control display-off` |
| R5C1 | Clipboard | `win-v` | Klipper → Show Clipboard History; verify existing Meta+V  |
| R5C2 | Lock | `win-l` | Session Management → Lock Session; verify existing Meta+L  |
| R5C3 | Suspend | `win-ctrl-shift-h` | Add New → Command or Script `~/.local/bin/ax15-control suspend` |
| K1 ccw | Volume down | `volumedown` | Native media/mouse key; no KDE registration  |
| K1 press | Mute output | `mute` | Native media/mouse key; no KDE registration  |
| K1 cw | Volume up | `volumeup` | Native media/mouse key; no KDE registration  |
| K2 ccw | Previous desktop | `win-ctrl-shift-left` | KWin → Switch to Previous Desktop; add or verify shortcut  |
| K2 press | Overview | `win-w` | KWin → Overview; add or verify shortcut  |
| K2 cw | Next desktop | `win-ctrl-shift-right` | KWin → Switch to Next Desktop; add or verify shortcut  |
| K3 ccw | Scroll down | `wheeldown` | Native media/mouse key; no KDE registration  |
| K3 press | Middle click | `click(middle)` | Native media/mouse key; no KDE registration  |
| K3 cw | Scroll up | `wheelup` | Native media/mouse key; no KDE registration  |

## Notes

Pick game/music/voice while the application has an active playback stream. Targets are stored by application identity, not transient stream ID. Re-pick when changing games. Browser tabs with identical identities cannot be separated. Output selection moves existing playback streams. No automatic shortcut registration; check conflicts and unavailable actions in KCM. Do not register Steam/MangoHud shortcuts globally. Verify MangoHud and Steam recording are enabled in the game. For missing KCM modules run `kcmshell6 --list`. Set LED modes separately in Studio; layer switching requires physical hardware support.

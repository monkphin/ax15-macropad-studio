"""Host-side labels and KDE setup for Macro Pad Studio. Never sent to the device."""
import json
import os
import re
import subprocess
from pathlib import Path
from xml.sax.saxutils import escape

# name, hardware token, icon, KDE setup instructions, command (if applicable)
CATALOG = [
    ('Firefox', 'ctrl-alt-shift-b', 'web', 'Add New → Application → Firefox', ''),
    ('Dolphin', 'win-e', 'folder', 'Usually built in: Dolphin / launch file manager. Verify in KDE.', ''),
    ('Discord', 'ctrl-alt-shift-d', 'chat', 'Add New → Application → Discord (if installed)', ''),
    ('Steam', 'ctrl-alt-shift-g', 'game', 'Add New → Application → Steam', ''),
    ('Steam Big Picture', 'ctrl-alt-shift-p', 'game', 'Add New → Command or Script (native Steam)', 'steam steam://open/bigpicture'),
    ('Move window to next screen', 'ctrl-alt-shift-m', 'screen', 'KWin → Move Window to Next Screen', ''),
    ('Tile left', 'win-left', 'left', 'KWin → Quick Tile Window to the Left (usually built in)', ''),
    ('Tile right', 'win-right', 'right', 'KWin → Quick Tile Window to the Right (usually built in)', ''),
    ('Maximise window', 'ctrl-alt-shift-x', 'screen', 'KWin → Maximize Window', ''),
    ('Overview', 'win-w', 'grid', 'KWin → Overview (usually built in)', ''),
    ('Mute microphone', 'ctrl-alt-shift-u', 'mic', 'Add New → Command or Script', 'wpctl set-mute @DEFAULT_AUDIO_SOURCE@ toggle'),
    ('Region screenshot', 'ctrl-alt-shift-s', 'camera', 'Spectacle → Capture Rectangular Region', ''),
    ('Record region', 'ctrl-alt-shift-r', 'camera', 'Spectacle → Record Region (if available)', ''),
    ('Audio settings', 'ctrl-alt-shift-a', 'speaker', 'Add New → Command or Script', 'kcmshell6 kcm_pulseaudio'),
    ('Lock computer', 'win-l', 'lock', 'KDE → Lock Session (usually built in)', ''),
    ('Volume down', 'volumedown', 'speaker', 'Native media key; no KDE setup needed.', ''),
    ('Volume up', 'volumeup', 'speaker', 'Native media key; no KDE setup needed.', ''),
    ('Mute output', 'mute', 'speaker', 'Native media key; no KDE setup needed.', ''),
    ('Play / pause', 'play', 'play', 'Native media key; no KDE setup needed.', ''),
    ('Previous track', 'prev', 'left', 'Native media key; no KDE setup needed.', ''),
    ('Next track', 'next', 'right', 'Native media key; no KDE setup needed.', ''),
    ('Stop media', 'stop', 'stop', 'Native media key; no KDE setup needed.', ''),
    ('Game volume down', 'ctrl-alt-shift-1', 'game', 'Add New → Command or Script; requires configured ax15-audio helper', '~/.local/bin/ax15-audio game down'),
    ('Mute game', 'ctrl-alt-shift-2', 'game', 'Add New → Command or Script; requires configured ax15-audio helper', '~/.local/bin/ax15-audio game mute'),
    ('Game volume up', 'ctrl-alt-shift-3', 'game', 'Add New → Command or Script; requires configured ax15-audio helper', '~/.local/bin/ax15-audio game up'),
    ('Music volume down', 'ctrl-alt-shift-4', 'music', 'Add New → Command or Script; requires configured ax15-audio helper', '~/.local/bin/ax15-audio music down'),
    ('Music volume up', 'ctrl-alt-shift-5', 'music', 'Add New → Command or Script; requires configured ax15-audio helper', '~/.local/bin/ax15-audio music up'),
    ('System Monitor', 'ctrl-alt-shift-f1', 'activity', 'Add New → Application → System Monitor', ''),
    ('OpenRGB', 'ctrl-alt-shift-f3', 'light', 'Add New → Application → OpenRGB (if installed)', ''),
    ('System Settings', 'ctrl-alt-shift-f5', 'settings', 'Add New → Application → System Settings', ''),
    ('Display sleep', 'ctrl-alt-shift-f11', 'screen', 'Power Management → Turn Off Screen (if available)', ''),
    ('Updates', 'ctrl-alt-shift-f12', 'settings', 'Add New → Application → Discover', ''),
    ('Do Not Disturb', 'ctrl-alt-shift-6', 'bell', 'Notifications → Toggle Do Not Disturb (if available)', ''),
    ('Clipboard history', 'win-v', 'clipboard', 'Klipper → Show Clipboard History (usually built in)', ''),
    ('Steam overlay', 'shift-tab', 'game', 'In-game Steam shortcut; verify Steam settings. No KDE global shortcut.', ''),
    ('MangoHud toggle', 'rshift-f12', 'activity', 'In-game MangoHud shortcut if enabled; verify MangoHud config.', ''),
]
ACTIONS = {row[0]: dict(zip(('label','token','icon','kde','command'), row)) for row in CATALOG}
ICONS = {
    'none':'', 'web':'<circle cx="12" cy="12" r="9"/><ellipse cx="12" cy="12" rx="4" ry="9"/><path d="M3 12h18"/>',
    'folder':'<path d="M3 6h7l2 3h9v11H3z"/>', 'chat':'<path d="M3 4h18v13H9l-6 4z"/>',
    'game':'<path d="M7 7h10q4 0 5 8t-5 3l-3-3h-4l-3 3q-6 5-5-3t5-8zM5 12h6M8 9v6M16 11h.1M19 14h.1"/>',
    'screen':'<rect x="3" y="4" width="18" height="13" rx="1"/><path d="M12 17v4M7 21h10"/>',
    'left':'<path d="M18 5l-7 7 7 7M11 12h10"/>', 'right':'<path d="M6 5l7 7-7 7M3 12h10"/>',
    'grid':'<rect x="3" y="3" width="7" height="7"/><rect x="14" y="3" width="7" height="7"/><rect x="3" y="14" width="7" height="7"/><rect x="14" y="14" width="7" height="7"/>',
    'mic':'<rect x="9" y="3" width="6" height="12" rx="3"/><path d="M5 11v2a7 7 0 0014 0v-2M12 20v2M8 22h8"/>',
    'camera':'<path d="M3 7h5l2-3h4l2 3h5v13H3z"/><circle cx="12" cy="13" r="4"/>',
    'speaker':'<path d="M3 9h5l5-5v16l-5-5H3zM17 8q6 4 0 8"/>',
    'lock':'<rect x="5" y="10" width="14" height="11" rx="2"/><path d="M8 10V7a4 4 0 018 0v3"/>',
    'play':'<path d="M5 4l11 8-11 8zM20 5v14"/>', 'stop':'<rect x="5" y="5" width="14" height="14"/>',
    'music':'<path d="M9 18V5l12-2v12M9 8l12-2"/><ellipse cx="6" cy="19" rx="3" ry="2"/><ellipse cx="18" cy="16" rx="3" ry="2"/>',
    'activity':'<path d="M2 12h5l3-8 4 16 3-8h5"/>', 'light':'<circle cx="12" cy="12" r="5"/><path d="M12 1v3M12 20v3M1 12h3M20 12h3M4 4l2 2M18 18l2 2M4 20l2-2M18 6l2-2"/>',
    'settings':'<circle cx="12" cy="12" r="4"/><path d="M12 2v4M12 18v4M2 12h4M18 12h4M5 5l3 3M16 16l3 3M5 19l3-3M16 8l3-3"/>',
    'bell':'<path d="M5 17h14l-2-3V9a5 5 0 00-10 0v5zM10 20h4"/>',
    'clipboard':'<rect x="5" y="5" width="14" height="17" rx="2"/><rect x="9" y="2" width="6" height="5"/><path d="M8 12h8M8 16h8"/>',
    'terminal':'<rect x="2" y="4" width="20" height="16"/><path d="M5 8l4 4-4 4M11 16h7"/>',
}

def sidecar(path):
    return Path(str(path) + '.ax15.json')

def load_meta(path):
    p = sidecar(path)
    if not p.exists():
        return []
    data = json.loads(p.read_text(encoding='utf-8'))
    if not isinstance(data, dict) or not isinstance(data.get('layers'), list):
        raise ValueError('Invalid AX15 metadata file')
    return data['layers']

def save_meta(path, layers):
    p = sidecar(path)
    tmp = p.with_name(p.name + '.tmp')
    tmp.write_text(json.dumps({'version':1,'layers':[x.get('meta',{}) for x in layers]}, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    os.replace(tmp, p)

def clean_meta(value):
    if not isinstance(value, dict):
        return {}
    return {k: str(value.get(k) or '').strip() for k in ('label','icon','kde','command')}

def pretty_token(token):
    if not token:
        return '(unassigned)'
    if ',' in token or '<' in token or '(' in token:
        return token
    aliases = {'ctrl':'Ctrl','alt':'Alt','shift':'Shift','win':'Meta','cmd':'Meta','rshift':'Right Shift','rctrl':'Right Ctrl','ralt':'Right Alt'}
    return '+'.join(aliases.get(p,p.upper() if len(p)==1 or re.fullmatch(r'f\d+',p) else p.title()) for p in token.split('-'))

def entries(layer):
    meta = layer.get('meta') or {}
    for r,row in enumerate(layer.get('buttons',[])):
        for c,token in enumerate(row):
            pos=f'R{r+1}C{c+1}'
            yield pos, token or '', clean_meta(meta.get(pos))
    for i,knob in enumerate(layer.get('knobs',[])):
        for direction in ('ccw','press','cw'):
            pos=f'K{i+1} {direction.upper()}'
            yield pos, knob.get(direction) or '', clean_meta(meta.get(pos))

def make_labels_svg(name, layers, rows, cols, size=14.0, columns=5, inverse=False):
    """A4 cut-out label sheets in real mm, one sheet per layer. A single SVG
    for the supplied layer(s); callers normally supply one layer at a time."""
    if not 5 <= size <= 22 or not 1 <= columns <= 8:
        raise ValueError('Label size 5–22 mm; columns 1–8')
    gap=2.0; pitch=size+gap
    if columns*pitch-gap>190:
        raise ValueError('Labels too wide for A4; reduce column count')
    bg,fg = ('#151515','#ffffff') if inverse else ('#ffffff','#111111')
    out=['<svg xmlns="http://www.w3.org/2000/svg" width="210mm" height="297mm" viewBox="0 0 210 297">',
         '<rect width="210" height="297" fill="white"/>',
         f'<text x="10" y="10" font-family="sans-serif" font-size="4">{escape(name)}</text>',
         '<text x="10" y="16" font-family="sans-serif" font-size="2.8">Print at 100% / actual size. Measure the test square before cutting.</text>',
         '<rect x="10" y="20" width="10" height="10" fill="none" stroke="black" stroke-width="0.2"/><text x="23" y="26" font-size="3" font-family="sans-serif">10 mm test</text>']
    y0=36.0
    for layer in layers:
        data=list(entries(layer))[:rows*cols]
        for i,(pos,token,m) in enumerate(data):
            x=10+(i%columns)*pitch; y=y0+(i//columns)*(size+5)
            label=m.get('label') or token or pos
            # Two lines, with width-scaled font size to avoid clipping.
            words=label.split(); lines=['']
            for w in words:
                if len(lines[-1]+' '+w)>12 and lines[-1] and len(lines)==1:
                    lines.append(w)
                else:
                    lines[-1]=(lines[-1]+' '+w).strip()
            icon=ICONS.get(m.get('icon','none'),'')
            out.append(f'<rect x="{x}" y="{y}" width="{size}" height="{size}" fill="{bg}" stroke="#777" stroke-width="0.18"/>')
            if icon:
                s=size*0.36/24
                out.append(f'<g transform="translate({x+size*0.32} {y+size*0.08}) scale({s})" fill="none" stroke="{fg}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{icon}</g>')
            start=y+size*(0.66 if icon else (0.43 if len(lines)>1 else 0.55))
            for j,line in enumerate(lines):
                font=min(size*0.19, size*0.88/(max(len(line),1)*0.58))
                out.append(f'<text x="{x+size/2}" y="{start+j*size*0.18}" fill="{fg}" font-family="sans-serif" font-weight="bold" font-size="{font}" text-anchor="middle">{escape(line)}</text>')
            out.append(f'<text x="{x+size/2}" y="{y+size+2.6}" text-anchor="middle" font-family="sans-serif" font-size="2.1">{pos}</text>')
        y0+=((len(data)+columns-1)//columns)*(size+5)+8
    if y0>291:
        raise ValueError('Labels do not fit on one A4 page')
    out.append('</svg>')
    return '\n'.join(out)

#!/usr/bin/python3
"""Register Anton AX15 shortcuts in the running Plasma session, without stealing shortcuts."""
import argparse, configparser, json, os, re, shlex, shutil, subprocess, sys, time
from pathlib import Path

HOME = Path.home()
DATA = Path(os.environ.get('XDG_DATA_HOME', HOME/'.local/share'))
CONFIG = Path(os.environ.get('XDG_CONFIG_HOME', HOME/'.config'))
SERVICE = 'org.kde.kglobalaccel'
BUS = ['busctl', '--user', '--json=short', 'call', SERVICE, '/kglobalaccel', 'org.kde.KGlobalAccel']
MOD = {'shift':0x02000000, 'ctrl':0x04000000, 'alt':0x08000000, 'win':0x10000000}
KEY = {'left':0x01000012, 'right':0x01000014}

# Tokens from the previously supplied anton-gaming preset.
APPS = {
 'ctrl-alt-shift-b': ('Firefox', ['firefox.desktop','org.mozilla.firefox.desktop']),
 'win-e': ('Dolphin', ['org.kde.dolphin.desktop']),
 'ctrl-alt-shift-d': ('Discord', ['discord.desktop','com.discordapp.Discord.desktop']),
 'ctrl-alt-shift-g': ('Steam', ['steam.desktop','com.valvesoftware.Steam.desktop']),
 'win-ctrl-shift-s': ('System Monitor', ['org.kde.plasma-systemmonitor.desktop','org.kde.ksysguard.desktop']),
 'win-ctrl-shift-r': ('OpenRGB', ['org.openrgb.OpenRGB.desktop','openrgb.desktop','OpenRGB.desktop']),
 'win-ctrl-shift-c': ('System Settings', ['systemsettings.desktop','org.kde.systemsettings.desktop']),
 'win-ctrl-shift-d': ('Discover', ['org.kde.discover.desktop']),
 'ctrl-alt-t': ('Konsole', ['org.kde.konsole.desktop']),
}
ACTIONS = {
 'ctrl-alt-shift-m': ('Move monitor','kwin',['Window to Next Screen']),
 'win-left': ('Tile left','kwin',['Window Quick Tile Left']),
 'win-right': ('Tile right','kwin',['Window Quick Tile Right']),
 'ctrl-alt-shift-x': ('Maximise','kwin',['Window Maximize']),
 'win-w': ('Overview','kwin',['Overview']),
 'ctrl-alt-shift-h': ('Do Not Disturb','plasmashell',['toggle do not disturb']),
 'ctrl-alt-shift-f': ('Fullscreen','kwin',['Window Fullscreen']),
 'win-ctrl-shift-left': ('Previous desktop','kwin',['Switch to Previous Desktop']),
 'win-ctrl-shift-right': ('Next desktop','kwin',['Switch to Next Desktop']),
 'win-v': ('Clipboard','klipper',['Show Clipboard History','show-klipper-popup']),
 'win-l': ('Lock','ksmserver',['Lock Session']),
}
HELPER = str(HOME/'.local/bin/ax15-control')
COMMANDS = {
 'ctrl-alt-shift-p': ('Big Picture',[HELPER,'bigpicture']),
 'ctrl-alt-shift-u': ('Mute microphone',['wpctl','set-mute','@DEFAULT_AUDIO_SOURCE@','toggle']),
 'ctrl-alt-shift-a': ('Audio output',[HELPER,'output']),
 'ctrl-alt-shift-j': ('Pick game',[HELPER,'pick','game']),
 'ctrl-alt-shift-k': ('Pick music',[HELPER,'pick','music']),
 'ctrl-alt-shift-l': ('Pick voice',[HELPER,'pick','voice']),
 'win-ctrl-shift-g': ('GPU monitor',[HELPER,'gpu']),
 'win-ctrl-shift-n': ('Network settings',['kcmshell6','kcm_networkmanagement']),
 'win-ctrl-shift-v': ('Display settings',['kcmshell6','kcm_kscreen']),
 'win-ctrl-shift-b': ('Bluetooth settings',['kcmshell6','kcm_bluetooth']),
 'win-ctrl-shift-j': ('System logs',[HELPER,'logs']),
 'win-ctrl-shift-f': ('Storage browser',[HELPER,'storage']),
 'win-ctrl-shift-o': ('Displays off',[HELPER,'display-off']),
 'win-ctrl-shift-h': ('Suspend',[HELPER,'suspend']),
}
for i,group in enumerate(('game','music','voice')):
    for j,act in enumerate(('down','mute','up')):
        COMMANDS[f'ctrl-alt-shift-{i*3+j+1}']=(f'{group.title()} {act}',[HELPER,group,act])
SPECTACLE = {'ctrl-alt-shift-s': ('Region screenshot',['RectangularRegion']), 'ctrl-alt-shift-r': ('Record region',['RecordRegion'])}
NATIVE = {'volumedown','volumeup','mute','prev','play','next','wheeldown','wheelup','click(middle)','shift-tab','rshift-f12','f12','ctrl-f12'}


def call(method, signature='', *args):
    cmd=BUS+[method]+([signature]+list(map(str,args)) if signature else [])
    p=subprocess.run(cmd,text=True,capture_output=True,timeout=15)
    if p.returncode: raise RuntimeError(p.stderr.strip() or p.stdout.strip() or method+' failed')
    if not p.stdout.strip(): return None
    return json.loads(p.stdout)['data'][0]


def array(values): return [str(len(values)),*map(str,values)]
def keycode(token):
    *mods,k=token.split('-')
    code=KEY.get(k,ord(k.upper()) if len(k)==1 else None)
    if code is None: raise ValueError(token)
    for m in mods: code |= MOD[m]
    return code

def sequence(code): return [code,0,0,0]
def packkeys(keys):
    out=[str(len(keys))]
    for seq in keys: out.extend(array(seq))
    return out

def readkeys(action):
    data=call('shortcutKeys','as',*array(action)) or []
    return [list(s[0]) for s in data if s and s[0] and any(s[0])]

def key_owner(code): return call('actionList','(ai)',*array(sequence(code))) or []
def available(code,component): return call('globalShortcutAvailable','(ai)s',*array(sequence(code)),component)
def actions_for(comp): return call('allActionsForComponent','as',*array([comp,'','',''])) or []
def get_action(comp, names):
    for a in actions_for(comp):
        if len(a)==4 and a[1].casefold() in [n.casefold() for n in names]: return a
    return None

def desktop_files():
    dirs=[DATA/'applications', HOME/'.local/share/flatpak/exports/share/applications', Path('/var/lib/flatpak/exports/share/applications')]
    dirs += [Path(x)/'applications' for x in os.environ.get('XDG_DATA_DIRS','/usr/local/share:/usr/share').split(':') if x]
    result={}
    for d in dirs:
        if not d.is_dir(): continue
        for f in d.rglob('*.desktop'):
            result.setdefault(str(f.relative_to(d)).replace('/','-'),f)
    return result

def parse_desktop(p):
    c=configparser.ConfigParser(interpolation=None,strict=False); c.optionxform=str
    c.read(p,encoding='utf-8'); return c

def find_app(label,ids,files):
    for id_ in ids:
        if id_ in files: return id_,files[id_]
    for id_,path in files.items():
        try:
            section=parse_desktop(path)['Desktop Entry']
            if section.get('Name','').casefold()==label.casefold() and section.get('Hidden','false')!='true': return id_,path
        except (configparser.Error,KeyError,OSError): pass
    raise RuntimeError('installed application desktop entry not found: '+label)

def desktop_quote(x):
    # Desktop Entry Exec syntax; no shell is used. Escape literal percent field codes.
    x=str(x).replace('%','%%')
    if re.fullmatch(r'[A-Za-z0-9_./:@+%=-]+',x): return x
    return '"'+x.replace('\\','\\\\\\\\').replace('"','\\\\"').replace('$','\\\\$').replace('`','\\\\`')+'"'

def command_file(label,token,argv):
    if not shutil.which(argv[0]): raise RuntimeError('command not found: '+argv[0])
    id_='anton-ax15-'+token+'.desktop'
    text='[Desktop Entry]\nType=Application\nName=AX15 — '+label+'\nExec='+' '.join(map(desktop_quote,argv))+'\nIcon=input-keyboard\nTerminal=false\nStartupNotify=false\nX-KDE-GlobalAccel-CommandShortcut=true\n'
    return id_,text

def save_state(state,path):
    tmp=path.with_suffix('.tmp'); tmp.write_text(json.dumps(state,indent=2)+'\n'); tmp.replace(path)

def register(action,code,new_service,state,journal,dry):
    old=readkeys(action)
    if any(s==sequence(code) or (s[0]==code and not any(s[1:])) for s in old): return 'ALREADY'
    owner=key_owner(code)
    if (owner and owner[:2]!=action[:2]) or not available(code,''):
        raise RuntimeError('shortcut already in use'+(': '+ ' / '.join(owner[2:] or owner[:2]) if owner else ''))
    if dry: return 'WOULD ADD'
    state['changes'].append({'action':action,'old':old,'code':code,'new_service':new_service})
    save_state(state,journal)
    if new_service: call('doRegister','as',*array(action))
    desired=old+[sequence(code)]
    call('setShortcutKeys','asa(ai)u',*array(action),*packkeys(desired),6 if new_service else 4)
    # Notify the real owner (KWin etc.) of its updated key set, as KDE's KCM does.
    if not new_service: call('setForeignShortcutKeys','asa(ai)',*array(action),*packkeys(desired))
    got=readkeys(action)
    if not any(s[0]==code and not any(s[1:]) for s in got): raise RuntimeError('KDE did not retain the requested key; inspect journal')
    return 'ADDED'

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--dry-run',action='store_true'); p.add_argument('--preset',type=Path,default=HOME/'Desktop/MacroPadStudio-master/presets/anton/anton-gaming.yaml')
    args=p.parse_args()
    if os.geteuid()==0: sys.exit('Run as your normal desktop user, not sudo.')
    import yaml
    config=yaml.safe_load(args.preset.read_text())
    tokens={x for layer in config['layers'] for row in layer['buttons'] for x in row if isinstance(x,str)}
    tokens.update(x for layer in config['layers'] for knob in layer['knobs'] for x in knob.values() if isinstance(x,str))
    expected=set(APPS)|set(ACTIONS)|set(COMMANDS)|set(SPECTACLE)|NATIVE
    missing=expected-tokens; unknown=tokens-expected
    if missing or unknown: print('Preset differs from original: absent:',sorted(missing),'unrecognised:',sorted(unknown))
    call('allMainComponents') # Fail before writing if KDE's live service is unreachable.
    stamp=time.strftime('%Y%m%d-%H%M%S')+'-'+str(os.getpid())
    backup=CONFIG/'anton-ax15'/'shortcut-backups'/stamp
    journal=backup/'journal.json'; state={'changes':[],'created_files':[]}
    folder=DATA/'kglobalaccel'
    if not args.dry_run:
        backup.mkdir(parents=True); folder.mkdir(parents=True,exist_ok=True)
        if (CONFIG/'kglobalshortcutsrc').exists(): shutil.copy2(CONFIG/'kglobalshortcutsrc',backup/'kglobalshortcutsrc')
        save_state(state,journal)
    files=desktop_files(); successes=0; failures=[]
    for token in sorted(tokens & (expected-NATIVE)):
        code=keycode(token); new=False; pending=None
        label=token
        try:
            if token in ACTIONS:
                label,comp,names=ACTIONS[token]
                action=get_action(comp,names)
                if action is None:
                    # Clipboard and lock may live in another component on different Plasma versions.
                    if token in ('win-v','win-l'):
                        for other in ('plasmashell','org.kde.klipper.desktop','kscreenlocker','ksmserver'):
                            action=get_action(other,names)
                            if action: break
                    if action is None: raise RuntimeError('KDE action not found in live registry')
            elif token in APPS:
                label,ids=APPS[token]; id_,source=find_app(label,ids,files)
                action=get_action(id_,['_launch'])
                if action is None:
                    action=[id_,'_launch',label,'Launch '+label]; new=True
                    pending=(folder/id_,source.read_bytes())
            elif token in SPECTACLE:
                label,names=SPECTACLE[token]; id_,source=find_app('Spectacle',['org.kde.spectacle.desktop'],files)
                action=get_action(id_,names)
                if action is None:
                    doc=parse_desktop(source)
                    name=next((n for n in names if 'Desktop Action '+n in doc),None)
                    if name is None: raise RuntimeError('installed Spectacle does not expose this desktop action')
                    action=[id_,name,'Spectacle',label]; new=True; pending=(folder/id_,source.read_bytes())
            else:
                label,argv=COMMANDS[token]; id_,content=command_file(label,token,argv)
                action=get_action(id_,['_launch'])
                if action is None: action=[id_,'_launch','AX15 — '+label,label]; new=True
                pending=(folder/id_,content.encode())
            # Check conflicts before creating any desktop files.
            old=readkeys(action)
            if not any(s[0]==code and not any(s[1:]) for s in old):
                owner=key_owner(code)
                if (owner and owner[:2]!=action[:2]) or not available(code,''):
                    raise RuntimeError('shortcut already in use'+(': '+' / '.join(owner[2:] or owner[:2]) if owner else ''))
                if pending and not args.dry_run:
                    dest,content=pending
                    if not dest.exists():
                        dest.write_bytes(content); dest.chmod(0o755)
                        state['created_files'].append(str(dest)); save_state(state,journal)
                    elif dest.name.startswith('anton-ax15-') and dest.read_bytes()!=content:
                        raise RuntimeError('existing AX15 command file differs; refusing to overwrite '+str(dest))
            result=register(action,code,new,state,journal,args.dry_run)
            print(f'{result:10} {label:24} {token}',flush=True); successes+=1
        except (OSError,RuntimeError,ValueError,KeyError,subprocess.SubprocessError) as exc:
            print(f'SKIPPED    {label:24} {token}: {exc}',flush=True); failures.append(label)
    print(f'\n{successes} confirmed/planned; {len(failures)} skipped; {len(tokens & NATIVE)} native or game-local bindings left alone.')
    if not args.dry_run: print('Backup and change journal:',backup)
    if failures: print('Skipped:',', '.join(failures)); return 1
    return 0

if __name__=='__main__': sys.exit(main())

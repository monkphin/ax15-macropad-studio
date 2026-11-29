#!/usr/bin/python3
import argparse, json, shutil, subprocess, sys, time
from pathlib import Path
import yaml

HERE=Path(__file__).resolve().parent
HOME=Path.home()
APP=HOME/'Desktop/MacroPadStudio-master'
parser=argparse.ArgumentParser(description='Install named three-layer AX15 preset and session helper; never uploads hardware or edits KDE shortcuts.')
parser.add_argument('--app',type=Path,default=APP)
parser.add_argument('--reference',type=Path,help='Known working preset YAML; use its orientation')
parser.add_argument('--orientation',choices=['normal','upsidedown','clockwise','counterclockwise'])
a=parser.parse_args()
app=a.app.expanduser().resolve()
if not (app/'app/ax15_actions.py').is_file(): sys.exit('Named Actions patch is not installed at '+str(app))
ref=(a.reference or app/'presets/3d-cad/asdfsdf.yaml').expanduser()
if a.orientation: orientation=a.orientation
elif ref.is_file():
    old=yaml.safe_load(ref.read_text())
    if (old.get('rows'),old.get('columns'),old.get('knobs'))!=(5,3,3): sys.exit('Reference geometry is not 5x3 + 3 knobs; specify --orientation from working preset.')
    orientation=old.get('orientation','normal')
else: sys.exit('Working preset not found. Supply --reference /path/to/working.yaml or --orientation as shown in Studio.')
if orientation not in ('normal','upsidedown','clockwise','counterclockwise'): sys.exit('Unknown orientation: '+str(orientation))
profile=json.loads((HERE/'layout.json').read_text())
layers=[]; meta=[]
for layer in profile:
    b=[x['token'] for x in layer['buttons']]
    width=5 if orientation in ('clockwise','counterclockwise') else 3
    knobs=[{d:x[d]['token'] for d in ('ccw','press','cw')} for x in layer['knobs']]
    layers.append({'buttons':[b[i:i+width] for i in range(0,15,width)],'knobs':knobs})
    m={}
    for i,x in enumerate(layer['buttons']): m[f'R{i//3+1}C{i%3+1}']={k:x[k] for k in ('label','icon','kde','command')}
    for i,knob in enumerate(layer['knobs']):
        for d,x in knob.items(): m[f'K{i+1} {d.upper()}']={k:x[k] for k in ('label','icon','kde','command')}
    meta.append(m)
text=yaml.safe_dump({'model':'ch57x-1','orientation':orientation,'rows':5,'columns':3,'knobs':3,'layers':layers},sort_keys=False)
tool=HOME/'.cargo/bin/ch57x-keyboard-tool'
if not tool.is_file(): sys.exit('Expected working CLI not found: '+str(tool))
p=subprocess.run([str(tool),'validate'],input=text,text=True,capture_output=True)
print(p.stdout+p.stderr,end='')
if p.returncode: sys.exit('Validation failed; nothing installed.')
folder=app/'presets/anton'; folder.mkdir(parents=True,exist_ok=True)
name=folder/'anton-gaming.yaml'; side=Path(str(name)+'.ax15.json'); helper=HOME/'.local/bin/ax15-control'; helper.parent.mkdir(parents=True,exist_ok=True)
for path in (name,side,helper):
    if path.exists(): shutil.copy2(path,path.with_name(path.name+'.backup-'+time.strftime('%Y%m%d-%H%M%S')))
name.write_text(text); side.write_text(json.dumps({'version':1,'layers':meta},ensure_ascii=False,indent=2)+'\n'); shutil.copy2(HERE/'ax15-control',helper); helper.chmod(0o755)
print('Installed:',name,'\nOrientation:',orientation,'\nHelper:',helper,'\nOpen MacroPad Studio → Editor → anton → anton-gaming. Save & apply when ready.')

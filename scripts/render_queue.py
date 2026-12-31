#!/usr/bin/env python3
# Navbatdagi (data/published.json ready_videos) fayli yo'q videolarni ketma-ket render qiladi.
# Ishlatish: python3 scripts/render_queue.py <scratchpad>   -> <scratchpad>/ready/*.mp4 va <scratchpad>/manifest.json (slot -> fayl)
import json, os, subprocess, glob, shutil, sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SP=sys.argv[1] if len(sys.argv)>1 else os.environ.get('SCRATCH','/tmp/suprunki')
os.makedirs(SP+'/ready',exist_ok=True); READY=SP+'/ready'; MAN=SP+'/manifest.json'
B=glob.glob('/opt/pw-browsers/chromium_headless_shell-*/chrome-headless-shell-linux64/chrome-headless-shell')[0]
man=json.load(open(MAN)) if os.path.exists(MAN) else {}
d=json.load(open(ROOT+'/data/published.json'))
jobs=[]
for ch in ('sprunki_core','hopnova'):
    for r in d[ch]['ready_videos']:
        if r.get('file') or r.get('style') in ('countdown','compilation') or r['slot'] in man: continue
        jobs.append((ch,r))
jobs.sort(key=lambda x:x[1]['slot'])
for ch,r in jobs:
    out=SP+'/r_q/'+r['slot'][:13].replace(':','')
    if os.path.isdir(out): shutil.rmtree(out)
    os.makedirs(out)
    env=dict(os.environ,REMOTION_BROWSER_EXECUTABLE=B,OUTPUT_DIR=out)
    if ch=='hopnova':
        args=['--format','hop','--minutes',str(r.get('minutes',3.5)),'--first',','.join(r['lanes'])]
        name=f"hop_{r['thumbnail'].split('-')[-1][:-4]}"
    else:
        st=r['style']; args=['--format','crew','--style',st]
        if r.get('featured'): args+=['--featured',r['featured']]
        if r.get('members'): args+=['--first',','.join(r['members'])]
        if r.get('theme')=='newyear': env['CREW_THEME']='newyear'
        name=f"{st}_{r.get('featured') or 'grp'}_{r['slot'][5:10]}"
    res=subprocess.run(['npm','run','make','--']+args,cwd=ROOT,env=env,capture_output=True,text=True)
    vids=glob.glob(out+'/*/video.mp4')
    if res.returncode or not vids:
        print('FAIL',r['slot'],res.stdout[-500:],res.stderr[-500:],flush=True); continue
    dst=f"{READY}/{name}.mp4"; shutil.move(vids[0],dst)
    if ch=='hopnova':
        jd=os.path.dirname(vids[0])
        subprocess.run(['npx','remotion','still','src/index.ts','HopThumbnail',r['thumbnail'],f'--props={jd}/props.json',f'--public-dir={jd}',f'--browser-executable={B}','--image-format=jpeg','--jpeg-quality=90'],cwd=ROOT,capture_output=True)
    for f in glob.glob(out+'/*/music.wav'): os.remove(f)
    try: os.remove(ROOT+'/data/history.json')
    except FileNotFoundError: pass
    man[r['slot']]=dst; json.dump(man,open(MAN,'w'),indent=1)
    print('OK',r['slot'],dst,flush=True)
print('ALLDONE',flush=True)

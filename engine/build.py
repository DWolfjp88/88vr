import json,random,os,shutil,re,glob,html
ROOT='/home/claude/88vr'
OUT=ROOT+'/dist'
# ---- albums: fixed random numbering (no chronological hints) ----
CW=['truman','eisenhower','kennedy','johnson','nixon','ford','carter','reagan','bush','stalin','khrushchev','brezhnev','andropov','chernenko','gorbachev','castro']
JP=['mutsuhito','okubo','ito','fukuzawa','yamagata','taisho','yoshinobu','saigo','kurosawa','mifune','kobayashi','akutagawa','mishima','tanizaki','kawabata','ghibli']
def numbering(names,seed):
    r=random.Random(seed);nums=list(range(1,len(names)+1));r.shuffle(nums);return {n:f'{k:02d}' for n,k in zip(names,nums)}
CWN=numbering(CW,8801);JPN=numbering(JP,8802)
json.dump({'cold-war':CWN,'meiji-japan':JPN},open(ROOT+'/engine/numbering.json','w'),indent=1)
shutil.rmtree(OUT,ignore_errors=True);os.makedirs(OUT+'/img')
for f in glob.glob(ROOT+'/img/*.webp')+glob.glob(ROOT+'/img/*.wav'):shutil.copy(f,OUT+'/img/')
tpl=open(ROOT+'/engine/coldwar.html').read()
jtpl=open(ROOT+'/engine/japan.html').read()
ctpl=open(ROOT+'/engine/japan-culture.html').read()
built=[]
for f in sorted(glob.glob(ROOT+'/data/*.json')):
    d=json.load(open(f));pid=d['id']
    if os.path.exists(f"{ROOT}/img/portrait-{pid}.webp"):d['photo']=f'portrait-{pid}.webp'
    for k,e in enumerate(d.get('easter_eggs',[])):
        for nm in ([f'egg-{pid}{k+1}.webp'] if len(d['easter_eggs'])>1 else [])+[f'egg-{pid}.webp']:
            if os.path.exists(f"{ROOT}/img/{nm}"):e['icon']=nm;break
    if d.get('photo_override'):d['photo']=d['photo_override']
    for g in d.get('gallery',[])+d.get('events',[]):
        if g.get('pic') and not os.path.exists(f"{ROOT}/img/{g['pic']}"):g['pic']=''
    if d['group'].startswith('cold-war') or d['group'] in('meiji-japan-history','meiji-japan-culture'):
        jp_=d['group'].startswith('meiji-japan');cu_=d['group']=='meiji-japan-culture'
        code=(JPN if jp_ else CWN)[pid];d['code']=('JP-' if jp_ else 'CW-')+code;path=f"{'jp' if jp_ else 'cw'}/{code}"
        page=((ctpl if cu_ else jtpl if jp_ else tpl).replace('{{DATA}}',json.dumps(d,ensure_ascii=False).replace('</','<\\/'))
                 .replace('{{TITLE}}',html.escape(d['name'].title())).replace('{{INTRO}}',('' if jp_ else 'FILE: ')+html.escape(d['name']))
                 .replace('{{EGGTXT}}',(lambda n:'hidden easter egg' if n==1 else f'{n} hidden easter eggs')(min(3,len(d.get('easter_eggs',[])))))
                 .replace('{{NEGGS}}',str(min(3,len(d.get('easter_eggs',[]))))))
    else: continue
    os.makedirs(f'{OUT}/{path}',exist_ok=True);open(f'{OUT}/{path}/index.html','w').write(page);built.append((d['group'],code,d['name'],path))
# ---- special: Mutsuhito (Meiji Japan) ----
m=open(ROOT+'/mutsuhito.html').read()
m=re.sub(r'(?<=[\("\'`])img/','../../img/',m)
jp=f"jp/{JPN['mutsuhito']}";os.makedirs(f'{OUT}/{jp}',exist_ok=True);open(f'{OUT}/{jp}/index.html','w').write(m)
built.append(('meiji-japan',JPN['mutsuhito'],'MUTSUHITO',jp))
# ---- student front page: logo only ----
open(OUT+'/index.html','w').write('''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>88 Virtual Reality</title>
<link href="https://fonts.googleapis.com/css2?family=Oswald:wght@700&display=swap" rel="stylesheet"><style>body{margin:0;min-height:100vh;display:grid;place-items:center;background:#050505;color:#f4f1ea;font:700 44px Oswald,sans-serif;letter-spacing:.05em;text-align:center}span{color:#c9a24a}</style></head>
<body><div>88 <span>VIRTUAL REALITY</span><div style="font:400 16px sans-serif;color:#888;margin-top:12px;letter-spacing:0">Scan a sticker to open a card.</div></div></body></html>''')
open(OUT+'/.nojekyll','w').write('')
QCD=json.load(open(ROOT+'/engine/quickcheck.json'));QJS=open(ROOT+'/engine/quickcheck.js').read()
idmap={}
for f in glob.glob(ROOT+'/data/*.json'):
    dd=json.load(open(f));idmap[dd['id']]=dd['name'].title()
idmap['mutsuhito']='Mutsuhito'
NUMS={**{k:'cw/'+v for k,v in CWN.items()},**{k:'jp/'+v for k,v in JPN.items()}}
for pid,path in NUMS.items():
    fp=f'{OUT}/{path}/index.html'
    if pid in QCD and os.path.exists(fp):
        h=open(fp).read();inj='<script>window.QC='+json.dumps(QCD[pid],ensure_ascii=False).replace('</','<\\/')+';window.QC_NAME='+json.dumps(idmap.get(pid,''),ensure_ascii=False)+(';window.QC_POS="right"' if pid=='mutsuhito' else '')+';</script><script>'+QJS+'</script>'
        h=h.replace('</body>',inj+'</body>',1) if '</body>' in h else h+inj
        open(fp,'w').write(h)
if os.path.isdir(ROOT+'/navidad'):shutil.copytree(ROOT+'/navidad',OUT+'/navidad',dirs_exist_ok=True)
json.dump(built,open(ROOT+'/engine/built.json','w'),indent=1)
for b in built:print(b)

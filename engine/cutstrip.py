import numpy as np,json,sys
from PIL import Image,ImageOps
def cut(path):
    im=ImageOps.exif_transpose(Image.open(path)).convert('RGB');a=np.asarray(im).astype(int)
    white=(a.min(axis=2)>235);col=white.mean(axis=0)>0.97;row=white.mean(axis=1)>0.97
    segs=[];s=None
    for x,w in enumerate(col):
        if not w and s is None:s=x
        if w and s is not None:
            if x-s>40:segs.append((s,x))
            s=None
    if s is not None and len(col)-s>40:segs.append((s,len(col)))
    ys=np.where(~row)[0];y0,y1=ys.min(),ys.max()+1;t=[]
    for x0,x1 in segs:
        sub=~white[y0:y1,x0:x1];r=np.where(sub.mean(axis=1)>0.03)[0];t.append(im.crop((x0,y0+r.min(),x1,y0+r.max()+1)))
    return t
for arg in sys.argv[1:]:
    path,pid=arg.split('=');t=cut(path)
    if len(t)!=5:
        im=ImageOps.exif_transpose(Image.open(path)).convert('RGB');W,H=im.size;w=W/5;m=int(w*.012)
        t=[im.crop((int(i*w)+m,m,int((i+1)*w)-m,H-m)) for i in range(5)];print(pid,'equal split')
    print(pid,len(t))
    d=json.load(open(f'data/{pid}.json'))
    for i,x in enumerate(t,1):
        x.thumbnail((700,700));nm=f'ev-{pid}-{i}.webp';x.save('img/'+nm,'WEBP',quality=85);d['events'][i-1]['pic']=nm
    json.dump(d,open(f'data/{pid}.json','w'),ensure_ascii=False,indent=1)

# builds t/100000/<handle>.jpg : artist link preview card (same design as the owner-drawn card, og_client.js)
# used when the owner has not saved a card yet. python3 tools/og/artist.py <handle> [outdir]  (run by mk.py for id 100000)
import json,sys,io,os,re,math,urllib.request
from PIL import Image,ImageDraw,ImageFont,ImageFilter,features
import numpy as np
h=sys.argv[1]
assert re.fullmatch(r'[A-Za-z0-9_]{1,15}',h)
OUT=sys.argv[2] if len(sys.argv)>2 else 't/100000'
D=os.path.dirname(os.path.abspath(__file__))
UA={'User-Agent':'shillscope-og'}
API='https://shillscope.amiraphist.workers.dev'
def get(u,t=40): return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=t).read()
j=json.loads(get(f'{API}/api/artist?h={h}'))
try: c=json.loads(get(f'{API}/api/artist/cfg?h={h}'))
except Exception: c={}
cfg=c.get('cfg') or {}
works=[w for w in (j.get('works') or []) if w.get('fa') and w.get('id')]
hide=set(cfg.get('hide') or [])
works=[w for w in works if f"{w['fa']}/{w['id']}" not in hide]
by={f"{w['fa']}/{w['id']}":w for w in works}
ring=[by[k] for k in (cfg.get('ring') or []) if k in by]
if ring: S=ring
else:
    S=[by[k] for k in (cfg.get('pick') or []) if k in by]
    S+= [w for w in works if w not in S]
if not S: print('no works',h); sys.exit(0)
AS='https://assets.objkt.media/file/assets-003/'
def wimg(w):
    for u in (AS+f"{w['fa']}/{w['id']}/display", AS+f"{w['fa']}/{w['id']}/thumb400"):
        try:
            im=Image.open(io.BytesIO(get(u)));im.seek(0);return im.convert('RGB')
        except Exception: pass
    return None
wi=[]
for w in S:
    if len(wi)==5: break
    im=wimg(w)
    if im: wi.append(im)
if not wi: print('no images',h); sys.exit(0)
x=j.get('x') or {}; o=j.get('objkt') or {}
name=(x.get('name') or o.get('alias') or h).strip()
name=re.sub(r'[\U00010000-\U0010FFFF\u2600-\u27BF\uFE0F\u200d]','',name).strip() or h
av=None
for u in (x.get('avatar'),o.get('logo')):
    if not u: continue
    try: av=Image.open(io.BytesIO(get(u))).convert('RGB');break
    except Exception: pass
CLM=bool(c.get('claimed')); VER=bool(x.get('verified'))

K=2; W,H=1200,630
def S2(v): return int(round(v*K))
img=Image.new('RGB',(W*K,H*K),(11,6,7))
# radial glows
yy,xx=np.mgrid[0:H*K,0:W*K].astype(np.float32)/K
a=np.asarray(img).astype(np.float32)
for cx,cy,rx,ry,col,al in ((890,346,560,384,(170,20,28),.55),(120,0,480,400,(110,14,20),.55)):
    d=np.sqrt(((xx-cx)/rx)**2+((yy-cy)/ry)**2); t=np.clip(1-d,0,1)*al
    a=a*(1-t[...,None])+np.array(col,np.float32)*t[...,None]
img=Image.fromarray(a.clip(0,255).astype(np.uint8))
def over(layer):  # alpha composite RGBA layer onto img
    global img; img=Image.alpha_composite(img.convert('RGBA'),layer).convert('RGB')
def font(p,s,w=None):
    F=ImageFont.truetype(p,S2(s))
    if w:
        try: F.set_variation_by_axes([14,w] if 'Inter' in p else [w])
        except Exception: pass
    return F
MONO=D+'/JetBrainsMono.ttf'; INTER=D+'/Inter.ttf'; VAZ=D+'/Vazirmatn.ttf'
RED=(224,36,43)
# tracking boxes
L1=Image.new('RGBA',img.size,(0,0,0,0)); g=ImageDraw.Draw(L1)
PT=[[40,60,.35,'art'],[300,40,.8,''],[520,95,.5,'1/1'],[610,30,.3,''],[1110,60,.7,'collect'],[1150,300,.4,''],[1080,500,.85,'mint'],[820,560,.55,''],[600,520,.75,'artist'],[430,590,.3,''],[330,520,.5,'tez'],[30,600,.6,'']]
def rgba(al): return RED+(int(255*max(0,min(1,al))),)
for i in range(1,len(PT)):
    A,B=PT[i-1],PT[i]; al=.55*min(A[2],B[2])+.05
    g.line([(S2(A[0]),S2(A[1])),(S2(B[0]),S2(B[1]))],fill=rgba(al),width=K)
    if i>2 and i%3==0:
        C=PT[i-3]; g.line([(S2(B[0]),S2(B[1])),(S2(C[0]),S2(C[1]))],fill=rgba(al*.4),width=K)
f12=font(MONO,12,500)
for px,py,z,l in PT:
    s=(8+z*22)*1.7; al=.55+z*.45; lw=max(1,round((1.2 if z>.6 else .8)*K))
    g.rectangle([S2(px-s/2),S2(py-s/2),S2(px+s/2),S2(py+s/2)],outline=rgba(al),width=lw)
    g.rectangle([S2(px-1),S2(py-1),S2(px+1),S2(py+1)],fill=rgba(al))
    if l and z>.35: g.text((S2(px+s/2+5),S2(py-s/2+15)),l,font=f12,fill=rgba(al),anchor='ls')
over(L1)
# ring: 5 cards, perspective by vertical strips
RC=(858,290);CW,CH,F=236,318,1100
pos=[(0,0,0),(-140,-90,32),(140,-90,-32),(-236,-260,50),(236,-260,-50)]
N=60
def card(im,p):
    ox,oz,rd=p; r=math.radians(rd); pts=[]
    for k in range(N+1):
        u=k/N; lx=(u-.5)*CW; X=ox+lx*math.cos(r); Z=oz-lx*math.sin(r); sc=F/(F-Z); pts.append((RC[0]+X*sc,sc))
    T=lambda q:RC[1]-CH/2*q[1]; Bm=lambda q:RC[1]+CH/2*q[1]
    poly=[(q[0],T(q)) for q in pts]+[(q[0],Bm(q)) for q in reversed(pts)]
    # shadow
    sh=Image.new('L',img.size,0); ImageDraw.Draw(sh).polygon([(S2(px),S2(py+24)) for px,py in poly],fill=int(255*.6))
    sh=sh.filter(ImageFilter.GaussianBlur(S2(25)))
    layer=Image.new('RGBA',img.size,(0,0,0,0)); layer.putalpha(sh); over(layer)
    # image strips
    cr=CW/CH; ir=im.width/im.height; sw,shh,sx,sy=im.width,im.height,0,0
    if ir>cr: sw=im.height*cr; sx=(im.width-sw)/2
    else: shh=im.width/cr; sy=(im.height-shh)/2
    cl=Image.new('RGBA',img.size,(0,0,0,0))
    for k in range(N):
        A,B=pts[k],pts[k+1]; u=k/N
        hh=CH*(A[1]+B[1])/2; xl=min(A[0],B[0]); wd=abs(B[0]-A[0])+.6
        box=(int(sx+u*sw),int(sy),max(int(sx+u*sw)+1,int(sx+(u+1/N)*sw+.999)),int(sy+shh))
        st=im.crop(box).resize((max(1,S2(wd)+1),max(1,S2(hh))),Image.BILINEAR)
        cl.paste(st,(S2(xl),S2(RC[1]-hh/2)))
    # rounded mask: polygon, then round corners by masking circles
    m=Image.new('L',img.size,0); md=ImageDraw.Draw(m); md.polygon([(S2(a),S2(b)) for a,b in poly],fill=255)
    P0,P1=pts[0],pts[N]
    for P in (P0,P1):
        rr=16*P[1]; side=1 if P is P0 else -1; d=1 if P1[0]>P0[0] else -1
        xin=P[0]+side*d*rr
        for yc,sgn in ((T(P)+rr,-1),(Bm(P)-rr,1)):
            # clear the corner square then add back the quarter circle
            x0,x1=sorted([P[0],xin]); y0,y1=sorted([yc,yc+sgn*rr])
            md.rectangle([S2(x0)-1,S2(y0),S2(x1),S2(y1)],fill=0)
            md.ellipse([S2(xin-rr),S2(yc-rr),S2(xin+rr),S2(yc+rr)],fill=255)
    cl.putalpha(Image.fromarray(np.minimum(np.asarray(cl.getchannel('A')),np.asarray(m))))
    over(cl)
for i in (3,4,1,2,0):
    if i<len(wi): card(wi[i],pos[i])
# left column
L=70; y=108; d=ImageDraw.Draw(img)
if av:
    s=min(av.size); a2=av.crop(((av.width-s)//2,(av.height-s)//2,(av.width-s)//2+s,(av.height-s)//2+s)).resize((S2(150),S2(150)),Image.LANCZOS)
    mk=Image.new('L',a2.size,0); ImageDraw.Draw(mk).rounded_rectangle([0,0,a2.width-1,a2.height-1],radius=S2(26),fill=255)
    img.paste(a2,(S2(L),S2(y)),mk)
    lay=Image.new('RGBA',img.size,(0,0,0,0)); ImageDraw.Draw(lay).rounded_rectangle([S2(L),S2(y),S2(L+150),S2(y+150)],radius=S2(26),outline=(255,255,255,46),width=K); over(lay)
y=318
rtl=bool(re.search(r'[\u0600-\u06FF]',name))
NF=VAZ if rtl else INTER
kw={'layout_engine':ImageFont.Layout.RAQM} if features.check('raqm') else {}
def nfont(s):
    F=ImageFont.truetype(NF,S2(s),**kw)
    try: F.set_variation_by_axes([14,700] if NF==INTER else [700])
    except Exception: pass
    return F
fs=58; nf=nfont(fs)
d=ImageDraw.Draw(img)
while d.textlength(name,font=nf)>S2(430) and fs>30: fs-=2; nf=nfont(fs)
lay=Image.new('RGBA',img.size,(0,0,0,0)); g=ImageDraw.Draw(lay)
g.text((S2(L),S2(y+20)),name,font=nf,fill=(241,241,241,255),anchor='ls')
bx=L+g.textlength(name,font=nf)/K+14; by=y+20-fs*.36
if CLM:
    g.ellipse([S2(bx+13-11.5),S2(by-11.5),S2(bx+13+11.5),S2(by+11.5)],outline=RED+(255,),width=S2(3.4))
    g.ellipse([S2(bx+13-3.1),S2(by-3.1),S2(bx+13+3.1),S2(by+3.1)],fill=RED+(255,)); bx+=40
if VER:
    # blue scalloped badge approximated by a 12-point star + circle, white tick
    cx,cy,R=bx+14,by,14
    star=[(S2(cx+(R if k%2==0 else R*.86)*math.cos(k*math.pi/12)),S2(cy+(R if k%2==0 else R*.86)*math.sin(k*math.pi/12))) for k in range(24)]
    g.polygon(star,fill=(29,155,240,255)); g.ellipse([S2(cx-R*.88),S2(cy-R*.88),S2(cx+R*.88),S2(cy+R*.88)],fill=(29,155,240,255))
    sc=28/22; ox,oy=bx,by-14
    tick=[(9.6,14.6),(6.4,11.4),(7.7,10.1),(9.6,12.0),(14.3,7.2),(15.6,8.5)]
    g.polygon([(S2(ox+px*sc),S2(oy+py*sc)) for px,py in tick],fill=(255,255,255,255))
g.text((S2(L),S2(y+60)),'@'+h,font=font(MONO,24,400),fill=(241,241,241,153),anchor='ls')
g.rounded_rectangle([S2(L),S2(y+100),S2(L+64),S2(y+103)],radius=S2(2),fill=RED+(255,))
f31=font(MONO,31,400)
g.text((S2(L),S2(y+155)),'all my art,',font=f31,fill=(241,241,241,255),anchor='ls')
g.text((S2(L),S2(y+195)),'in one place',font=f31,fill=(241,241,241,255),anchor='ls')
g.text((S2(L),S2(582)),'shillscope.art/'+h,font=font(MONO,20,400),fill=(241,241,241,128),anchor='ls')
f30=font(MONO,30,700); w1=g.textlength('shill',font=f30)/K; w2=g.textlength('scope',font=f30)/K
pw=w1+w2+48; pxl=W-56-pw; pyt=534
g.rounded_rectangle([S2(pxl),S2(pyt),S2(pxl+pw),S2(pyt+56)],radius=S2(28),fill=(255,255,255,15),outline=(255,255,255,36),width=K)
g.text((S2(pxl+24),S2(pyt+38)),'shill',font=f30,fill=(241,241,241,255),anchor='ls')
g.text((S2(pxl+24+w1),S2(pyt+38)),'scope',font=f30,fill=RED+(255,),anchor='ls')
over(lay)
out=img.resize((W,H),Image.LANCZOS)
os.makedirs(OUT,exist_ok=True)
p=f'{OUT}/{h.lower()}.jpg'; out.save(p,'JPEG',quality=88,optimize=True,progressive=True)
print('ok',p,os.path.getsize(p))

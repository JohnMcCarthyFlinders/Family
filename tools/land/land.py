"""How the landscapes in oak/land/ were made (25 Dec 2026, second version). Kept as a record; it needs its captures to run again.

Colour: Sentinel-2 cloudless 2023, https://cloudless.eox.at by EOX IT Services GmbH (Contains modified Copernicus Sentinel
        data [2023]), CC BY-NC-SA 4.0: free for non-commercial use with this credit, and the pictures made from it
        (land/*-sat.webp, *-sat-s.webp, *-mask.webp) carry the same licence. Motorways, towns and big roofs are painted out.
Shape:  Terrain Tiles on AWS (terrarium, zooms 10 and 11), with the zoom 9 grid from bake.py (bake/el.npy) for the gaps.
Print:  the 1940 Bartholomew sheet stitched by bake.py (bake/sheet.png). Its blue lines also guide the Suir and Blackwater.
The workspace cannot reach these addresses, so all were captured with the cloud browser.

For each landscape it writes: NAME.webp the printed map; NAME-sat.webp and -sat-s.webp the satellite picture, fine and small;
NAME-shape.webp red = open sky, green and blue = slope; NAME-mask.webp red = sun, green = water, blue = trees (as RGB
in the browser: r sun, g water, b trees; shape r and g slope, b open sky); NAME-h.png heights, metres * 20 + 4000.
If the edges change, change oak/lands.js to match (w, d, gw, gh, relief, lon, lat).
"""
import glob, math, json, sys, numpy as np, cv2
D='/tmp/claude-tool-results/1548b416-d054-5fbd-b468-2a3bcab80584/mcp-remote-browser-blob-'
F={'kimg00':'c5505351','kimg01':'33a09598','kimg10':'068a7a32','kimg11':'1cbcd826','kimg20':'9a01f885','kimg21':'cf4d7691','kimg30':'da0cf89f','kimg31':'b4c21632',
'wimg00':'037bf9e4','wimg01':'9cb7cff6','wimg02':'047d0eaa','wimg10':'2b5b4c2f','wimg11':'f2176ab1','wimg12':'d81d5a73','wimg20':'a199c7e8','wimg21':'557da7ce','wimg22':'176c476d',
'p_dow':'d52971f9','p_bla':'0bd2a4e4','p_cul':'44a4e90c','p_sli':'1c0e80d9','p_you':'62576933','p_gla':'1163836d','p_mul':'0a20bd27','p_kil':'e39ea7e8',
'kdem00':'2ed65f11','kdem10':'48a76c8f','wdem00':'267e9b92','wdem01':'cb7a8d23','wdem10':'ea4e1d13','wdem11':'5ba3948f'}
C={n:(z,la,lo) for v in json.load(open('cap.json')).values() for n,z,la,lo in v}
def G(z):
    N=256*2**z; return (lambda lo:(lo+180)/360*N),(lambda la:(1-math.asinh(math.tan(math.radians(la)))/math.pi)/2*N)
def shot(n):
    im=cv2.imread(glob.glob(D+'*'+F[n]+'.png')[0]); z,la,lo=C[n]; X,Y=G(z); return im,z,X(lo)-950+14,Y(la)-495+185      # image, zoom, world px of its top left corner
def mosaic(names,z,x0,y0,w,h,near=False):
    """Everything laid out on zoom z, top left x0,y0, size w,h; later names lie on top, with soft edges."""
    out=np.zeros((h,w,3),np.float32); seen=np.zeros((h,w),np.float32)
    for n in names:
        im,zz,x,y=shot(n); k=2.0**(z-zz); im=im[6:-8,6:-8]; x+=6; y+=6; M=np.float32([[k,0,x*k-x0+(k-1)/2],[0,k,y*k-y0+(k-1)/2]]); f=cv2.INTER_NEAREST if near else cv2.INTER_CUBIC if k>1 else cv2.INTER_AREA
        a=cv2.warpAffine(im.astype(np.float32),M,(w,h),flags=f); e=np.zeros(im.shape[:2],np.float32); b=2 if near else 26; e[b:-b,b:-b]=1
        if not near: e=cv2.GaussianBlur(e,(0,0),b/2.6)
        m=cv2.warpAffine(e,M,(w,h),flags=cv2.INTER_NEAREST if near else cv2.INTER_LINEAR); m=np.where(seen<.02,(cv2.warpAffine(np.ones_like(e),M,(w,h),flags=cv2.INTER_NEAREST)>0)*1.,m).astype(np.float32); out=out*(1-m[...,None])+a*m[...,None]; seen=np.maximum(seen,m)
    return out,seen
def height(names,z,x0,y0,w,h):
    a,s=mosaic(names,z,x0,y0,w,h,True); e=a[...,2]*256+a[...,1]+a[...,0]/256-32768; e[s<.5]=0; m=cv2.medianBlur(np.clip(e,-300,1200).astype(np.float32),5); return np.where(np.abs(e-m)>14,m,e).astype(np.float32),s
old=np.load('bake/el.npy'); EX,EY=243*256*8,167*256*8
sheet=cv2.imread('bake/sheet.png'); S=.8005; Xs,Ys=G(12); sx0,sy0=Xs(-8.4111)-935,Ys(52.6065)-325
SUN=np.array([-.86,.27,-.43]); SUN/=np.linalg.norm(SUN)
def lift(m,relief): m=np.maximum(m,0); t=np.clip((m-220)/480,0,1); return m/1000*relief
def region(name,lo0,lo1,la0,la1,TW,GW,units,relief,imgs,iz,dems,dz):
    X,Y=G(iz); a,b,c,d=X(lo0),Y(la1),X(lo1),Y(la0); w,h=c-a,d-b; k=TW/w; TH=int(round(h*k)); GH=int(round(GW*h/w))
    # satellite colour on the texture grid
    z=iz if k<=1.02 else iz+1; q=2.0**(z-iz); W,H=int(math.ceil(w*q)),int(math.ceil(h*q)); im,seen=mosaic(imgs,z,a*q,b*q,W,H); im=cv2.resize(im,(TW,TH),interpolation=cv2.INTER_AREA if TW<W else cv2.INTER_CUBIC)/255; seen=cv2.resize(seen,(TW,TH))
    # elevation
    XX,YY=G(dz); r=2.0**(dz-iz); W2,H2=int(math.ceil(w*r)),int(math.ceil(h*r)); e,se=height(dems,dz,a*r,b*r,W2,H2)
    f=2.0**(12-iz); u,v=np.meshgrid(((a+(np.arange(W2)+.5)/r)*f-EX)/8-.5,((b+(np.arange(H2)+.5)/r)*f-EY)/8-.5); o=cv2.remap(old,u.astype(np.float32),v.astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    ok=se>.5; print(name,'elevation: new against old, metres:',round(float(np.abs(e-o)[ok&(o>5)].mean()),1),'covered',ok.mean().round(3)); e=np.where(ok&(np.abs(e-o)<90),e,o)
    sm=cv2.GaussianBlur(e,(0,0),1.1); el=cv2.resize(sm,(TW,TH),interpolation=cv2.INTER_CUBIC); el=cv2.GaussianBlur(el,(0,0),max(.8,TW/W2*.7))
    # ---- masks from the picture ----
    B,Gc,R=im[...,0],im[...,1],im[...,2]; mx=im.max(2); mn=im.min(2); lum=im@np.array([.114,.587,.299],np.float32); green=Gc-(R+B)/2
    dark=(mx<.275)&(green<.040)&(el<13)&(np.hypot(cv2.Sobel(el,cv2.CV_32F,1,0),cv2.Sobel(el,cv2.CV_32F,0,1))<16); dark=cv2.morphologyEx(dark.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3))); n,lab,st,_=cv2.connectedComponentsWithStats(dark,connectivity=8); keep=np.zeros(n,bool); keep[1:]=st[1:,4]>TW*TW/2048**2*300; water=keep[lab]|(cv2.resize((o<-.5).astype(np.float32),(TW,TH))>.6)&(mx<.36)&(green<.05)
    water=cv2.morphologyEx(water.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5))); wat=cv2.GaussianBlur(water.astype(np.float32),(0,0),1.1)
    # paint out motorways, towns and big roofs: pale or colourless spots become the fields around them
    grey=((mx-mn)<.10)&(lum>.20)|(lum>.52); grey&=(water==0)&(el<330); g2=cv2.dilate(grey.astype(np.uint8),np.ones((3,3))); g2=cv2.GaussianBlur(g2.astype(np.float32),(0,0),1.3)[...,None]
    ig=(1-np.clip(g2*1.6,0,1))*(1-wat[...,None]); fill=np.zeros_like(im); need=np.ones((TH,TW,1),np.float32)
    for sg in(5,14,40): bw=cv2.GaussianBlur(ig,(0,0),sg)[...,None]; t=cv2.GaussianBlur(im*ig,(0,0),sg)/np.maximum(bw,1e-4); m=np.clip(bw*4,0,1)*need; fill+=t*m; need=need-m
    rng=np.random.default_rng(3); grain=cv2.GaussianBlur(rng.standard_normal((TH,TW)).astype(np.float32),(0,0),1.6); grain/=grain.std(); fill*=1+.10*grain[...,None]; g2=np.clip(g2*1.5,0,1)*.86; im=im*(1-g2)+fill*g2
    # colour: open up the shadows, calm the emerald, bring back crispness
    lin=np.clip(im,0,1)**2.2; lin=lin/(lin+.30)*1.30*1.9; y=(lin@np.array([.114,.587,.299],np.float32))[...,None]; lin=y+(lin-y)*.86; lin*=np.array([.80,.97,1.16],np.float32); sh=lin-cv2.GaussianBlur(lin,(0,0),1.5); lin=np.clip(lin+sh*.9,.002,1); hi=np.clip((el-300)/260,0,1)[...,None]; lin=lin*(1+hi*.55)
    pr=np.zeros((TH,TW,3),np.float32); X12=(a+(np.arange(TW)+.5)/k)*f; Y12=(b+(np.arange(TH)+.5)/k)*f; u,v=np.meshgrid((X12-sx0)*S-.5,(Y12-sy0)*S-.5); hv=np.zeros(sheet.shape[:2],np.float32); hv[(sheet.sum(2)>5)]=1; hv=cv2.GaussianBlur(cv2.erode(hv,np.ones((25,25))),(0,0),14); tx=cv2.remap(sheet.astype(np.float32)/255,u.astype(np.float32),v.astype(np.float32),cv2.INTER_AREA if 0 else cv2.INTER_LINEAR); hv=cv2.remap(hv,u.astype(np.float32),v.astype(np.float32),cv2.INTER_LINEAR)[...,None]
    # rivers: the cheapest path along the printed blue and the valley floor, between towns that stand on them
    from skimage.graph import route_through_array
    blue=np.clip((cv2.GaussianBlur(tx[...,0]-tx[...,2],(0,0),.8)+.02)/.055,0,1)*np.clip(hv[...,0]*3-2,0,1); cw,ch=TW//2,TH//2; bl=cv2.resize(blue,(cw,ch),interpolation=cv2.INTER_AREA); ec=cv2.resize(el,(cw,ch),interpolation=cv2.INTER_AREA); wc=cv2.resize(wat,(cw,ch),interpolation=cv2.INTER_AREA); cost=.03+(1-np.maximum(bl,np.clip(wc*2,0,1)))**2+np.clip(ec/40,0,6)*.25; riv=np.zeros((ch,cw),np.float32)
    LINES=[([(52.352,-7.703),(52.361,-7.579)] if 0 else [(52.352,-7.703),(52.361,-7.579),(52.344,-7.413),(52.328,-7.318),(52.264,-7.12),(52.274,-7.0)],4.2),([(52.133,-8.64),(52.139,-8.275),(52.14,-7.93),(52.145,-7.85),(51.99,-7.85)],3.6),([(52.42,-7.93),(52.373,-7.93),(52.352,-7.703)],2.6)]
    for pts,wd in LINES:
        q=[(int(((Y(la)-b)*k)/2),int(((X(lo)-a)*k)/2)) for la,lo in pts]
        for p0,p1 in zip(q,q[1:]):
            if not all(0<=r<ch and 0<=c_<cw for r,c_ in(p0,p1)):
                continue
            path,_=route_through_array(cost,p0,p1,fully_connected=True,geometric=True); pp=np.array(path,np.float32)[:,::-1]; kn=np.hanning(9); kn/=kn.sum(); pq=np.pad(pp,((4,4),(0,0)),'edge'); pp=np.stack([np.convolve(pq[:,t],kn,'valid') for t in(0,1)],1); cv2.polylines(riv,[np.round(pp*16).astype(np.int32)],False,1.,max(1,int(round(wd*TW/3072*(units/66)**-.6*.85))),cv2.LINE_AA,4)
    bn=((cv2.GaussianBlur(blue,(0,0),1.5)>.22)&(el<30)).astype(np.uint8); n,lab,st,_=cv2.connectedComponentsWithStats(bn,connectivity=8); kp=np.zeros(n,np.float32); kp[1:]=st[1:,4]>TW*TW/3072**2*1500; wat=np.maximum(wat,np.clip(cv2.GaussianBlur(kp[lab]*blue,(0,0),1.3)*2,0,1)); wat=np.maximum(wat,cv2.resize(cv2.GaussianBlur(riv,(0,0),.7),(TW,TH),interpolation=cv2.INTER_CUBIC)); wat=np.clip(wat,0,1).astype(np.float32); tree=None
    paper=np.array([.60,.74,.78],np.float32)*(1+.015*cv2.GaussianBlur(grain,(0,0),3)[...,None]); miss=np.clip(1-seen,0,1)[...,None]
    pale=cv2.GaussianBlur(lin,(0,0),60)
    # trees: woods and hedges are the dark greens; a hedge is darker than the field beside it
    l2=cv2.GaussianBlur(lin@np.array([.114,.587,.299],np.float32),(0,0),.8); loc=cv2.GaussianBlur(l2,(0,0),7); wood=np.clip((.085-loc)/.04,0,1)*(el<420); hedge=np.clip((loc*.80-l2)/(loc*.22+1e-4),0,1); tree=np.clip(np.maximum(wood,hedge*.75),0,1)*(1-np.clip(wat*3,0,1))*(el>1)
    # ---- shape and light ----
    zz=lift(el,relief); per=units/TW; gx=cv2.Sobel(zz,cv2.CV_32F,1,0,ksize=3)/8/per; gy=cv2.Sobel(zz,cv2.CV_32F,0,1,ksize=3)/8/per; nr=np.dstack([-gx,np.ones_like(gx),-gy]); nr/=np.linalg.norm(nr,axis=2,keepdims=True)
    sw,shh=TW//2,TH//2; zs=cv2.resize(zz,(sw,shh),interpolation=cv2.INTER_AREA); P=per*2; hor=np.full_like(zs,-9.); dx,dy=SUN[0]/math.hypot(SUN[0],SUN[2]),SUN[2]/math.hypot(SUN[0],SUN[2]); tn=SUN[1]/math.hypot(SUN[0],SUN[2])
    st=1.5
    while st<260: M=np.float32([[1,0,-dx*st],[0,1,-dy*st]]); hor=np.maximum(hor,(cv2.warpAffine(zs,M,(sw,shh),borderMode=cv2.BORDER_REPLICATE)-zs)/(st*P)); st*=1.035; st+=.6
    vis=np.clip((tn-hor)/.10+.5,0,1); ao=np.zeros_like(zs)                       # sky seen from each point, over sixteen directions
    for i in range(16):
        t=i/16*2*math.pi; m=np.zeros_like(zs); st=1.5
        while st<90: M=np.float32([[1,0,-math.cos(t)*st],[0,1,-math.sin(t)*st]]); m=np.maximum(m,(cv2.warpAffine(zs,M,(sw,shh),borderMode=cv2.BORDER_REPLICATE)-zs)/(st*P)); st*=1.22; st+=.5
        ao+=1-np.sin(np.arctan(m))
    ao/=16; print('  sun seen',vis.mean().round(2),'sky',ao.min().round(2),ao.mean().round(2),'water',wat.mean().round(3),'trees',tree.mean().round(3))
    big=lambda m:cv2.resize(m.astype(np.float32),(TW,TH),interpolation=cv2.INTER_CUBIC)
    sat=np.clip(lin,0,1)**(1/2.2); Q=[cv2.IMWRITE_WEBP_QUALITY,62]; cv2.imwrite(f'bake/{name}-sat.webp',(sat*255+.5).astype(np.uint8),Q); cv2.imwrite(f'bake/{name}-sat-s.webp',(cv2.resize(sat,(1536,int(1536*TH/TW)),interpolation=cv2.INTER_AREA)*255+.5).astype(np.uint8),Q)
    mw=min(TW,2048); mh=int(round(mw*TH/TW)); red=lambda m:cv2.resize(m.astype(np.float32),(mw,mh),interpolation=cv2.INTER_AREA)
    shp=np.dstack([red(big(ao)),red(nr[...,2])*.5+.5,red(nr[...,0])*.5+.5]); cv2.imwrite(f'bake/{name}-shape.webp',(np.clip(shp,0,1)*255+.5).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,86])
    msk=np.dstack([red(tree),red(wat),red(big(vis))]); cv2.imwrite(f'bake/{name}-mask.webp',(np.clip(msk,0,1)*255+.5).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,50])
    pg=tx*hv+paper*(1-hv); cv2.imwrite(f'bake/{name}.webp',(np.clip(cv2.resize(pg,(1792,int(1792*TH/TW)),interpolation=cv2.INTER_AREA),0,1)*255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,58])
    zg=cv2.resize(cv2.GaussianBlur(np.where(cv2.resize(wat,(W2,H2))>.5,np.minimum(sm,0),np.maximum(sm,.6)).astype(np.float32),(0,0),max(.6,W2/GW*.45)),(GW,GH),interpolation=cv2.INTER_AREA if GW<W2 else cv2.INTER_CUBIC); q=np.clip(zg*20+4000,0,65535).astype(np.uint16); cv2.imwrite(f'bake/{name}-h.png',np.dstack([np.zeros_like(q,np.uint8),(q&255).astype(np.uint8),(q>>8).astype(np.uint8)]),[cv2.IMWRITE_PNG_COMPRESSION,9])
    return dict(w=units,d=round(units*h/w,3),gw=GW,gh=GH,relief=relief,lon=[lo0,lo1],lat=[la0,la1])
R={}
K=['kimg%d%d'%(r,c) for r in range(4) for c in range(2)]; WI=['wimg%d%d'%(r,c) for r in range(3) for c in range(3)]
R['kennington']=region('kennington',-7.735,-6.925,52.165,52.64,3072,560,66,3.0,K+['p_cul','p_sli','p_dow','p_bla'],12,['kdem00','kdem10'],11)
R['mccarthy']=region('mccarthy',-9.02,-7.27,51.875,52.78,3072,640,92,2.8,WI+['p_you','p_gla','p_kil','p_mul'],11,['wdem00','wdem01','wdem10','wdem11'],10)
R['both']=region('both',-8.90,-6.90,51.875,52.74,3072,680,104,2.9,WI+['p_you','p_gla','p_kil','p_mul','p_cul','p_dow','p_bla','p_sli'],11,['wdem00','wdem01','wdem10','wdem11'],10)
json.dump(R,open('bake/regions.json','w'),indent=1); print(R)

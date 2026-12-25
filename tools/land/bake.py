"""First step for oak/land/ (25 Dec 2026): stitches the printed map and a first elevation grid. land.py makes the final
pictures from them. The relief pictures this script itself drew are no longer used. Kept as a record; it needs its captures to run again.

Print:  John Bartholomew's quarter-inch map of Ireland, 1940, from the National Library of Scotland
        (https://mapseries-tilesets.s3.amazonaws.com/ireland/bartholomew/{z}/{x}/{-y}.png, zoom 12).
Shape:  Terrain Tiles on AWS (https://elevation-tiles-prod.s3.amazonaws.com/terrarium/{z}/{x}/{y}.png, zoom 9).
The workspace cannot reach either address, so both were captured with the cloud browser.
If the edges in region() change, change oak/lands.js to match.
"""

import glob, math, json, sys
import numpy as np, cv2
D='/tmp/claude-tool-results/1548b416-d054-5fbd-b468-2a3bcab80584/mcp-remote-browser-blob-'
S={'m00':'1798184808244-ih516d','m01':'1798184808262-mucirk','m02':'1798184808263-9aoozh','m10':'1798184808263-jumhlr','m11':'1798184831222-zuaicv','m12':'1798184831241-gavyh3','m20':'1798184831242-zapu5q','m21':'1798184831243-i0c27y','m22':'1798184854288-18o372','m30':'1798184854289-zaoy8g','m31':'1798184854291-fhvbhl','m32':'1798184854291-cbgxkb','m40':'1798184873738-r211mg','m41':'1798184873739-ggm67c','m42':'1798184873739-h77t5d'}
E=['184ae486','c24ed23a','e2371114','aa4f3ceb','83503f82','3cf2a4d4','1f31148d','ebea3dc7','1d37f6b4','45465cad','91cd4255','8d87fbf8']
N=256*4096; X=lambda lo:(lo+180)/360*N; Y=lambda la:(1-math.asinh(math.tan(math.radians(la)))/math.pi)/2*N
pos={k:(la,lo) for k,la,lo in json.load(open('shots.json'))['m']}
s=.8005   # screenshot scale: 1521/1900
x0,y0=X(-8.4111)-935,Y(52.6065)-325; x1,y1=X(-7.1889)+905,Y(51.9511)+460
W,H=int((x1-x0)*s),int((y1-y0)*s); M=np.zeros((H,W,3),np.uint8)
for k in sorted(S,reverse=True):                       # upper rows last, so they cover the button on the row below
    im=cv2.imread(glob.glob(D+S[k]+'*')[0]); la,lo=pos[k]; cx,cy=im.shape[1]/2,im.shape[0]/2
    a,b,c,d=12,(141 if k[1]=='0' else 58),1486,766      # clear of the editor's own buttons
    ox=int(round((X(lo)-x0)*s-cx)); oy=int(round((Y(la)-y0)*s-cy))
    xa,ya=max(0,ox+a),max(0,oy+b); xb,yb=min(W,ox+c),min(H,oy+d)
    M[ya:yb,xa:xb]=im[ya-oy:yb-oy,xa-ox:xb-ox]
cv2.imwrite('bake/sheet.png',M); print('sheet',M.shape,(M.sum(2)==0).mean())
el=np.zeros((768,1024),np.float32)
for i,t in enumerate(E):
    im=cv2.imread(glob.glob(D+'*'+t+'.png')[0]).astype(np.float32); q=im[172:428,122:378]
    el[(i//4)*256:(i//4)*256+256,(i%4)*256:(i%4)*256+256]=q[...,2]*256+q[...,1]+q[...,0]/256-32768
print('height',el.min(),el.max())
EX,EY=243*256*8,167*256*8                                 # z9 pixels are 8 z12 pixels
np.save('bake/el.npy',el)
def region(name,lo0,lo1,la0,la1,tw,gw,units,relief):
    a,b,c,d=X(lo0),Y(la1),X(lo1),Y(la0); w,h=c-a,d-b; th=int(round(tw*h/w)); gh=int(round(gw*h/w))
    MM=cv2.copyMakeBorder(M,900,300,1500,300,cv2.BORDER_CONSTANT); src=MM[int((b-y0)*s)+900:int((d-y0)*s)+900,int((a-x0)*s)+1500:int((c-x0)*s)+1500]; tex=cv2.resize(src,(tw,th),interpolation=cv2.INTER_AREA).astype(np.float32)/255
    def hs(nw,nh,smooth=0):
        u,v=np.meshgrid((a+(np.arange(nw)+.5)*w/nw-EX)/8-.5,(b+(np.arange(nh)+.5)*h/nh-EY)/8-.5); z=cv2.remap(el,u.astype(np.float32),v.astype(np.float32),cv2.INTER_CUBIC)
        return cv2.GaussianBlur(z,(0,0),smooth) if smooth else z
    z=hs(tw,th,tw/gw*.45); land=np.clip(z/3+.2,0,1); zz=np.maximum(z,0)
    mpp=23.5/ (tw/w) ; ex=relief/1000*(units/w*1)/(units/w)  # metres per texel
    k=relief/1000/(units/tw)                               # vertical units per texel per metre
    gx=cv2.Sobel(zz,cv2.CV_32F,1,0,ksize=3)/8*k; gy=cv2.Sobel(zz,cv2.CV_32F,0,1,ksize=3)/8*k
    n=np.dstack([-gx,-gy,np.ones_like(gx)]); n/=np.linalg.norm(n,axis=2,keepdims=True)
    az,alt=math.radians(-48),math.radians(17); L=np.array([math.sin(az)*math.cos(alt),-math.cos(az)*math.cos(alt),math.sin(alt)])
    lam=np.clip((n*L).sum(2),0,1)
    # cast shadows: walk towards the sun on a smaller grid
    sw=tw//3; sh=th//3; zs=cv2.resize(zz,(sw,sh),interpolation=cv2.INTER_AREA)*k/3; hor=np.full_like(zs,-9.); dx,dy=L[0]/math.cos(alt),L[1]/math.cos(alt)
    for r in range(2,130,2):
        m=np.float32([[1,0,-dx*r],[0,1,-dy*r]]); hor=np.maximum(hor,(cv2.warpAffine(zs,m,(sw,sh),borderMode=cv2.BORDER_REPLICATE)-zs)/r)
    sha=1-np.clip((hor-math.tan(alt)*.82)/.09,0,1); sha=cv2.GaussianBlur(cv2.resize(sha.astype(np.float32),(tw,th),interpolation=cv2.INTER_CUBIC),(0,0),2.2)
    ao=np.clip(1-(cv2.GaussianBlur(zz,(0,0),14*tw/2048*2)-zz)*k*.5,.55,1.12)
    lit=np.clip(lam/L[2],0,2.1)*sha
    # the printed sheet, graded for dusk: ink kept, paper darkened to moss and umber
    # print and light are kept apart: the page lights the sheet itself, so it can start as plain vellum
    have=(tex.sum(2)>.02).astype(np.float32); hv=cv2.GaussianBlur(cv2.erode(have,np.ones((25,25))),(0,0),14)
    paper=np.array([.60,.74,.76],np.float32); warm=np.where(zz[...,None]>200,np.array([.55,.70,.86],np.float32),paper)
    warm=cv2.GaussianBlur(warm.astype(np.float32),(0,0),6); tex=tex*hv[...,None]+warm*(1-hv[...,None])
    cv2.imwrite(f'bake/{name}.webp',(np.clip(tex,0,1)*255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,62])
    lm=np.dstack([land,np.clip(ao/1.2,0,1),np.clip(lit/2.1,0,1)]); lm=cv2.resize(lm.astype(np.float32),(1024,int(1024*th/tw)),interpolation=cv2.INTER_AREA)
    cv2.imwrite(f'bake/{name}-light.webp',(lm*255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,84])
    zg=hs(gw,gh,.55); q=np.clip(zg*20+4000,0,65535).astype(np.uint16)          # metres*20 + 4000, in two channels
    cv2.imwrite(f'bake/{name}-h.png',np.dstack([np.zeros_like(q,np.uint8),(q&255).astype(np.uint8),(q>>8).astype(np.uint8)]))
    P=lambda la,lo:[round(((X(lo)-a)/w-.5)*units,3),round(((Y(la)-b)/h-.5)*units*h/w,3)]
    info=dict(w=units,d=round(units*h/w,3),gw=gw,gh=gh,relief=relief,lon=[lo0,lo1],lat=[la0,la1]); print(name,tw,th,gw,gh,info); return info,P
R={}
R['kennington'],P1=region('kennington',-7.735,-6.925,52.165,52.64,2048,330,66,3.6)
R['mccarthy'],P2=region('mccarthy',-9.02,-7.27,51.875,52.78,2048,440,92,3.9)
R['both'],P3=region('both',-8.90,-6.90,51.875,52.74,2048,460,104,4.2)
json.dump(R,open('bake/regions.json','w'),indent=1)

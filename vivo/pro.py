"""pro.py — recursos de pantalla y acabado para cualquier video (31-dic-2026). Todo recibe un cuadro BGR uint8 y devuelve otro.
Funciona encima de vivo/ (2.5D), de mundo3d/ (3D) o de cualquier clip. Ver COMANDOS_PRO.md para saber cuándo usar cada uno."""
import cv2,numpy as np,math
from functools import lru_cache
from PIL import Image,ImageDraw,ImageFont
INTER='/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf'
cl=lambda k,a=0.,b=1.:max(a,min(b,k))
eo=lambda k:1-(1-cl(k))**3
def eio(k): k=cl(k); return k*k*(3-2*k)
def back(k,s=1.9): k=cl(k); return 1+(s+1)*(k-1)**3+s*(k-1)**2
@lru_cache(64)
def _F(s,f=INTER): return ImageFont.truetype(f,s)
def _capa(f): return Image.new('RGBA',(f.shape[1],f.shape[0]),(0,0,0,0))
def _une(f,im,al=1.,dx=0,dy=0,esc=1.,c=None):
    a=np.asarray(im).astype(np.float32); bb=im.getbbox()
    if not bb or al<=0: return f
    if esc!=1 or dx or dy:
        cx,cy=c or ((bb[0]+bb[2])/2,(bb[1]+bb[3])/2); M=np.float32([[esc,0,cx-cx*esc+dx],[0,esc,cy-cy*esc+dy]]); a[...,:3]*=a[...,3:]/255; a=cv2.warpAffine(a,M,(a.shape[1],a.shape[0])); pm=a[...,:3]
    else: pm=a[...,:3]*(a[...,3:]/255)
    k=a[...,3:]/255*al; return np.clip(f*(1-k)+pm[...,::-1]*al,0,255).astype(np.uint8)
def sombra_txt(f,x0,y0,x1,y1,k=.45):
    """oscurece suave detrás de un texto para que siempre se lea"""
    H,W=f.shape[:2]; m=np.zeros((H//8,W//8),np.float32); m[max(0,int(y0/8)):int(y1/8),max(0,int(x0/8)):int(x1/8)]=1; m=cv2.resize(cv2.GaussianBlur(m,(0,0),9),(W,H))[...,None]; return (f*(1-m*k)).astype(np.uint8)
# 1. CONTADOR VIVO: cifra que cuenta la historia (metros, años, millones), se pone roja en peligro
def contador(f,valor,unidad='m',x=70,y=1330,frac=None,partes=12,alerta=False,t=0.,etiqueta=None,col=(255,255,255),acento=(255,196,60)):
    im=_capa(f); d=ImageDraw.Draw(im); c=(255,76,60) if alerta else col; s=str(valor); pu=1+(.05*max(0,math.sin(t*9)) if alerta else 0); F=_F(int(128*pu))
    w=d.textlength(s,font=F); f=sombra_txt(f,x-20,y-60,x+w+130,y+150)
    if etiqueta: d.text((x+4,y-44),etiqueta.upper(),font=_F(32),fill=(*acento,255))
    d.text((x,y),s,font=F,fill=(*c,255)); d.text((x+w+12,y+66),unidad,font=_F(52),fill=(*c,235))
    if frac is not None:
        a=20; n=int(round(cl(frac)*partes))
        for i in range(partes): d.rounded_rectangle([x+i*(a+6),y+162,x+i*(a+6)+a,y+170],4,fill=(*(acento if i<n else (255,255,255)),255 if i<n else 90))
    return _une(f,im)
# 2. TARJETA DE COMENTARIO: abrir respondiendo a un seguidor (usar SOLO comentarios reales; borrar nombre y foto si no hay permiso)
def comentario(f,texto,t,x=None,y=300,ancho=720,pie='Respondiendo a un comentario'):
    W=f.shape[1]; x=(W-ancho)//2 if x is None else x; im=_capa(f); d=ImageDraw.Draw(im); F=_F(44); L=[];l=''
    for w in texto.split():
        if d.textlength((l+' '+w).strip(),font=F)>ancho-190: L.append(l.strip()); l=w
        else: l+=' '+w
    L.append(l.strip()); h=60+54*len(L)+52; d.rounded_rectangle([x,y,x+ancho,y+h],34,fill=(255,255,255,250)); d.ellipse([x+34,y+36,x+110,y+112],fill=(120,60,220,255)); d.text((x+72,y+72),'?',font=_F(50),fill=(255,255,255,255),anchor='mm')
    for i,q in enumerate(L): d.text((x+140,y+32+54*i),q,font=F,fill=(20,20,24,255))
    d.text((x+140,y+h-56),pie,font=_F(28),fill=(130,130,138,255)); k=back(t/.35); return _une(f,im,cl(t/.15),esc=.7+.3*k)
# 3. FRASE QUE SE ESCRIBE Y SE TACHA: mito, error común, "lo que todos creen"
def tachado(f,texto,t,y=330,t_tacha=1.1,cps=22,x=70,tam=56):
    im=_capa(f); d=ImageDraw.Draw(im); F=_F(tam); w=d.textlength(texto,font=F); n=int(t*cps); d.rounded_rectangle([x,y,x+w+72,y+tam*1.95],18,fill=(16,18,28,238)); s=texto[:n]; d.text((x+36,y+tam*.40),s,font=F,fill=(255,255,255,255))
    if t<t_tacha and int(t*5)%2==0: q=x+38+d.textlength(s,font=F); d.rectangle([q,y+tam*.45,q+4,y+tam*1.45],fill=(255,255,255,255))
    r=np.random.default_rng(3)
    for i in range(3):
        k=eo((t-t_tacha-i*.07)/.16)
        if k>0: y0=y+tam*(.62+.36*i)+r.uniform(-6,6); d.line([x+8,y0+8,x+8+(w+56)*k,y0-10*k],fill=(255,58,48,255),width=9)
    return _une(f,im,cl(t/.12))
# 4. PASOS: n/12 + título + cápsula con la orden (tops, listas, tutoriales)
def paso(f,i,n,titulo,capsula,t,y=250,acento=(235,52,44),rot='DATO'):
    W=f.shape[1]; im=_capa(f); d=ImageDraw.Draw(im); a=(W-420)/n
    d.text((190,y),f'{i}/{n}',font=_F(34),fill=(255,255,255,255),anchor='rm')
    for j in range(n):
        x=215+j*a; k=1 if j<i-1 else eio(t/.4) if j==i-1 else 0; d.rounded_rectangle([x,y-4,x+a-8,y+4],4,fill=(255,255,255,80))
        if k>0: d.rounded_rectangle([x,y-4,x+max(9,(a-8)*k),y+4],4,fill=(*(acento if j==i-1 else (255,255,255)),255))
    d.text((W/2,y+80),titulo,font=_F(84),fill=(255,255,255,255),anchor='mm'); F=_F(36); g=_F(28); s=f'{rot} {i}'; w1=d.textlength(s,font=g)+36; w=w1+d.textlength(capsula,font=F)+60; x=(W-w)/2
    d.rounded_rectangle([x,y+146,x+w,y+210],32,fill=(14,14,18,225)); d.rounded_rectangle([x+9,y+155,x+9+w1,y+201],23,fill=(*acento,255)); d.text((x+9+w1/2,y+178),s,font=g,fill=(255,255,255,255),anchor='mm'); d.text((x+w1+28,y+178),capsula,font=F,fill=(255,255,255,255),anchor='lm')
    return _une(sombra_txt(f,140,y-10,W-140,y+190,.4),im,cl(t/.18),dy=26*(1-eo(t/.3)))
# 5. LLAMADO A COMENTAR UNA PALABRA
def llamado(f,arriba,palabra,t,y=360,acento=(235,52,44)):
    W=f.shape[1]; im=_capa(f); d=ImageDraw.Draw(im); d.text((W/2,y),arriba,font=_F(84),fill=(255,255,255,255),anchor='mm'); F=_F(100); w=d.textlength(palabra,font=F); d.rounded_rectangle([W/2-w/2-36,y+60,W/2+w/2+36,y+196],22,fill=(*acento,255)); d.text((W/2,y+128),palabra,font=F,fill=(255,255,255,255),anchor='mm')
    return _une(sombra_txt(f,W/2-w/2-60,y-50,W/2+w/2+60,y+210,.35),im,cl(t/.12),esc=.75+.25*back(t/.35)*(1+.02*math.sin(t*6)))
# 6. VAHO EN LA CÁMARA + PALABRA ESCRITA CON EL DEDO (cierre de terror o misterio). escribe 0..1
_R=np.random.default_rng(4)
@lru_cache(2)
def _nube(W,H):
    s=0
    for e,a in((9,.5),(20,.3),(45,.2)): s=s+a*cv2.resize(_R.random((e*H//W+2,e)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)
    return s
def vaho(f,palabra,escribe,k=1.,cy=.60,fuente=None,tam=250,gota=1.):
    H,W=f.shape[:2]; n=_nube(W,H); yy,xx=np.mgrid[0:H,0:W].astype(np.float32); r=((xx-W/2)/(W*.62))**2+((yy-H*cy)/(H*.20))**2; m=np.clip((1.45-r*.8+(n-.5)*.9)*1.5,0,1)*k
    l=Image.new('L',(W,H),0); F=ImageFont.truetype(fuente or INTER,tam); d=ImageDraw.Draw(l); w=d.textlength(palabra,font=F); s=min(1.,(W-150)/w)
    if s<1: F=ImageFont.truetype(fuente or INTER,int(tam*s)); w=d.textlength(palabra,font=F)
    x=(W-w)/2; d.text((x,H*cy),palabra,font=F,fill=255,anchor='lm'); q=np.random.default_rng(8)
    for i in range(len(palabra)*2):
        xx0=x+w*(i+.3+.4*q.random())/(len(palabra)*2); e=cl((escribe-(xx0-x)/w)*1.6-.15)*gota; L=e*q.uniform(30,190); 
        if L>4: y0=H*cy+F.size*.28; d.line([xx0,y0,xx0,y0+L],fill=235,width=7); d.ellipse([xx0-7,y0+L-7,xx0+7,y0+L+9],fill=255)
    g=np.asarray(l,np.float32)/255; g=g*np.clip((x+w*escribe*1.03-xx)/14,0,1); g=cv2.GaussianBlur(g,(0,0),2.2); g=np.clip(g*1.35,0,1)
    b=cv2.GaussianBlur(cv2.resize(f,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),9); b=cv2.resize(b,(W,H)).astype(np.float32); fog=b*.62+np.array([112,106,100],np.float32)*(.62+.5*n[...,None]); M=(m*(1-g)*.93)[...,None]; o=f*(1-M)+fog*M
    bo=np.clip(g-np.roll(g,(-4,-3),(0,1)),0,1)[...,None]*m[...,None]; o=o*(1-.30*(g*m)[...,None])+bo*120; return np.clip(o,0,255).astype(np.uint8)
# 7. GRADACIÓN DE COLOR por ambiente
LOOKS={'cine':((-6,2,10),(12,4,-10),1.10,1.08),'terror':((-2,4,-4),(-10,6,8),.72,1.22),'noche_neon':((16,-4,8),(8,-8,14),1.28,1.12),'recuerdo':((-8,2,10),(-18,4,16),.55,.95),'heroico':((8,0,-4),(-8,6,16),1.16,1.12),'hielo':((14,4,-8),(12,4,-6),.80,1.08),'veneno':((-6,10,-6),(-10,14,-4),.90,1.15)}
def color(f,look='cine',k=1.):
    so,lu,sat,con=LOOKS[look]; g=f.astype(np.float32); l=(g@np.array([.11,.59,.30],np.float32))[...,None]; q=l/255; o=(l+(g-l)*sat); o=(o-118)*con+118+np.array(so,np.float32)*(1-q)**2+np.array(lu,np.float32)*q**2; return np.clip(g+(o-g)*k,0,255).astype(np.uint8)
# 8. CAMBIO DE FOCO en 2.5D: plano cercano (figura con alfa) contra fondo. foco 0=fondo nítido, 1=figura nítida
def desenfoque(f,r):
    """desenfoque de lente (disco con luces que se vuelven bolas), no gaussiano"""
    r=int(r)
    if r<2: return f
    q=2; s=cv2.resize(f,None,fx=1/q,fy=1/q,interpolation=cv2.INTER_AREA).astype(np.float32); R=max(1,r//q); y,x=np.mgrid[-R:R+1,-R:R+1]; K=(x*x+y*y<=R*R+R*.5).astype(np.float32); K/=K.sum(); w=1+(s.max(-1,keepdims=True)/255)**6*14; o=cv2.filter2D(s*w,-1,K)/np.maximum(cv2.filter2D(np.repeat(w,3,-1),-1,K),1e-3); return np.clip(cv2.resize(o,(f.shape[1],f.shape[0])),0,255).astype(np.uint8)
# 9. PISO MOJADO en 2.5D: refleja lo que hay sobre la línea del piso, con ondas y charcos
def piso_mojado(f,y0,t,k=.55,charcos=True):
    H,W=f.shape[:2]; y0=int(y0); h=H-y0; yy,xx=np.mgrid[0:h,0:W].astype(np.float32); p=1+yy/h*2.2; mx=xx+np.sin(yy*.16/p**.5+t*3.1)*2.2*p+np.sin(xx*.021+yy*.07-t*2.3)*1.6*p; my=y0-yy*1.0+np.sin(xx*.03+t*2.7)*1.6*p
    r=cv2.remap(f,mx,np.clip(my,0,H-1),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT); r=cv2.blur(r,(3,15)); m=np.ones((h,W),np.float32)
    if charcos: n=cv2.resize(_nube(W,H)[:max(60,h//3)],(W,h)); m=.35+.65*np.clip((n-.46)*7,0,1)
    m=(m*k*np.clip(yy/30,0,1)*(1-.45*yy/h))[...,None]; o=f.copy(); o[y0:]=np.clip(f[y0:]*(1-m*.75)+r*m,0,255).astype(np.uint8); return o
# 10. SOMBRA DE CONTACTO + OCLUSIÓN: que la figura "pise" (alfa de la figura ya colocada en pantalla)
def contacto(f,alfa,k=.7):
    H,W=alfa.shape; ys=np.where(alfa.max(1)>.5)[0]
    if not len(ys): return f
    b=ys[-1]; s=np.zeros((H,W),np.float32); fr=alfa[max(0,b-int(.05*H)):b+1].max(0); e=max(6,int(H*.010)); s[max(0,b-e):b+e]=fr; s=cv2.GaussianBlur(s,(0,0),sigmaX=H*.014,sigmaY=H*.006)*1.5+cv2.GaussianBlur(alfa.astype(np.float32),(0,0),H*.012)*.35; return (f*(1-np.clip(s,0,1)*k*(1-alfa))[...,None]).astype(np.uint8)
# 11. CORTINA DE LUZ (antes/después)
def cortina(a,b,k,col=(255,225,150)):
    W=a.shape[1]; x=int((W+80)*eio(k))-40; f=a.copy(); f[:,:max(0,x)]=b[:,:max(0,x)]; q=np.arange(W,dtype=np.float32); g=np.exp(-((q-x)/70)**2)*.38+np.exp(-((q-x)/4)**2)*1.1; return np.clip(f+g[None,:,None]*np.array(col),0,255).astype(np.uint8)
# 12. ETIQUETA CON ESQUINAS: señala algo en pantalla y le pone nombre (caja = x0,y0,x1,y1)
def etiqueta(f,caja,texto,t,col=(255,46,110),tam=44):
    k=back(t/.28); x0,y0,x1,y1=caja; cx,cy=(x0+x1)/2,(y0+y1)/2; w,h=(x1-x0)/2*(1.5-.5*k),(y1-y0)/2*(1.5-.5*k); L=min(w,h)*.32; im=_capa(f); d=ImageDraw.Draw(im)
    for sx in(-1,1):
        for sy in(-1,1): px,py=cx+sx*w,cy+sy*h; d.line([px,py,px-sx*L,py],fill=(*col,255),width=9); d.line([px,py,px,py-sy*L],fill=(*col,255),width=9)
    F=_F(tam); tw=d.textlength(texto,font=F); y=cy+h+18; d.rounded_rectangle([cx-tw/2-24,y,cx+tw/2+24,y+tam*1.6],14,fill=(*col,255)); d.text((cx,y+tam*.8),texto,font=F,fill=(255,255,255,255),anchor='mm'); return _une(f,im,cl(t/.1))
# 13. LISTA QUE SE VERIFICA: filas que entran y se marcan bien o mal (evidencias, mentiras, sospechosos). filas=[(texto,True/False)]
def lista(f,titulo,filas,t,y=1080,paso_=.55,x=70):
    W=f.shape[1]; h=96+84*len(filas); im=_capa(f); d=ImageDraw.Draw(im); d.rounded_rectangle([x,y,W-x,y+h],26,fill=(8,10,20,236),outline=(70,80,110,255),width=3); d.text((x+34,y+46),titulo,font=_F(38),fill=(200,208,228,255),anchor='lm')
    for i,(s,ok) in enumerate(filas):
        u=t-.25-i*paso_; yy=y+118+84*i
        if u<=0: continue
        c=(38,200,110) if ok else (240,54,60); d.text((x+110,yy),s,font=_F(44),fill=(255,255,255,int(255*cl(u/.15))),anchor='lm'); q=eo((u-.22)/.15)
        if q>0:
            r=26*q; d.ellipse([x+60-r,yy-r,x+60+r,yy+r],fill=(*c,255))
            if ok: d.line([x+48,yy,x+57,yy+10,x+73,yy-11],fill=(255,255,255,255),width=6)
            else: d.line([x+50,yy-10,x+70,yy+10],fill=(255,255,255,255),width=6); d.line([x+70,yy-10,x+50,yy+10],fill=(255,255,255,255),width=6); d.line([x+106,yy,x+106+d.textlength(s,font=_F(44))*eo((u-.3)/.2),yy],fill=(*c,255),width=6)
    return _une(f,im,cl(t/.12),dy=40*(1-eo(t/.3)))
# 14. ESTADO DEL TIEMPO: rótulo corto con ícono. tipo: rec | pausa | atras | texto
def estado(f,texto,tipo='texto',t=1.,y=300,col=None):
    W=f.shape[1]; c=col or {'rec':(255,255,255),'pausa':(255,196,60),'atras':(255,196,60)}.get(tipo,(255,255,255)); im=_capa(f); d=ImageDraw.Draw(im); F=_F(56); tw=d.textlength(texto,font=F); ic=54 if tipo!='texto' else 0; x=(W-tw-ic)/2
    if tipo=='rec' and int(t*3)%2==0 or tipo=='rec' and t<.3: d.ellipse([x,y-16,x+32,y+16],fill=(240,50,50,255))
    if tipo=='pausa': d.rectangle([x,y-20,x+11,y+20],fill=(*c,255)); d.rectangle([x+20,y-20,x+31,y+20],fill=(*c,255))
    if tipo=='atras':
        for k in(0,22): d.polygon([(x+k+20,y-19),(x+k+20,y+19),(x+k,y)],fill=(*c,255))
    d.text((x+ic,y),texto,font=F,fill=(*c,255),anchor='lm',stroke_width=5,stroke_fill=(20,14,12,255)); return _une(f,im,cl(t/.08),esc=1.18-.18*eo(t/.18))
# 15. BARRA DE COMENTARIO que se escribe sola (cierre: comenta X)
def barra_comentario(f,palabra,t,y=470,cps=7,acento=(235,52,44)):
    W=f.shape[1]; im=_capa(f); d=ImageDraw.Draw(im); d.rounded_rectangle([80,y-66,W-80,y+66],66,fill=(250,248,244,255),outline=(26,20,18,255),width=6); d.ellipse([98,y-46,190,y+46],fill=(224,222,218,255),outline=(26,20,18,255),width=5); d.ellipse([128,y-28,160,y+4],fill=(150,146,142,255)); d.pieslice([114,y+4,174,y+62],180,360,fill=(150,146,142,255))
    n=int(max(0,t-.45)*cps); s=palabra[:n]
    if n<=0: d.text((214,y),'Añade un comentario…',font=_F(44),fill=(150,144,140,255),anchor='lm')
    else: d.text((214,y),s,font=_F(66),fill=(22,18,18,255),anchor='lm')
    if n>0 and int(t*4)%2==0: q=218+d.textlength(s,font=_F(66)); d.rectangle([q,y-34,q+5,y+34],fill=(22,18,18,255))
    li=n>len(palabra); p=1+.08*math.sin(t*12) if li else 1; r=44*p; d.rounded_rectangle([W-226-10*(p-1),y-r,W-98,y+r],44,fill=(*acento,255) if n else (190,186,182,255)); d.polygon([(W-178,y-19),(W-178,y+19),(W-142,y)],fill=(255,255,255,255)); return _une(f,im,cl(t/.1),dy=-60*(1-back(t/.35)))
# 16. ONDA: transición circular que nace de un punto (contacto, golpe, clic) y transforma a en b
def onda(a,b,k,cx,cy,col=(255,235,205)):
    H,W=a.shape[:2]; yy,xx=np.mgrid[0:H,0:W].astype(np.float32); r=np.hypot(xx-cx,yy-cy)+14*np.sin(np.arctan2(yy-cy,xx-cx)*9+k*7); R=eio(k)*np.hypot(max(cx,W-cx),max(cy,H-cy))*1.08; m=np.clip((R-r)/6,0,1)[...,None]; g=np.exp(-((r-R)/34)**2)*.75+np.exp(-((r-R)/5)**2); d=np.exp(-((r-R)/60)**2)*16*(1-k); q=cv2.remap(b,(xx+d).astype(np.float32),yy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT); return np.clip(a*(1-m)+q*m+g[...,None]*np.array(col)*(1-k*.6),0,255).astype(np.uint8)
# ---------------- RECURSOS DE RETENCIÓN (video "ganchos", 31-dic-2026)
_SER='/home/claude/kit-fabrica/fuentes/PlayfairItalic.ttf'
# 17. RANURAS: casillas numeradas VACÍAS que se llenan (el cerebro quiere verlas completas). textos=[str|None], llena=(índice,0..1)
def ranuras(f,textos,t,llena=None,y=1180,alto=112,solo=None,x=150):
    W=f.shape[1]; im=_capa(f); d=ImageDraw.Draw(im); g=alto+26
    for i,s in enumerate(textos):
        if solo is not None and i!=solo: continue
        yy=y+(0 if solo is not None else i*g)-40*(1-back((t-.07*i)/.3)); 
        if t<.07*i: continue
        d.rounded_rectangle([x,yy,W-x,yy+alto],22,fill=(34,38,46,245),outline=(112,120,134,255),width=3); d.rounded_rectangle([x+112,yy+15,W-x-16,yy+alto-15],12,fill=(6,8,13,255),outline=(66,72,84,255),width=2)
        k=1. if s and (llena is None or llena[0]!=i) else (cl(llena[1]) if s and llena else 0.); d.text((x+56,yy+alto/2),str(i+1),font=_F(60),fill=(255,190,84,255) if k>0 else (222,226,234,255),anchor='mm')
        if k>0:
            x1=x+118+(W-2*x-140)*eio(k); d.rounded_rectangle([x+118,yy+21,max(x+134,x1),yy+alto-21],9,fill=(246,160,52,255)); F=_F(50,_SER); z=50
            while d.textlength(s,font=F)>W-2*x-170: z-=2; F=_F(z,_SER)
            if k>.8: d.text(((x+112+W-x-16)/2,yy+alto/2-3),s,font=F,fill=(30,16,4,int(255*cl((k-.8)/.18))),anchor='mm')
            if k<1: d.rounded_rectangle([x1-10,yy+16,x1+6,yy+alto-16],8,fill=(255,246,214,255))
    return _une(f,im)
# 18. SUBTÍTULO MIXTO: palabra actual blanca y gruesa, las dichas en gris fino, la clave en cursiva con serifa. pal=[(t0,t1,palabra)]
def subtitulo(f,t,pal,clave=(),y=360,tam=66,ancho=860,oscuro=False):
    P=[p for p in pal if p[0]-.05<=t]
    if not P or t>pal[-1][1]+.5: return f
    W=f.shape[1]; im=_capa(f); d=ImageDraw.Draw(im); L=[[]]; an=0; it=[]
    for a,b,w in pal: k=w.strip('.,;:¿?¡!…«»"').lower() in clave; F=_F(int(tam*1.12),_SER) if k else _F(tam); it.append((a,b,w,k,F,d.textlength(w,font=F)))
    for q in it:
        if an+q[5]>ancho and L[-1]: L.append([]); an=0
        L[-1].append(q); an+=q[5]+tam*.28
    act=max(i for i,q in enumerate(it) if q[0]-.05<=t); n=0; li=0
    for j,l in enumerate(L):
        if act>=sum(len(m) for m in L[:j]): li=j
    ini=max(0,li-1); f=sombra_txt(f,120,y-60,W-120,y+tam*1.3*(li-ini)+60,.58)
    for j,l in enumerate(L):
        x=(W-(sum(q[5] for q in l)+tam*.28*(len(l)-1)))/2
        for a,b,w,k,F,wd in l:
            e=eo((t-a+.05)/.16)
            if t>=a-.05 and ini<=j<=li:
                now=n==act; c=((20,18,16) if oscuro else (255,255,255)) if now else ((110,106,100) if oscuro else (214,217,224)); d.text((x,y+(j-ini)*tam*1.3+18*(1-e)),w,font=F,fill=((255,196,92) if k and not oscuro else c)+(int(255*e*(1 if now or k else .85)),),anchor='lm',stroke_width=0 if k else (1 if now else 0),stroke_fill=c+(255,))
            x+=wd+tam*.28; n+=1
    return _une(f,im)
# 19. BARRA DE TIEMPO/RETENCIÓN con brasa que avanza (cuánto falta, cuánto duró, progreso de una historia)
def brasa(f,k,izq='',der='',y=1500,x=110):
    H,W=f.shape[:2]; im=_capa(f); d=ImageDraw.Draw(im); d.rounded_rectangle([x,y,W-x,y+84],18,fill=(16,17,22,240),outline=(96,100,112,255),width=3)
    for i in range(1,12): q=x+(W-2*x)*i/12; d.line([q,y+54,q,y+78],fill=(80,84,94,255),width=2)
    f=_une(f,im); w=int((W-2*x-12)*cl(k)); 
    if w>4:
        g=np.linspace(0,1,w,dtype=np.float32)[None,:,None]; c=(1-g)*np.array([20,60,205])+g*np.array([70,190,255]); n=cv2.resize(_nube(W,H)[int(y)%200:int(y)%200+72,:w],(w,72))[...,None]; f[y+6:y+78,x+6:x+6+w]=np.clip(c*(.65+.7*n),0,255).astype(np.uint8); h=np.zeros((H//4,W//4,3),np.float32); cv2.circle(h,((x+6+w)//4,(y+42)//4),16,(60,150,255),-1); f=np.clip(f+cv2.resize(cv2.GaussianBlur(h,(0,0),13),(W,H))*.95,0,255).astype(np.uint8); cv2.line(f,(x+6+w,y-14),(x+6+w,y+98),(235,250,255),7,cv2.LINE_AA)
    im=_capa(f); d=ImageDraw.Draw(im); d.text((x+6+max(w,60),y-70),izq,font=_F(92),fill=(255,216,130,255),anchor='mm'); d.text((W-x,y+130),der,font=_F(56),fill=(200,204,212,255),anchor='rm'); return _une(f,im)
# 20. NOTA DE PAPEL que se escribe (idea, pista, confesión, prueba). titulo en cursiva roja
def nota(f,titulo,texto,t,cps=24,giro=-2.5,ancho=760,y=430,clave=()):
    W=f.shape[1]; F=_F(64); S=_F(76,_SER); tmp=ImageDraw.Draw(Image.new('L',(4,4))); L=[[]]; an=0
    for w in texto.split(): k=w.strip('.,«»¿?¡!').lower() in clave; q=tmp.textlength(w+' ',font=S if k else F); (L.append([]),) if an+q>ancho-130 and L[-1] else 0; an=an+q if len(L[-1]) else q; L[-1].append((w,k,q))
    h=230+92*len(L)+60; pa=Image.new('RGBA',(ancho,h),(236,229,212,255)); a=np.asarray(pa).copy(); n=cv2.resize(_nube(W,f.shape[0])[:400,:400],(ancho,h)); a[...,:3]=np.clip(a[...,:3]*(.86+.26*n[...,None]),0,255); pa=Image.fromarray(a); d=ImageDraw.Draw(pa); d.text((60,86),titulo,font=_F(78,_SER),fill=(196,66,40,255),anchor='lm'); d.line([62,138,62+240*eo(t/.4),138],fill=(196,66,40,255),width=5); c=int(max(0,t-.3)*cps); yy=212
    for l in L:
        x=60
        for w,k,q in l:
            if c<=0: break
            d.text((x,yy),w[:c],font=S if k else F,fill=(38,34,30,255),anchor='lm'); c-=len(w)+1; x+=q
        yy+=92
    im=_capa(f); r=pa.rotate(giro,expand=True,resample=Image.BICUBIC); x0=(W-r.width)//2; so=Image.new('RGBA',r.size,(0,0,0,150)); so.putalpha(r.split()[3].point(lambda v:v*.55)); from PIL import ImageFilter as IF; im.paste(so,(x0+16,y+26),so); im=im.filter(IF.GaussianBlur(12)); f=_une(f,im,cl(t/.15)); im=_capa(f); im.paste(r,(x0,y),r); return _une(f,im,cl(t/.12),dy=90*(1-back(t/.4)))
# 21. HUECO: entre varias cosas falta una (silueta vacía punteada); luego cae la pieza. pieza = RGBA de PIL; t_cae = cuándo aparece
def hueco(f,pieza,t,t_cae,cx,cy,esc=1.):
    p=pieza.resize((int(pieza.width*esc),int(pieza.height*esc)),Image.LANCZOS); x,y=int(cx-p.width/2),int(cy-p.height/2); a=np.asarray(p.split()[3]); m=np.zeros(f.shape[:2],np.uint8); X0,Y0,X1,Y1=max(0,x),max(0,y),min(f.shape[1],x+p.width),min(f.shape[0],y+p.height); m[Y0:Y1,X0:X1]=a[Y0-y:Y1-y,X0-x:X1-x]
    k=(t-t_cae)/.28
    if k<1:
        s=cv2.GaussianBlur(m,(0,0),3).astype(np.float32)/255; f=(f*(1-.80*s[...,None])).astype(np.uint8); co,_=cv2.findContours((m>127).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
        for c in co:
            for i in range(0,len(c)-10,26): cv2.polylines(f,[c[i:i+14]],False,(150,215,255),4,cv2.LINE_AA)
    if k>0: im=_capa(f); im.paste(p,(x,y),p); f=_une(f,im,cl(k*2),esc=1+.9*(1-eo(k)))
    return f
# 22. DOS CELULARES que se pasan el video + cadena (llamado a compartir con ALGUIEN concreto)
def celulares(f,pantalla,t,t_pasa=.7,y=560,alto=760):
    W=f.shape[1]; w=int(alto*.485); pa=Image.fromarray(cv2.resize(pantalla,(w-22,alto-22),interpolation=cv2.INTER_AREA)[...,::-1]).convert('RGBA'); ma=Image.new('L',pa.size,0); ImageDraw.Draw(ma).rounded_rectangle([0,0,pa.width-1,pa.height-1],46,fill=255)
    for i,(cx,g) in enumerate(((W*.29,5),(W*.71,-5))):
        c=Image.new('RGBA',(w,alto),(0,0,0,0)); d=ImageDraw.Draw(c); d.rounded_rectangle([0,0,w-1,alto-1],56,fill=(30,33,42,255),outline=(150,156,170,255),width=5); on=i==0 or t>t_pasa+.35
        if on: c.paste(pa,(11,11),ma)
        else: d.rounded_rectangle([11,11,w-12,alto-12],46,fill=(14,18,30,255))
        d.rounded_rectangle([w/2-48,26,w/2+48,52],13,fill=(6,6,8,255)); r=c.rotate(g,expand=True,resample=Image.BICUBIC); im=_capa(f); im.paste(r,(int(cx-r.width/2),y),r); f=_une(f,im,cl((t-.08*i)/.12),dy=140*(1-back((t-.08*i)/.4)),esc=1+(.05*math.exp(-8*(t-t_pasa-.35)) if i and on else 0))
    k=(t-t_pasa)/.42
    if 0<k<1.6:
        P=[(W*.34+(W*.32)*u,y+alto*.32-260*math.sin(math.pi*u)) for u in np.linspace(max(0,k-.35),min(1,k),14)]; h=np.zeros_like(f,np.float32)
        if k-.35<1: cv2.polylines(h,[np.array(P,np.int32)],False,(150,225,255),9,cv2.LINE_AA)
        if k<1: cv2.circle(h,tuple(int(v) for v in P[-1]),20,(235,250,255),-1,cv2.LINE_AA)
        f=np.clip(f+h+cv2.GaussianBlur(h,(0,0),18)*1.6,0,255).astype(np.uint8)
    return f

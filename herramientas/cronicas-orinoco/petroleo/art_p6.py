# -*- coding: utf-8 -*-
# Ilustraciones propias de V-04, hechas con código (no son fotos). Motivos que no aparecen en otras crónicas:
# cabezal de pozo, tanques al amanecer y corte del subsuelo. 1536x864.
import math, random, numpy as np
from PIL import Image, ImageDraw, ImageFilter
OUT='/home/claude/work/motor-aa/imagenes/petroleo/'
W,H=1536,864; S=2
def lerp(a,b,t): return tuple(int(a[i]+(b[i]-a[i])*t) for i in range(3))
def vgrad(w,h,stops):
    im=Image.new('RGB',(w,h)); d=ImageDraw.Draw(im)
    for y in range(h):
        t=y/(h-1)
        for (t0,c0),(t1,c1) in zip(stops,stops[1:]):
            if t0<=t<=t1: d.line([(0,y),(w,y)],fill=lerp(c0,c1,(t-t0)/(t1-t0))); break
    return im
def finish(im,name,grain=9,vig=0.45,blur=0.6):
    im=im.resize((W,H),Image.LANCZOS)
    if blur: im=im.filter(ImageFilter.GaussianBlur(blur))
    a=np.asarray(im).astype(np.float32)
    rng=np.random.default_rng(76)
    a+=rng.normal(0,grain,(H,W,1))
    yy,xx=np.mgrid[0:H,0:W]; r=np.sqrt(((xx-W/2)/(W/2))**2+((yy-H/2)/(H/2))**2)
    a*=(1-vig*np.clip(r-0.4,0,1)**1.6)[...,None]
    Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(OUT+name,quality=90,method=6)
def cyl(d,x0,y0,x1,y1,base,vertical=True,hi=0.55,lo=0.45):
    """cilindro con sombreado: luz cálida desde la derecha."""
    if vertical:
        n=max(1,int(x1-x0))
        for i in range(n):
            t=i/max(1,n-1); k=(0.55+hi*t**1.4) if t>0.5 else (lo+ (0.55-lo)*(t/0.5))
            d.line([(x0+i,y0),(x0+i,y1)],fill=tuple(min(255,int(c*k*1.15)) for c in base))
    else:
        n=max(1,int(y1-y0))
        for i in range(n):
            t=i/max(1,n-1); k=(0.5+0.55*(1-abs(t-0.35)*1.7)); k=max(0.28,k)
            d.line([(x0,y0+i),(x1,y0+i)],fill=tuple(min(255,int(c*k*1.15)) for c in base))
def glow(im,cx,cy,r,col,a):
    w,h=im.size
    ov=Image.new('RGB',(w,h),col); m=Image.new('L',(w,h),0); md=ImageDraw.Draw(m)
    md.ellipse([cx-r,cy-r,cx+r,cy+r],fill=int(255*a)); m=m.filter(ImageFilter.GaussianBlur(r/2.2))
    im.paste(ov,(0,0),m)

# 1. Cabezal de pozo («árbol de navidad») con manómetro, al caer la tarde
def cabezal(im):
    w,h=im.size; d=ImageDraw.Draw(im)
    im.paste(vgrad(w,h,[(0,(28,40,78)),(.40,(120,92,110)),(.62,(236,168,96)),(.66,(60,44,40)),(1,(26,20,22))]))
    glow(im,int(w*.30),int(h*.60),int(h*.42),(255,196,120),0.55)
    d=ImageDraw.Draw(im)
    # horizonte lejano: mancha de tanques y una torre pequeña
    for i,(x,ww,hh) in enumerate([(.06,70,40),(.12,90,48),(.19,60,34),(.78,80,44),(.86,100,52),(.94,70,38)]):
        X=int(w*x); y=int(h*.655)
        d.rectangle([X,y-hh,X+ww,y],fill=(70,52,56)); d.ellipse([X,y-hh-10,X+ww,y-hh+10],fill=(78,58,60))
    # suelo
    d.rectangle([0,int(h*.655),w,h],fill=(34,26,28))
    rnd=random.Random(4)
    for _ in range(260):
        x=rnd.randint(0,w); y=rnd.randint(int(h*.66),h); d.line([(x,y),(x+rnd.randint(4,18),y)],fill=(46,36,36),width=2)
    cx=int(w*.5); steel=(118,126,136)
    base_y=int(h*.80)
    # base de concreto
    d.rectangle([cx-230,base_y,cx+230,base_y+44],fill=(120,112,104)); d.rectangle([cx-230,base_y,cx+230,base_y+8],fill=(160,150,136))
    # cuerpo principal
    cyl(d,cx-44,int(h*.28),cx+44,base_y,steel)
    # bridas
    for y in (base_y-30,base_y-210,int(h*.46),int(h*.34)):
        cyl(d,cx-74,y-14,cx+74,y+14,(98,104,112))
        for k in range(-3,4):
            d.ellipse([cx+k*20-5,y-5,cx+k*20+5,y+5],fill=(40,42,46))
    # brazos laterales (válvulas de ala)
    yarm=int(h*.54)
    cyl(d,cx-380,yarm-26,cx+380,yarm+26,steel,vertical=False)
    for sx in (-1,1):
        # válvula: cuerpo + volante
        vx=cx+sx*250
        cyl(d,vx-42,yarm-70,vx+42,yarm+70,(104,112,122))
        cyl(d,vx-12,yarm-170,vx+12,yarm-70,(88,94,104))
        d.ellipse([vx-62,yarm-208,vx+62,yarm-176],outline=(190,70,50),width=9)
        d.line([(vx-62,yarm-192),(vx+62,yarm-192)],fill=(190,70,50),width=7); d.line([(vx,yarm-208),(vx,yarm-176)],fill=(190,70,50),width=7)
        # brida de extremo
        ex=cx+sx*380
        cyl(d,ex-(18 if sx>0 else 0),yarm-48,ex+(0 if sx>0 else 18),yarm+48,(96,102,110))
    # válvula superior y cap con manómetro
    yt=int(h*.36)
    cyl(d,cx-58,yt-66,cx+58,yt+66,(104,112,122))
    cyl(d,cx-14,int(h*.18),cx+14,yt-66,(88,94,104))
    d.ellipse([cx-70,int(h*.18)-34,cx+70,int(h*.18)-2],outline=(190,70,50),width=10)
    d.line([(cx-70,int(h*.18)-18),(cx+70,int(h*.18)-18)],fill=(190,70,50),width=8); d.line([(cx,int(h*.18)-34),(cx,int(h*.18)-2)],fill=(190,70,50),width=8)
    # manómetro
    gx,gy,gr=cx+150,int(h*.30),66
    d.line([(cx+44,gy+gr+26),(gx,gy+gr)],fill=(90,96,104),width=14)
    d.ellipse([gx-gr-8,gy-gr-8,gx+gr+8,gy+gr+8],fill=(150,120,60)); d.ellipse([gx-gr,gy-gr,gx+gr,gy+gr],fill=(238,232,214))
    for k in range(-6,7):
        a=math.radians(90+ k*22); x1=gx+int(math.cos(a)*gr*.90); y1=gy-int(math.sin(a)*gr*.90)
        x2=gx+int(math.cos(a)*gr*.70); y2=gy-int(math.sin(a)*gr*.70); d.line([(x1,y1),(x2,y2)],fill=(40,36,30),width=4)
    a=math.radians(90-58); d.line([(gx,gy),(gx+int(math.cos(a)*gr*.78),gy-int(math.sin(a)*gr*.78))],fill=(170,36,30),width=7)
    d.ellipse([gx-8,gy-8,gx+8,gy+8],fill=(40,36,30))
    # reflejo cálido en el borde derecho de las piezas
    ov=Image.new('RGBA',(w,h),(0,0,0,0)); od=ImageDraw.Draw(ov)
    od.rectangle([cx+30,int(h*.28),cx+44,base_y],fill=(255,190,110,70))
    od.rectangle([cx-380,yarm-26,cx+380,yarm-18],fill=(255,190,110,50))
    im.paste(Image.alpha_composite(im.convert('RGBA'),ov).convert('RGB'))

# 2. Tanques y tubería al amanecer
def tanques(im):
    w,h=im.size; d=ImageDraw.Draw(im)
    im.paste(vgrad(w,h,[(0,(32,58,84)),(.30,(104,128,146)),(.52,(236,190,142)),(.60,(214,150,112)),(.62,(54,50,56)),(1,(22,22,26))]))
    glow(im,int(w*.72),int(h*.58),int(h*.36),(255,214,160),0.6)
    d=ImageDraw.Draw(im)
    hz=int(h*.615)
    d.rectangle([0,hz,w,h],fill=(46,44,48))
    def tank(x,base,tw,th,col,roof=True):
        cyl(d,x,base-th,x+tw,base,col)
        # techo flotante / cúpula baja
        d.ellipse([x,base-th-int(tw*.07),x+tw,base-th+int(tw*.07)],fill=tuple(int(c*1.15) for c in col))
        # anillos
        for k in range(1,4):
            yy=base-int(th*k/4); d.line([(x,yy),(x+tw,yy)],fill=tuple(int(c*.72) for c in col),width=2)
        # escalera helicoidal
        pts=[]
        for k in range(0,13):
            t=k/12; pts.append((x+int(tw*(.12+.0*t)+ (tw*.18)*math.sin(t*6.0)),base-int(th*t)))
        d.line(pts,fill=tuple(int(c*.5) for c in col),width=3)
    # tanques lejanos
    far=(124,112,116)
    for i in range(7):
        tw=110+(i%3)*14; x=int(w*(0.02+i*0.145)); tank(x,hz+2,tw,56+(i%2)*8,far)
    # chimenea con llama
    cxf=int(w*.90); d.rectangle([cxf-6,hz-250,cxf+6,hz],fill=(58,52,56))
    for r,a in ((40,0.30),(22,0.55)):
        glow(im,cxf,hz-262,r,(255,170,70),a)
    d=ImageDraw.Draw(im); d.polygon([(cxf,hz-290),(cxf-9,hz-258),(cxf+9,hz-258)],fill=(255,196,96))
    # tanques medios
    mid=(86,78,82)
    for i,x in enumerate([int(w*.05),int(w*.34),int(w*.66)]):
        tank(x,hz+90,230,108,mid)
    # tanques cercanos
    near=(56,52,58)
    tank(int(w*.10),h-70,380,190,near); tank(int(w*.62),h-60,420,200,near)
    # tubería y soportes en primer plano
    for k in range(4):
        y=h-44-k*0
    cyl(d,0,h-74,w,h-34,(84,82,88),vertical=False)
    for x in range(40,w,170):
        d.rectangle([x,h-34,x+16,h],fill=(34,32,36)); d.rectangle([x-10,h-80,x+26,h-70],fill=(40,38,42))
    for x in range(120,w,340):
        d.rectangle([x,h-80,x+10,h-34],fill=(60,58,64))
    # bruma
    ov=Image.new('RGBA',(w,h),(0,0,0,0)); od=ImageDraw.Draw(ov)
    for y0,a in ((hz-30,58),(hz+60,40),(hz+170,26)):
        od.rectangle([0,y0,w,y0+80],fill=(255,226,196,a))
    ov=ov.filter(ImageFilter.GaussianBlur(40))
    im.paste(Image.alpha_composite(im.convert('RGBA'),ov).convert('RGB'))

# 3. Corte del subsuelo: capas, trampa, gas, petróleo, agua y un pozo
def subsuelo(im):
    w,h=im.size; d=ImageDraw.Draw(im)
    im.paste(vgrad(w,h,[(0,(196,222,236)),(1,(226,238,242))]))
    d=ImageDraw.Draw(im); top=int(h*.22); rnd=random.Random(11)
    # estratos: bandas onduladas
    layers=[(top,(124,96,62)),(top+70,(150,118,76)),(top+150,(104,92,84)),(top+250,(168,150,112)),(top+360,(88,80,78)),(top+470,(138,128,112)),(top+590,(96,88,92))]
    def wave(x,y0,amp,ph):
        return y0+amp*math.sin(x/w*7+ph)+amp*.5*math.sin(x/w*17+ph*2)
    ys=[l[0] for l in layers]
    for xi in range(0,w+1,2):
        for k,(y0,col) in enumerate(layers):
            ytop=wave(xi,y0,10+k*2,k*.9); ybot=wave(xi,(layers[k+1][0] if k+1<len(layers) else h+60),10+(k+1)*2,(k+1)*.9)
            d.line([(xi,ytop),(xi,min(h,ybot))],fill=col,width=2)
    # textura de grano en estratos
    for _ in range(9000):
        x=rnd.randint(0,w); y=rnd.randint(top,h); d.point((x,y),fill=(60,48,40) if rnd.random()<.5 else (190,170,130))
    # superficie y horizonte
    d.rectangle([0,top-14,w,top+6],fill=(86,110,62))
    # trampa anticlinal: roca sello (cúpula) sobre arenisca petrolífera
    cx,cy,rx,ry=int(w*.46),int(top+470),int(w*.30),int(h*.36)
    seal=Image.new('RGBA',(w,h),(0,0,0,0)); sd=ImageDraw.Draw(seal)
    sd.ellipse([cx-rx-60,cy-ry-60,cx+rx+60,cy+ry+60],fill=(58,54,62,255))
    res=Image.new('RGBA',(w,h),(0,0,0,0)); rd=ImageDraw.Draw(res)
    rd.ellipse([cx-rx,cy-ry,cx+rx,cy+ry],fill=(184,150,96,255))
    im.paste(Image.alpha_composite(im.convert('RGBA'),seal).convert('RGB')); im.paste(Image.alpha_composite(im.convert('RGBA'),res).convert('RGB'))
    d=ImageDraw.Draw(im)
    # recorta lo que sale por debajo: relleno de agua en la parte inferior de la arenisca
    mask=Image.new('L',(w,h),0); md=ImageDraw.Draw(mask); md.ellipse([cx-rx,cy-ry,cx+rx,cy+ry],fill=255)
    zones=[(cy-ry,cy-ry*0.55,(236,226,196)),   # gas
           (cy-ry*0.55,cy+ry*0.15,(46,36,28)), # petróleo
           (cy+ry*0.15,cy+ry+4,(78,118,142))]  # agua
    for y0,y1,col in zones:
        band=Image.new('L',(w,h),0); bd=ImageDraw.Draw(band); bd.rectangle([0,int(y0),w,int(y1)],fill=255)
        m=Image.fromarray(np.minimum(np.asarray(mask),np.asarray(band)))
        im.paste(Image.new('RGB',(w,h),col),(0,0),m)
    d=ImageDraw.Draw(im)
    for _ in range(2600):
        x=rnd.randint(cx-rx,cx+rx); y=rnd.randint(int(cy-ry*.55),int(cy+ry*.15))
        if ((x-cx)/rx)**2+((y-cy)/ry)**2<0.97: d.ellipse([x-2,y-2,x+2,y+2],fill=(150,110,60))
    # pozo vertical con revestimiento
    wx=cx; d.rectangle([wx-7,top-60,wx+7,int(cy-ry*.20)],fill=(74,78,86)); d.rectangle([wx-3,top-60,wx+3,int(cy-ry*.20)],fill=(170,176,186))
    # cabezal en superficie
    d.rectangle([wx-26,top-92,wx+26,top-60],fill=(96,100,110)); d.rectangle([wx-12,top-132,wx+12,top-92],fill=(88,92,102))
    d.ellipse([wx-34,top-150,wx+34,top-128],outline=(190,70,50),width=6)
    # flechas finas que marcan la superficie de propiedad: línea dorada discontinua en el límite del suelo
    for x in range(0,w,36): d.rectangle([x,top-18,x+20,top-12],fill=(214,176,86))
    # sol pequeño y nubes simples
    glow(im,int(w*.88),int(h*.10),90,(255,244,200),0.8); d=ImageDraw.Draw(im)
    d.ellipse([int(w*.88)-28,int(h*.10)-28,int(w*.88)+28,int(h*.10)+28],fill=(255,248,218))

def build(name,painter,**kw):
    im=Image.new('RGB',(W*S,H*S)); painter(im)
    finish(im,name,**kw)
if __name__=='__main__':
    build('cabezal-1976.webp',cabezal)
    build('tanques-alba76.webp',tanques,grain=10)
    build('subsuelo-corte76.webp',subsuelo,grain=5,vig=0.25)
    print('ok')

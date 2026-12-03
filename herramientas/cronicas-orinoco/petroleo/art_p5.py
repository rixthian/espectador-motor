# -*- coding: utf-8 -*-
# Ilustraciones propias de V-08, hechas con código (no son fotos). 1536x864, tono sepia/azul, grano de película.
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
def finish(im,name,grain=14,vig=0.55,tint=None):
    im=im.resize((W,H),Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.6))
    a=np.asarray(im).astype(np.float32)
    rng=np.random.default_rng(58)
    a+=rng.normal(0,grain,(H,W,1))
    yy,xx=np.mgrid[0:H,0:W]; r=np.sqrt(((xx-W/2)/(W/2))**2+((yy-H/2)/(H/2))**2)
    a*=(1-vig*np.clip(r-0.35,0,1)**1.6)[...,None]
    if tint is not None: a=a*0.88+np.array(tint,dtype=np.float32)*0.12
    Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(OUT+name,quality=92,method=6) if name.endswith('.webp') else None
def build(name,painter,**kw):
    im=Image.new('RGB',(W*S,H*S)); painter(im)
    finish(im,name,**kw)

def caracas(im):
    w,h=im.size; d=ImageDraw.Draw(im)
    im.paste(vgrad(w,h,[(0,(40,52,92)),(.45,(196,120,92)),(.62,(244,190,120)),(1,(60,40,48))]))
    d=ImageDraw.Draw(im); rnd=random.Random(5)
    # sol bajo
    for r,a in ((300,40),(200,70),(120,120)):
        ov=Image.new('RGB',(w,h),(0,0,0)); od=ImageDraw.Draw(ov); od.ellipse([w*0.68-r,h*0.50-r,w*0.68+r,h*0.50+r],fill=(255,214,140))
        im.paste(Image.blend(im,Image.composite(ov,im,ov.convert('L').point(lambda p:255 if p else 0)),a/255))
    d=ImageDraw.Draw(im)
    def ridge(y0,amp,col,seed,step=24):
        rr=random.Random(seed); pts=[(0,h)]; x=0; ph=rr.random()*6
        while x<=w+step:
            y=y0-amp*(0.6*math.sin(x/w*5+ph)+0.4*math.sin(x/w*13+ph*2))-rr.random()*amp*0.08
            pts.append((x,y)); x+=step
        pts.append((w,h)); d.polygon(pts,fill=col)
    ridge(h*0.50,h*0.20,(120,86,96),1); ridge(h*0.56,h*0.15,(96,68,84),2); ridge(h*0.62,h*0.10,(70,52,70),3)
    # ciudad
    base=h*0.80; x=0
    while x<w:
        bw=rnd.randint(60,150); bh=rnd.randint(150,380) if rnd.random()<.22 else rnd.randint(90,220)
        col=lerp((16,16,30),(30,28,46),rnd.random())
        d.rectangle([x,base-bh,x+bw,h],fill=col)
        for wy in range(int(base-bh+14),int(base),22):
            for wx in range(x+10,x+bw-10,20):
                if rnd.random()<.45: d.rectangle([wx,wy,wx+8,wy+11],fill=(255,210,130))
        x+=bw+rnd.randint(0,10)
    # avenida
    d.polygon([(0,h),(w,h),(w,h*0.86),(0,h*0.90)],fill=(24,20,30))
    for i in range(0,w,120): d.rectangle([i,h*0.93,i+60,h*0.935],fill=(150,126,96))
    # personas
    for i in range(46):
        px=rnd.randint(30,w-30); py=rnd.randint(int(h*0.905),int(h*0.98)); sc=0.8+(py-h*0.9)/(h*0.08)*0.9
        d.ellipse([px-7*sc,py-60*sc,px+7*sc,py-46*sc],fill=(14,12,18)); d.rounded_rectangle([px-11*sc,py-46*sc,px+11*sc,py-6*sc],6*sc,fill=(14,12,18))
        d.rectangle([px-9*sc,py-6*sc,px-2*sc,py+14*sc],fill=(14,12,18)); d.rectangle([px+2*sc,py-6*sc,px+9*sc,py+14*sc],fill=(14,12,18))
    # coches
    for cx in (w*0.2,w*0.52,w*0.83):
        cy=h*0.935; d.rounded_rectangle([cx-95,cy-34,cx+95,cy+10],18,fill=(12,10,16)); d.rounded_rectangle([cx-52,cy-62,cx+48,cy-30],16,fill=(12,10,16))
        for wx in (cx-58,cx+58): d.ellipse([wx-17,cy-2,wx+17,cy+32],fill=(6,5,9))
        d.ellipse([cx+84,cy-22,cx+96,cy-10],fill=(255,222,150))

def urna(im):
    w,h=im.size; d=ImageDraw.Draw(im); rnd=random.Random(9)
    im.paste(vgrad(w,h,[(0,(58,46,36)),(.5,(96,74,52)),(1,(34,26,20))])); d=ImageDraw.Draw(im)
    # ventana con luz
    d.rectangle([w*0.06,h*0.06,w*0.34,h*0.52],fill=(244,226,176))
    for i in (1,2): d.rectangle([w*0.06+i*(w*0.28/3)-4,h*0.06,w*0.06+i*(w*0.28/3)+4,h*0.52],fill=(60,46,34))
    d.rectangle([w*0.06,h*0.29-4,w*0.34,h*0.29+4],fill=(60,46,34))
    ov=Image.new('RGB',(w,h),(0,0,0)); od=ImageDraw.Draw(ov); od.polygon([(w*0.06,h*0.52),(w*0.34,h*0.52),(w*0.78,h),(w*0.30,h)],fill=(70,50,20)); ov=ov.filter(ImageFilter.GaussianBlur(40))
    im.paste(Image.blend(im,ImageChops_add(im,ov),0.6))
    d=ImageDraw.Draw(im)
    # mesa
    d.polygon([(0,h*0.62),(w,h*0.62),(w,h),(0,h)],fill=(84,58,36))
    for i in range(14): d.line([(0,h*0.64+i*h*0.03),(w,h*0.64+i*h*0.03+rnd.randint(-6,6))],fill=(70,48,30),width=3)
    # urna
    x0,x1,y0,y1=w*0.42,w*0.80,h*0.40,h*0.86; sk=w*0.07
    d.polygon([(x0,y0),(x1,y0),(x1+sk,y0-h*0.08),(x0+sk,y0-h*0.08)],fill=(150,112,66))
    d.rectangle([x0,y0,x1,y1],fill=(96,62,32))
    d.polygon([(x1,y0),(x1+sk,y0-h*0.08),(x1+sk,y1-h*0.08),(x1,y1)],fill=(86,58,32))
    for i in range(1,9): d.line([(x0,y0+i*(y1-y0)/9),(x1,y0+i*(y1-y0)/9)],fill=(104,72,38),width=3)
    d.polygon([(x0+w*0.07,y0-h*0.045),(x1-w*0.01,y0-h*0.045),(x1+sk-w*0.02,y0-h*0.065),(x0+sk+w*0.06,y0-h*0.065)],fill=(22,14,8))
    d.rectangle([x0+w*0.11,y0+h*0.09,x1-w*0.11,y0+h*0.26],fill=(214,190,140))
    for bx in (x0+w*0.02,x1-w*0.045): d.rectangle([bx,y0,bx+w*0.025,y1],fill=(52,48,46)); [d.ellipse([bx+w*0.0075,y0+h*0.05+i*h*0.12-5,bx+w*0.0175,y0+h*0.05+i*h*0.12+5],fill=(150,140,120)) for i in range(4)]
    d.rounded_rectangle([(x0+x1)/2-26,y0+h*0.30,(x0+x1)/2+26,y0+h*0.37],8,fill=(176,146,64)); d.ellipse([(x0+x1)/2-6,y0+h*0.325,(x0+x1)/2+6,y0+h*0.345],fill=(30,22,12))
    
    for i in range(5): d.line([(x0+w*0.13,y0+h*0.12+i*h*0.025),(x1-w*0.13,y0+h*0.12+i*h*0.025)],fill=(120,100,70),width=3)
    # papeletas sueltas
    for i in range(9):
        cx=w*0.1+rnd.random()*w*0.33; cy=h*0.72+rnd.random()*h*0.2; a=rnd.uniform(-.5,.5)
        pts=[(-60,-38),(60,-38),(60,38),(-60,38)]; pts=[(cx+px*math.cos(a)-py*math.sin(a),cy+px*math.sin(a)+py*math.cos(a)) for px,py in pts]
        d.polygon(pts,fill=lerp((226,208,164),(240,228,190),rnd.random()))
        d.line([pts[0],pts[1]],fill=(150,130,90),width=2)
        mx,my=(pts[0][0]+pts[2][0])/2,(pts[0][1]+pts[2][1])/2; d.line([(mx-14,my-6),(mx+14,my+6)],fill=(40,30,24),width=4); d.line([(mx-14,my+6),(mx+14,my-6)],fill=(40,30,24),width=4)
    # lápiz
    d.polygon([(w*0.18,h*0.93),(w*0.36,h*0.89),(w*0.36,h*0.905),(w*0.18,h*0.945)],fill=(196,150,52)); d.polygon([(w*0.16,h*0.935),(w*0.18,h*0.93),(w*0.18,h*0.945)],fill=(30,24,20))

def ImageChops_add(a,b):
    from PIL import ImageChops
    return ImageChops.add(a,b)

def pacto(im):
    w,h=im.size; d=ImageDraw.Draw(im); rnd=random.Random(31)
    im.paste(vgrad(w,h,[(0,(52,40,30)),(1,(28,22,18))])); d=ImageDraw.Draw(im)
    for i in range(18): d.line([(0,i*h/18),(w,i*h/18+rnd.randint(-8,8))],fill=(44,34,26),width=4)
    # hoja inclinada
    a=-0.05; cx,cy=w*0.46,h*0.52; hw,hh=w*0.26,h*0.44
    def rot(px,py): return (cx+px*math.cos(a)-py*math.sin(a),cy+px*math.sin(a)+py*math.cos(a))
    sh=[rot(px+18,py+22) for px,py in ((-hw,-hh),(hw,-hh),(hw,hh),(-hw,hh))]; d.polygon(sh,fill=(18,14,10))
    d.polygon([rot(*p) for p in ((-hw,-hh),(hw,-hh),(hw,hh),(-hw,hh))],fill=(232,220,184))
    # encabezado y renglones (sin texto legible)
    d.line([rot(-hw*0.6,-hh*0.82),rot(hw*0.6,-hh*0.82)],fill=(60,48,36),width=9)
    d.line([rot(-hw*0.4,-hh*0.72),rot(hw*0.4,-hh*0.72)],fill=(90,76,60),width=5)
    for i in range(11):
        y=-hh*0.55+i*hh*0.075; xx=hw*(0.8 if i%4!=3 else 0.5)
        d.line([rot(-hw*0.8,y),rot(xx,y)],fill=(120,104,84),width=4)
    # nueve firmas en tres grupos de tres
    def firma(px,py,sc):
        pts=[]; x=px
        for k in range(9):
            x+=sc*rnd.uniform(7,14); pts.append(rot(x,py+sc*rnd.uniform(-14,14)))
        for k in range(len(pts)-1): d.line([pts[k],pts[k+1]],fill=(24,36,84),width=4)
        d.line([rot(px,py+22*sc),rot(x,py+26*sc+rnd.uniform(-4,4))],fill=(24,36,84),width=3)
    for g in range(3):
        for k in range(3): firma(-hw*0.75+k*hw*0.5,hh*0.38+g*hh*0.17*0+k*0+ (g-1)*0, 1.6) if False else None
    cols=(-hw*0.78,-hw*0.12,hw*0.54)
    for g in range(3):
        for k in range(3):
            firma(cols[g],hh*0.28+k*hh*0.16,1.5)
    # sello rojo (círculo, sin texto)
    sx,sy=rot(hw*0.55,-hh*0.55)
    for r,wd in ((70,7),(52,4)): d.ellipse([sx-r,sy-r,sx+r,sy+r],outline=(150,36,36),width=wd)
    d.ellipse([sx-14,sy-14,sx+14,sy+14],fill=(150,36,36))
    # tintero y pluma
    ix,iy=w*0.83,h*0.30
    d.ellipse([ix-70,iy+30,ix+80,iy+90],fill=(14,10,8)); d.rounded_rectangle([ix-60,iy-40,ix+60,iy+60],20,fill=(30,40,70)); d.rounded_rectangle([ix-30,iy-62,ix+30,iy-36],8,fill=(22,28,52))
    d.ellipse([ix-44,iy-30,ix-18,iy+10],fill=(120,150,210))
    d.polygon([(w*0.62,h*0.86),(w*0.90,h*0.62),(w*0.905,h*0.635),(w*0.63,h*0.885)],fill=(40,28,18)); d.polygon([(w*0.60,h*0.875),(w*0.62,h*0.86),(w*0.63,h*0.885)],fill=(190,160,70))

def maracaibo(im):
    w,h=im.size; d=ImageDraw.Draw(im); rnd=random.Random(12)
    im.paste(vgrad(w,h,[(0,(28,36,76)),(.38,(210,110,80)),(.5,(250,196,120)),(.5,(200,130,92)),(.7,(86,62,80)),(1,(22,24,44))])); d=ImageDraw.Draw(im)
    hz=h*0.5
    ov=Image.new('RGB',(w,h),(0,0,0)); od=ImageDraw.Draw(ov); od.ellipse([w*0.5-380,hz-380,w*0.5+380,hz+380],fill=(120,70,20)); ov=ov.filter(ImageFilter.GaussianBlur(90)); 
    im.paste(Image.blend(im,ImageChops_add(im,ov),0.7)); d=ImageDraw.Draw(im)
    # reflejo
    for i in range(70):
        y=hz+10+i*(h-hz)/70; ww=w*(0.05+0.25*i/70)*rnd.uniform(.6,1.2); d.line([(w*0.5-ww,y),(w*0.5+ww,y)],fill=lerp((240,170,110),(70,56,84),i/70),width=3)
    def torre(x,base,s,col=(10,10,16)):
        top=base-150*s; lw=max(2,int(3.2*s)); hb=26*s; ht=4*s
        d.line([(x-hb,base),(x-ht,top)],fill=col,width=lw); d.line([(x+hb,base),(x+ht,top)],fill=col,width=lw)
        n=7
        for k in range(n+1):
            t=k/n; y=base+(top-base)*t; ww=hb+(ht-hb)*t
            d.line([(x-ww,y),(x+ww,y)],fill=col,width=max(1,lw-1))
            if k<n:
                t2=(k+1)/n; y2=base+(top-base)*t2; w2=hb+(ht-hb)*t2
                d.line([(x-ww,y),(x+w2,y2)],fill=col,width=max(1,lw-2)); d.line([(x+ww,y),(x-w2,y2)],fill=col,width=max(1,lw-2))
        d.rectangle([x-9*s,top-16*s,x+9*s,top],fill=col)
        d.rectangle([x-46*s,base-2*s,x+46*s,base+10*s],fill=col)
        for dx in (-34,-12,12,34): d.line([(x+dx*s,base+10*s),(x+dx*s,base+34*s)],fill=col,width=max(2,int(3*s)))
    for x,b,s in ((w*0.10,h*0.64,1.9),(w*0.26,h*0.58,1.2),(w*0.40,h*0.545,0.8),(w*0.62,h*0.55,0.9),(w*0.76,h*0.6,1.4),(w*0.90,h*0.68,2.2),(w*0.52,h*0.525,0.5)): torre(x,b,s)
    # petrolero
    tx,ty=w*0.30,h*0.745
    d.polygon([(tx-300,ty),(tx+300,ty),(tx+260,ty+40),(tx-270,ty+40)],fill=(8,8,14)); d.rectangle([tx+190,ty-52,tx+250,ty],fill=(8,8,14)); d.rectangle([tx+210,ty-84,tx+226,ty-52],fill=(8,8,14))
    d.rectangle([tx-240,ty-14,tx+170,ty],fill=(8,8,14))
    for i in range(12): d.rectangle([tx-220+i*30,ty-22,tx-210+i*30,ty-14],fill=(8,8,14))
    d.rectangle([tx+226,ty-40,tx+238,ty-30],fill=(255,210,130))
    # llamarada pequeña
    fx,fy=w*0.62,h*0.55-0.9*168
    for r,c in ((26,(255,150,60)),(16,(255,220,120))): d.ellipse([fx-r*0.6,fy-r*1.6,fx+r*0.6,fy+r*0.3],fill=c)

if __name__=='__main__':
    build('caracas58.webp',caracas,tint=(255,200,140)); build('urna58.webp',urna,tint=(255,200,150)); build('pacto58.webp',pacto,tint=(255,210,160)); build('maracaibo58.webp',maracaibo,tint=(255,190,140))
    print('ok')

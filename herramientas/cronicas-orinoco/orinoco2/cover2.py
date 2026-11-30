from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math
W,H=1200,675
S=2
B='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
R='/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf'
f=lambda p,s:ImageFont.truetype(p,s*S)
bg=Image.new('RGB',(W*S,H*S),(22,32,66))
d=ImageDraw.Draw(bg)
for y in range(H*S):
    k=y/(H*S); d.line([(0,y),(W*S,y)],fill=(int(24-6*k),int(34-8*k),int(72-18*k)))

fl=None
base=bg.copy()
bg=base
d=ImageDraw.Draw(bg)
# marco fino dorado
gold=(214,176,86)
d.rectangle([18*S,18*S,(W-18)*S,(H-18)*S],outline=gold,width=2*S)
d.rectangle([0,(H-14)*S,W*S,H*S],fill=(150,30,45))
# foto con marco dorado
im=Image.open('img/porteo_ia.webp').convert('RGB')
pw,ph=420,420
im=im.crop((int(im.width*0.30),0,int(im.width*0.30)+im.height,im.height)).resize((pw*S,ph*S),Image.LANCZOS)
x0,y0=730,78
pad=12
d.rectangle([(x0-pad)*S,(y0-pad)*S,(x0+pw+pad)*S,(y0+ph+pad)*S],fill=(176,138,50))
d.rectangle([(x0-pad+4)*S,(y0-pad+4)*S,(x0+pw+pad-4)*S,(y0+ph+pad-4)*S],fill=(243,220,152))
d.rectangle([(x0-3)*S,(y0-3)*S,(x0+pw+3)*S,(y0+ph+3)*S],fill=(120,88,28))
bg.paste(im,(x0*S,y0*S))
# sello jesuita (IHS) dibujado
def sello(cx,cy,r):
    d.ellipse([(cx-r)*S,(cy-r)*S,(cx+r)*S,(cy+r)*S],outline=gold,width=3*S)
    d.ellipse([(cx-r+7)*S,(cy-r+7)*S,(cx+r-7)*S,(cy+r-7)*S],outline=gold,width=1*S)
    for i in range(24):
        a=i*math.pi/12
        r1=r-12; r2=r-4 if i%2 else r-1
        d.line([((cx+r1*math.cos(a))*S,(cy+r1*math.sin(a))*S),((cx+r2*math.cos(a))*S,(cy+r2*math.sin(a))*S)],fill=gold,width=2*S)
    t='IHS'; ft=f(B,int(r*0.62))
    tw=d.textlength(t,font=ft); 
    d.text((cx*S-tw/2,(cy-r*0.52)*S),t,font=ft,fill=gold)
    # cruz sobre la H
    d.rectangle([(cx-2)*S,(cy-r*0.78)*S,(cx+2)*S,(cy-r*0.36)*S],fill=gold)
    d.rectangle([(cx-r*0.13)*S,(cy-r*0.64)*S,(cx+r*0.13)*S,(cy-r*0.6)*S],fill=gold)
    # tres clavos
    for dx in (-r*0.26,0,r*0.26):
        d.polygon([((cx+dx-4)*S,(cy+r*0.42)*S),((cx+dx+4)*S,(cy+r*0.42)*S),((cx+dx)*S,(cy+r*0.78)*S)],fill=gold)
sello(x0+pw+pad-8-45,y0+ph+pad+12,0) if False else None
sello(1090,600,0) if False else None

def paloma(cx,cy,sz,flip=1):
    import math
    w=(250,250,252); sh=(205,210,225)
    # cuerpo
    d.ellipse([(cx-sz*0.5)*S,(cy-sz*0.16)*S,(cx+sz*0.5)*S,(cy+sz*0.2)*S],fill=w)
    # cola
    d.polygon([((cx-sz*0.45*flip)*S,(cy)*S),((cx-sz*0.95*flip)*S,(cy+sz*0.12)*S),((cx-sz*0.9*flip)*S,(cy-sz*0.05)*S)],fill=w)
    # cabeza y pico
    d.ellipse([(cx+sz*0.38*flip-sz*0.14)*S,(cy-sz*0.3)*S,(cx+sz*0.38*flip+sz*0.14)*S,(cy-sz*0.02)*S],fill=w)
    d.polygon([((cx+sz*0.5*flip)*S,(cy-sz*0.17)*S),((cx+sz*0.64*flip)*S,(cy-sz*0.13)*S),((cx+sz*0.5*flip)*S,(cy-sz*0.1)*S)],fill=(235,170,60))
    d.ellipse([(cx+sz*0.42*flip)*S,(cy-sz*0.21)*S,(cx+sz*0.46*flip)*S,(cy-sz*0.17)*S],fill=(30,30,40))
    # alas levantadas
    d.polygon([((cx-sz*0.2)*S,(cy-sz*0.08)*S),((cx-sz*0.55)*S,(cy-sz*0.75)*S),((cx-sz*0.05)*S,(cy-sz*0.55)*S),((cx+sz*0.2)*S,(cy-sz*0.08)*S)],fill=w,outline=sh)
    d.polygon([((cx-sz*0.05)*S,(cy-sz*0.06)*S),((cx+sz*0.05)*S,(cy-sz*0.7)*S),((cx+sz*0.3)*S,(cy-sz*0.4)*S),((cx+sz*0.28)*S,(cy-sz*0.04)*S)],fill=(238,240,248),outline=sh)
# titulo
d.text((70*S,60*S),"El Espectador de historias",font=f(B,34),fill=(250,244,226))
d.rectangle([70*S,106*S,526*S,111*S],fill=(176,36,50))
d.text((70*S,124*S),"CRÓNICAS · MAPAS · DOCUMENTOS",font=f(R,15),fill=(225,225,235))
d.text((70*S,205*S),"CRÓNICA 2",font=f(B,26),fill=(232,196,100))
d.rectangle([70*S,243*S,240*S,246*S],fill=(232,196,100))
for i,l in enumerate(["El raudal que","no se dejaba","pasar"]):
    d.text((70*S,(268+i*72)*S),l,font=f(B,56),fill=(250,244,226))
d.text((70*S,505*S),"El Orinoco de los misioneros · Los raudales",font=f(R,22),fill=(220,220,230))
d.text((70*S,545*S),"Siglos XVII–XVIII",font=f(R,18),fill=(190,190,205))
# sello abajo-izquierda
sello(1090,590,52) if False else sello(100,615,0) if False else None

# bandera real (Commons) detras del sello IHS real (Commons, dominio publico)
fl=Image.open('../orinoco/flag_vat.png').convert('RGB').resize((104*S,104*S),Image.LANCZOS)
fx,fy=1030,532
d.rectangle([(fx-3)*S,(fy-3)*S,(fx+104+3)*S,(fy+104+3)*S],fill=gold)
bg.paste(fl,(fx*S,fy*S))
_r=Image.open('../orinoco/ihs.png').convert('RGBA'); _w=Image.new('RGBA',_r.size,(255,255,255,255)); _w.alpha_composite(_r)
_a=_w.convert('L').point(lambda v:255-v)
ihs=Image.new('RGBA',_r.size,(0,0,0,0)); ihs.putalpha(_a)
bb=_a.getbbox(); ihs=ihs.crop(bb)
k=96*S/ihs.height
ihs=ihs.resize((int(ihs.width*k),96*S),Image.LANCZOS)
gold_l=Image.new('RGBA',ihs.size,(236,196,96,255)); gold_l.putalpha(ihs.split()[3])
disc=Image.new('RGBA',(130*S,130*S),(0,0,0,0)); dd=ImageDraw.Draw(disc)
dd.ellipse([0,0,130*S-1,130*S-1],fill=(22,32,66,255),outline=gold,width=3*S)
cxs,cys=fx-8,fy+52
bg.paste(disc,((cxs-65)*S,(cys-65)*S),disc)
bg.paste(gold_l,(cxs*S-ihs.width//2,cys*S-ihs.height//2),gold_l)
paloma(880,600,50); paloma(810,566,40); paloma(940,546,34)
bg=bg.resize((W,H),Image.LANCZOS)
bg.save('caratula_02.jpg',quality=93)

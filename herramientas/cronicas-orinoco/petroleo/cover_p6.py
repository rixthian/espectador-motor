from PIL import Image, ImageDraw, ImageFont
W,H=1200,675; S=2
B='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
R='/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf'
f=lambda p,s:ImageFont.truetype(p,int(s*S))
bg=Image.new('RGB',(W*S,H*S)); d=ImageDraw.Draw(bg)
for y in range(H*S):
    k=y/(H*S); d.line([(0,y),(W*S,y)],fill=(int(24-6*k),int(34-8*k),int(72-18*k)))
gold=(214,176,86); cream=(250,244,226)
d.rectangle([18*S,18*S,(W-18)*S,(H-18)*S],outline=gold,width=2*S)
im=Image.open('/home/claude/work/motor-aa/imagenes/petroleo/bandera-1976.webp').convert('RGB').crop((300,0,1030,864))
ph=480; pw=round(im.width*ph/im.height)
im=im.resize((pw*S,ph*S),Image.LANCZOS)
x0,y0=880-pw//2,92; pad=11
d.rectangle([(x0-pad)*S,(y0-pad)*S,(x0+pw+pad)*S,(y0+ph+pad)*S],fill=(176,138,50))
d.rectangle([(x0-pad+4)*S,(y0-pad+4)*S,(x0+pw+pad-4)*S,(y0+ph+pad-4)*S],fill=(243,220,152))
d.rectangle([(x0-3)*S,(y0-3)*S,(x0+pw+3)*S,(y0+ph+3)*S],fill=(120,88,28))
bg.paste(im,(x0*S,y0*S))
cap="Ilustración simulada con IA"
fc=f(R,15); cw=d.textlength(cap,font=fc)/S
d.text(((880-cw/2)*S,(y0+ph+pad+10)*S),cap,font=fc,fill=(200,200,215))
avail=x0-pad-60-26
def fit(text,path,size):
    while d.textlength(text,font=f(path,size))/S>avail: size-=1
    return size
T=lambda x,y,t,fn,c:d.text((x*S,y*S),t,font=fn,fill=c)
T(60,48,"El Espectador de historias",f(B,30),cream)
d.rectangle([60*S,90*S,470*S,94*S],fill=gold)
T(60,128,"PETRÓLEO Y PODER",f(B,24),gold)
L1=["El día que el dueño","tomó el negocio"]
sz=min(fit(l,B,52) for l in L1)
for i,l in enumerate(L1): T(60,164+i*62,l,f(B,sz),cream)
d.rectangle([60*S,368*S,x0*S-60*S,370*S],fill=gold)
T(60,392,"OIL AND POWER",f(B,22),gold)
L2=["The Day the Owner","Took Over the Business"]
sz2=min(fit(l,B,36) for l in L2)
for i,l in enumerate(L2): T(60,426+i*46,l,f(B,sz2),(228,228,238))
s1="1 de enero de 1976: el traspaso de la industria petrolera"; s2="1 January 1976: the Transfer of the Oil Industry"
T(60,560,s1,f(R,fit(s1,R,19)),(200,200,215))
T(60,590,s2,f(R,fit(s2,R,17)),(170,170,190))
d.rectangle([60*S,630*S,1140*S,634*S],fill=(196,30,48))
bg=bg.resize((W,H),Image.LANCZOS); bg.save('/home/claude/work/motor-aa/imagenes/petroleo/caratula-p6.jpg',quality=93)
print(pw,ph,x0,avail,sz,sz2)

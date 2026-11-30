from PIL import Image, ImageDraw, ImageFont
W,H=1200,675; S=2
B='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
R='/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf'
f=lambda p,s:ImageFont.truetype(p,s*S)
bg=Image.new('RGB',(W*S,H*S)); d=ImageDraw.Draw(bg)
for y in range(H*S):
    k=y/(H*S); d.line([(0,y),(W*S,y)],fill=(int(24-6*k),int(34-8*k),int(72-18*k)))
gold=(214,176,86); cream=(250,244,226)
d.rectangle([18*S,18*S,(W-18)*S,(H-18)*S],outline=gold,width=2*S)
im=Image.open('/home/claude/work/motor-aa/imagenes/caura/mapa-hartsinck-1770-caura-parima.webp').convert('RGB')
pw=500; ph=round(im.height*pw/im.width)
ph=min(ph,420); im=im.resize((pw*S,round(im.height*pw/im.width*S)),Image.LANCZOS).crop((0,0,pw*S,ph*S))
x0,y0=665,110; pad=11
d.rectangle([(x0-pad)*S,(y0-pad)*S,(x0+pw+pad)*S,(y0+ph+pad)*S],fill=(176,138,50))
d.rectangle([(x0-pad+4)*S,(y0-pad+4)*S,(x0+pw+pad-4)*S,(y0+ph+pad-4)*S],fill=(243,220,152))
d.rectangle([(x0-3)*S,(y0-3)*S,(x0+pw+3)*S,(y0+ph+3)*S],fill=(120,88,28))
bg.paste(im,(x0*S,y0*S))
d.text((x0*S,(y0+ph+22)*S),"Mapa de Hartsinck, Ámsterdam, 1770",font=f(R,15),fill=(200,200,215))
T=lambda x,y,t,fn,c:d.text((x*S,y*S),t,font=fn,fill=c)
T(60,48,"El Espectador de historias",f(B,30),cream)
d.rectangle([60*S,90*S,470*S,94*S],fill=gold)
T(60,128,"CRÓNICA 15",f(B,24),gold)
for i,l in enumerate(["Medewadi,","el río y","sus pueblos"]):
    T(60,164+i*62,l,f(B,52),cream)
d.rectangle([60*S,368*S,560*S,370*S],fill=gold)
T(60,392,"CHRONICLE 15",f(B,22),gold)
for i,l in enumerate(["Medewadi, the river","and its peoples"]):
    T(60,426+i*46,l,f(B,38),(228,228,238))
T(60,560,"El Orinoco de los misioneros · Caura, capítulo 1",f(R,19),(200,200,215))
T(60,590,"The Orinoco of the Missionaries",f(R,17),(170,170,190))
bg=bg.resize((W,H),Image.LANCZOS); bg.save('caratula-15.jpg',quality=93)

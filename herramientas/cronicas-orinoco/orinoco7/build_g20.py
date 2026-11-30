# -*- coding: utf-8 -*-
import html, json, sys, os
sys.path.insert(0,'/home/claude/work/out/orinoco7')
import contenido_g20 as C
E=lambda s: html.escape(s, quote=False)
EA=lambda s: html.escape(s, quote=True)
V=open('/home/claude/work/out/blogger_post_05.html',encoding='utf-8').read()
ORO='linear-gradient(135deg,#7a5a14 0%,#f2d98a 20%,#bf9331 45%,#f7e7a8 70%,#8a6a1c 100%)'
def marco(k,i,full=False):
    f=C.FIG[k]; w=f['mx']+28
    st=f'width:{w}px;max-width:100%;margin:0 auto;padding:12px;box-sizing:border-box;background:{ORO};border-radius:3px;box-shadow:0 0 0 1px #4d390a,0 8px 22px rgba(50,35,5,.35),inset 0 0 0 1px rgba(255,248,210,.55)'
    if full: st='width:100%;margin:0 auto;padding:9px;box-sizing:border-box;background:'+ORO+';border-radius:3px;box-shadow:0 0 0 1px #4d390a,inset 0 0 0 1px rgba(255,248,210,.55)'
    img=f'<img src="{f["u"]}" width="{f["w"]}" height="{f["h"]}" style="display:block;width:100%;height:auto;border:3px solid #3f2d06;box-sizing:border-box;background:#222" alt="{EA(f["alt"][i])}" loading="lazy">'
    return f'<div class="cr6-oro" style="{st}">{img}</div>'
def fig(k,i):
    f=C.FIG[k]
    return f'<figure class="sl-fig cr6-fig" style="margin:1.8em auto">{marco(k,i)}<figcaption style="text-align:center">{E(f["cap"][i])}</figcaption></figure>'
def p(t,cap=False): return f'<p class="sl-n{" sl-capitular" if cap else ""}">{E(t)}</p>'
ROM=['I','II','III','IV','V','VI','VII','VIII','IX','X']
def ficha(i):
    fd=C.FICHA['es' if i==0 else 'en']
    rows=''.join(f'<tr><th scope="row" style="text-align:left;vertical-align:top;padding:6px 8px;width:38%;font-weight:700;background:#efe5c4;border-top:1px solid #d6c68f">{E(a)}</th><td style="vertical-align:top;padding:6px 8px;border-top:1px solid #d6c68f">{E(b)}</td></tr>' for a,b in fd['filas'])
    return ('<aside class="cr6-ficha" aria-label="'+EA(fd['sub'])+'" style="float:right;width:min(340px,100%);margin:4px 0 20px 28px;box-sizing:border-box;border:1px solid #b79a4a;background:#f8f3e2;color:#2a2212;font:400 .92rem/1.4 Georgia,serif;box-shadow:0 4px 14px rgba(40,28,4,.18)">'
      f'<div style="padding:10px 12px;text-align:center;font:700 1.12rem Georgia,serif;background:linear-gradient(#ecd68f,#d8b858);color:#2a1f05">{E(fd["titulo"])}</div>'
      f'<div style="padding:3px 12px;text-align:center;font-size:.78rem;letter-spacing:.08em;text-transform:uppercase;background:#efe5c4;color:#5a4710">{E(fd["sub"])}</div>'
      f'<div style="padding:12px 14px 6px">{marco("gum",i,full=True)}<p style="margin:6px 0 0;text-align:center;font-size:.76rem;color:#5a4710">{E(C.FIG["gum"]["cap"][i])}</p></div>'
      f'<table style="width:100%;border-collapse:collapse;margin:4px 0 0;font-size:.88rem"><tbody>{rows}</tbody></table>'
      f'<div style="padding:6px 12px;font-size:.74rem;color:#5a4710;border-top:1px solid #d6c68f">{E(fd["pie"])}</div></aside>')
LIC=['<p class="sl-lic">Texto: Redacción de El Espectador de historias · © El Espectador de historias. Todos los derechos reservados; se permiten citas breves con atribución (<a href="/p/terms-of-use.html#permitted">Términos de uso</a>). Las imágenes conservan sus propios derechos y licencias, indicadas en cada pie.</p>',
     '<p class="sl-lic">Text: Editorial staff of El Espectador de historias · © El Espectador de historias. All rights reserved; brief quotations are permitted with attribution (<a href="/p/terms-of-use.html#permitted">Terms of use</a>). Images retain their own rights and licences, stated in each caption.</p>']
URLS=json.load(open('/home/claude/work/s2/s2.json'))
def idx(i):
    li=''
    for n,x in enumerate(C.IDX,1):
        u=URLS[str(n)]['url']
        li+=f'<li class="sl-n"><a href="{u}"><b>{E(x[0] if i==0 else x[1])}</b></a>. {E(x[2] if i==0 else x[3])}</li>'
    return f'<ol class="fm-lista" start="1">{li}</ol>'
def block(i,lang):
    sec=[]
    for n,s in enumerate(C.SEC):
        parts=[];cu=False
        for b in s['body']:
            if b[0]=='p': parts.append(p(b[1+i],cap=(n==0 and not cu))); cu=True
            elif b[0]=='fig': parts.append(fig(b[1],i))
            elif b[0]=='idx': parts.append(idx(i))
        num=('Parte ' if i==0 else 'Part ')+ROM[n]; t=s['t'][i]
        sec.append(f'<section class="sl-sec" id="{s["id"]}" data-k="{s["k"]}" data-etq="{EA(num)} · {EA(t)}"><h2 class="sl-cap sl-n" data-voz="{EA(s["voz"][i])}"><span class="sl-cap-num">{num}</span><span class="sl-cap-t">{E(t)}</span></h2>'+''.join(parts)+'</section>')
    minuto=''.join(f'<li class="sl-n">{E(m[i])}</li>' for m in C.MINUTO)
    head=f'<header class="sl-cab"><p class="sl-kicker">{E(C.KICKER[i])}</p> <p class="sl-dek sl-n">{E(C.DEK[i])}</p></header>'
    aside=f'<aside class="sl-minuto" aria-label="{EA(C.MIN_T[i])}"><p class="sl-minuto-t sl-n">{E(C.MIN_T[i])}</p><ol>{minuto}</ol></aside>'
    pal=''.join(f'<li class="sl-n"><b>{E(x[i])}:</b> {E(x[2+i])}</li>' for x in C.PALABRAS)
    se,lq=('Se dice:','Lo que muestran las fuentes:') if i==0 else ('It is said:','What the sources show:')
    mit=''
    for x in C.MITOS:
        c=x[0] if i==0 else x[2]; r=x[1] if i==0 else x[3]
        mit+=f'<li class="sl-n"><b>{se}</b> {E(c)} <b>{lq}</b> {E(r.split(": ",1)[1])}</li>'
    lin=''.join(f'<li><b>{E(x[0] if i==0 else x[2])}</b><span>{E(x[1] if i==0 else x[3])}</span></li>' for x in C.LINEA)
    fu=C.FUENTES if i==0 else C.FUENTES_EN
    foot=f'<footer class="sl-pie"><p class="sl-orn" aria-hidden="true">❦</p><h2 class="sl-pie-t">{E(C.FUE_T[i])}</h2><ul class="sl-fuentes">'+''.join(f'<li>{E(x)}</li>' for x in fu)+'</ul>'+LIC[i]+'</footer>'
    sc=lambda id,k,t,tag,body: f'<section class="sl-sec" id="{id}" data-k="{k}" data-etq="{EA(t)}"><h2 class="fm-sec-t sl-n">{E(t)}</h2>{body}</section>'
    return (f'<div class="sl-v" lang="{lang}"'+('' if i==0 else ' hidden=""')+'>'+head+ficha(i)+aside+''.join(sec)
      +sc('fm-palabras','palabras',C.PAL_T[i],'ul',f'<ul class="fm-lista">{pal}</ul>')
      +sc('fm-mitos','mitos',C.MIT_T[i],'ul',f'<ul class="fm-lista">{mit}</ul>')
      +sc('fm-linea','linea',C.LIN_T[i],'ol',f'<ol class="fm-linea">{lin}</ol>')+foot+'</div>')
def build():
    HASH=os.environ.get('HASH','HASH')
    COVER='https://cdn.jsdelivr.net/gh/rixthian/espectador-motor@'+HASH+'/imagenes/cierre/caratula-20.jpg'
    alt='Carátula de Crónica 20: Lo que callan las fuentes. Portada de la Historia corográfica de Caulín, 1779, dominio público. Diseño © El Espectador de historias.'
    cover=f'<div class="separator" style="clear: both;"><a href="{COVER}" style="display: block; padding: 1em 0; text-align: center;"><img alt="{EA(alt)}" border="0" style="max-width:100%;height:auto" width="1200" data-original-height="675" data-original-width="1200" src="{COVER}"></a></div>'
    css='<style>@media (max-width:700px){.cr6-ficha{float:none !important;width:auto !important;margin:0 0 20px !important}}</style>'
    i0=V.find('<div class="sl-barra"'); j0=V.find('<div class="sl-v" lang="es">')
    barra=V[i0:j0].replace('16 min de lectura','14 min de lectura').replace('16 min read','14 min read')
    ee='Crónica 20 · El Orinoco de los misioneros · Lo que callan las fuentes'
    en='Chronicle 20 · The Orinoco of the Missionaries · What the sources leave unsaid'
    wrap=f'<div class="sbz-lec fm" data-id="orinoco_20_cierre" data-etq-en="{EA(en)}" data-etq-es="{EA(ee)}">'
    return css+cover+wrap+barra+block(0,'es')+block(1,'en')+'</div>'
out=build()
open('/home/claude/work/out/orinoco7/blogger_post_g20.html','w',encoding='utf-8').write(out)
json.dump({'title':'Crónica 20 · El Orinoco de los misioneros · Lo que callan las fuentes','len':len(out)},open('/home/claude/work/out/orinoco7/blogger_meta_g20.json','w'),ensure_ascii=False)
print(len(out))

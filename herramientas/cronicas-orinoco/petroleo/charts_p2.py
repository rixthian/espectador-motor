# -*- coding: utf-8 -*-
# Gráficas SVG de V-05 (una por idioma). Cifras: las citadas en la crónica.
import os, html
OUT='/home/claude/work/motor-aa/imagenes/petroleo/'
BG='#fbf6e6'; INK='#2a2212'; GOLD='#b79a4a'; DG='#7a5a14'; RED='#9b2c1f'; GRID='#e3d6a8'; MUT='#6b5a2a'
F="font-family:Georgia,'Times New Roman',serif"
e=lambda s: html.escape(s,quote=False)
def head(w,h,title,sub):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img">'
      f'<rect width="{w}" height="{h}" fill="{BG}"/><rect x="14" y="14" width="{w-28}" height="{h-28}" fill="none" stroke="{GOLD}" stroke-width="2"/>'
      f'<text x="{w/2}" y="62" text-anchor="middle" style="{F}" font-size="30" font-weight="700" fill="{INK}">{e(title)}</text>'
      f'<text x="{w/2}" y="92" text-anchor="middle" style="{F}" font-size="19" font-style="italic" fill="{MUT}">{e(sub)}</text>')
def foot(w,h,src):
    return (f'<line x1="40" y1="{h-58}" x2="{w-40}" y2="{h-58}" stroke="{GRID}"/>'
      f'<text x="{w/2}" y="{h-30}" text-anchor="middle" style="{F}" font-size="15" fill="{MUT}">{e(src)}</text>'
      f'<rect x="14" y="{h-20}" width="{w-28}" height="4" fill="{RED}"/></svg>')
def fmt(v,es):
    if v==int(v): r=str(int(v))
    elif v<1: r='%.3f'%v
    else: r='%.1f'%v
    return r.replace('.',',') if es else r

def prod(es):
    W,H=1200,675
    yrs=list(range(1917,1930))
    vals=[0.227,0.368,0.258,0.548,1.5,2.4,4.2,9.2,20.2,36.6,63.2,106,136]
    t=('Barriles de petróleo producidos por año en Venezuela, 1917-1929' if es else 'Barrels of oil produced per year in Venezuela, 1917–1929')
    sub=('En millones de barriles' if es else 'In millions of barrels')
    s=head(W,H,t,sub)
    x0,x1,yb,ytop=90,1110,560,150
    n=len(vals); bw=(x1-x0)/n
    for g in (0,25,50,75,100,125):
        y=yb-(g/140)*(yb-ytop)
        s+=f'<line x1="{x0}" y1="{y:.1f}" x2="{x1}" y2="{y:.1f}" stroke="{GRID}"/><text x="{x0-10}" y="{y+5:.1f}" text-anchor="end" style="{F}" font-size="15" fill="{MUT}">{g}</text>'
    s+=f'<defs><pattern id="h" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="8" height="8" fill="{GOLD}"/><line x1="0" y1="0" x2="0" y2="8" stroke="{BG}" stroke-width="3"/></pattern></defs>'
    for i,(yr,v) in enumerate(zip(yrs,vals)):
        h=(v/140)*(yb-ytop); x=x0+i*bw+bw*0.15; w=bw*0.7; y=yb-h
        fill='url(#h)' if yr==1929 else (RED if yr==1922 else DG)
        s+=f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{max(h,1.5):.1f}" fill="{fill}" stroke="{INK}" stroke-width=".6"/>'
        lab=fmt(v,es)
        s+=f'<text x="{x+w/2:.1f}" y="{y-8:.1f}" text-anchor="middle" style="{F}" font-size="16" font-weight="700" fill="{INK}">{lab}</text>'
        s+=f'<text x="{x+w/2:.1f}" y="{yb+24}" text-anchor="middle" style="{F}" font-size="16" fill="{INK}">{yr}</text>'
    s+=f'<line x1="{x0}" y1="{yb}" x2="{x1}" y2="{yb}" stroke="{INK}" stroke-width="1.5"/>'
    # anotación Barroso 2
    bx=x0+5*bw+bw*0.5
    note=('Dic. 1922: Barroso 2' if es else 'Dec. 1922: Barroso 2')
    s+=f'<text x="{bx-40:.1f}" y="{ytop+30}" text-anchor="middle" style="{F}" font-size="17" font-style="italic" fill="{RED}">{e(note)}</text>'
    s+=f'<line x1="{bx:.1f}" y1="{ytop+40}" x2="{bx:.1f}" y2="{yb-70}" stroke="{RED}" stroke-dasharray="5 4"/>'
    est=('1929: con estimación del último tramo del año' if es else '1929: includes an estimate for the last part of the year')
    s+=f'<text x="{x0}" y="{ytop-6}" text-anchor="start" style="{F}" font-size="15" fill="{MUT}">{e(est)}</text>'
    src=('Fuente: tabla del American Institute of Mining and Metallurgical Engineers (1929). Elaboración propia.' if es else 'Source: table of the American Institute of Mining and Metallurgical Engineers (1929). Own elaboration.')
    s+=foot(W,H,src)
    return s

def escalera(es):
    W,H=1200,675
    t=('El petróleo deja atrás a los cultivos de siempre' if es else 'Oil leaves the traditional crops behind')
    sub=('Cuándo sus exportaciones superaron a las demás, según un estudio de economía' if es else 'When its exports overtook the others, according to an economics study')
    s=head(W,H,t,sub)
    steps=[('1923',('al cacao','cacao')),('1925',('al café','coffee')),('1926',('al cacao y al café juntos','cacao and coffee together')),('1928',('a todas las exportaciones tradicionales juntas','all traditional exports combined'))]
    x0=90; bw=250; yb=560
    for i,(yr,(a,b)) in enumerate(steps):
        h=90+i*90; x=x0+i*(bw+10); y=yb-h
        s+=f'<rect x="{x}" y="{y}" width="{bw}" height="{h}" fill="{DG if i<3 else RED}" stroke="{INK}" stroke-width=".8"/>'
        s+=f'<text x="{x+bw/2}" y="{y+46}" text-anchor="middle" style="{F}" font-size="42" font-weight="700" fill="#fbf6e6">{yr}</text>'
        txt=(a if es else b)
        pre=('Supera ' if es else 'Passes ')
        # wrap
        words=(pre+txt).split(); lines=[]; cur=''
        for wd in words:
            if len(cur)+len(wd)+1>22: lines.append(cur); cur=wd
            else: cur=(cur+' '+wd).strip()
        lines.append(cur)
        for k,l in enumerate(lines[:3]):
            s+=f'<text x="{x+bw/2}" y="{y+78+k*24}" text-anchor="middle" style="{F}" font-size="19" fill="#fbf6e6">{e(l)}</text>'
    s+=f'<line x1="{x0}" y1="{yb}" x2="{W-90}" y2="{yb}" stroke="{INK}" stroke-width="1.5"/>'
    note=('Otra cronología sitúa en 1926 el primer puesto del petróleo entre las exportaciones; las fuentes no coinciden en el año exacto.' if es else 'Another chronology puts oil first among exports in 1926; the sources do not agree on the exact year.')
    s+=f'<text x="{W/2}" y="{yb+40}" text-anchor="middle" style="{F}" font-size="17" font-style="italic" fill="{MUT}">{e(note)}</text>'
    src=('Fuente: estudio de economía de la Universidad del Zulia, citado en las fuentes al pie. Elaboración propia.' if es else 'Source: economics study of the University of Zulia, cited in the sources below. Own elaboration.')
    s+=foot(W,H,src)
    return s

def capital(es):
    W,H=1200,675
    t=('El dinero y el petróleo llegan de fuera' if es else 'The money and the oil come from abroad')
    sub=('Inversión extranjera en Venezuela y petróleo venezolano que entra en Estados Unidos' if es else 'Foreign investment in Venezuela and Venezuelan oil entering the United States')
    s=head(W,H,t,sub)
    yb=540; ytop=190
    # panel izquierdo
    lt=('Inversión (millones de US$)' if es else 'Investment (millions of US$)')
    s+=f'<text x="330" y="150" text-anchor="middle" style="{F}" font-size="21" font-weight="700" fill="{INK}">{e(lt)}</text>'
    L=[('EE. UU. 1914' if es else 'US 1914',8,DG),('EE. UU. 1930' if es else 'US 1930',247.2,RED),('G. Bretaña 1930' if es else 'Britain 1930',125,GOLD)]
    for i,(lab,v,c) in enumerate(L):
        h=(v/260)*(yb-ytop); x=90+i*150; y=yb-h
        s+=f'<rect x="{x}" y="{y:.1f}" width="110" height="{h:.1f}" fill="{c}" stroke="{INK}" stroke-width=".6"/>'
        s+=f'<text x="{x+55}" y="{y-9:.1f}" text-anchor="middle" style="{F}" font-size="20" font-weight="700" fill="{INK}">{fmt(v,es)}</text>'
        s+=f'<text x="{x+55}" y="{yb+26}" text-anchor="middle" style="{F}" font-size="16" fill="{INK}">{e(lab)}</text>'
    s+=f'<line x1="70" y1="{yb}" x2="560" y2="{yb}" stroke="{INK}" stroke-width="1.5"/>'
    # panel derecho
    rt=('Crudo venezolano importado por EE. UU.' if es else 'Venezuelan crude imported by the US')
    rt2=('(millones de barriles)' if es else '(millions of barrels)')
    s+=f'<text x="885" y="138" text-anchor="middle" style="{F}" font-size="21" font-weight="700" fill="{INK}">{e(rt)}</text><text x="885" y="164" text-anchor="middle" style="{F}" font-size="18" fill="{MUT}">{e(rt2)}</text>'
    R=[('1926',12.5,DG),('1929',50.7,RED)]
    for i,(lab,v,c) in enumerate(R):
        h=(v/55)*(yb-ytop); x=700+i*200; y=yb-h
        s+=f'<rect x="{x}" y="{y:.1f}" width="140" height="{h:.1f}" fill="{c}" stroke="{INK}" stroke-width=".6"/>'
        s+=f'<text x="{x+70}" y="{y-9:.1f}" text-anchor="middle" style="{F}" font-size="20" font-weight="700" fill="{INK}">{fmt(v,es)}</text>'
        s+=f'<text x="{x+70}" y="{yb+26}" text-anchor="middle" style="{F}" font-size="18" fill="{INK}">{lab}</text>'
    s+=f'<line x1="670" y1="{yb}" x2="1100" y2="{yb}" stroke="{INK}" stroke-width="1.5"/>'
    src=('Fuentes: cifras citadas en la crónica; véase la lista al pie. Elaboración propia.' if es else 'Sources: figures cited in the chronicle; see the list below. Own elaboration.')
    s+=foot(W,H,src)
    return s

for name,fn in (('prod',prod),('escalera',escalera),('capital',capital)):
    for es,lang in ((True,'es'),(False,'en')):
        p=OUT+f'{name}-{lang}.svg'
        open(p,'w',encoding='utf-8').write(fn(es)); print(p)

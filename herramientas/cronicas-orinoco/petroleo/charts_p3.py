# -*- coding: utf-8 -*-
# Gráficas SVG de V-06 (una por idioma). Solo cifras citadas en la crónica.
import os, html
from datetime import date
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
def T(x,y,t,size=18,anchor='middle',w=400,c=INK,it=False):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" style="{F}" font-size="{size}" font-weight="{w}" fill="{c}"{" font-style=\"italic\"" if it else ""}>{e(t)}</text>'
def wrap(t,n):
    words=t.split(); lines=[]; cur=''
    for wd in words:
        if len(cur)+len(wd)+1>n: lines.append(cur); cur=wd
        else: cur=(cur+' '+wd).strip()
    lines.append(cur); return lines

def jornada(es):
    W,H=1200,675
    s=head(W,H,('La jornada de trabajo: 1928 y 1936' if es else 'The working day: 1928 and 1936'),
      ('Máximo legal según el texto de cada ley' if es else 'Legal maximum according to the text of each law'))
    yb=520; ytop=170
    s+=T(330,148,('Horas por día' if es else 'Hours per day'),21,w=700)
    D=[(('1928 general','1928 general'),9,DG),(('1928 minas\nsubterráneas','1928 underground\nmines'),8,GOLD),(('1936 obreros\nmanuales','1936 manual\nworkers'),8,RED)]
    for i,(lab,v,c) in enumerate(D):
        h=(v/10)*(yb-ytop); x=90+i*160; y=yb-h
        s+=f'<rect x="{x}" y="{y:.1f}" width="120" height="{h:.1f}" fill="{c}" stroke="{INK}" stroke-width=".6"/>'
        s+=T(x+60,y-9,str(v),22,w=700)
        for k,l in enumerate(lab[0 if es else 1].split('\n')): s+=T(x+60,yb+26+k*20,l,16)
    s+=f'<line x1="70" y1="{yb}" x2="590" y2="{yb}" stroke="{INK}" stroke-width="1.5"/>'
    s+=T(885,148,('Horas por semana' if es else 'Hours per week'),21,w=700)
    s+=f'<defs><pattern id="h" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="8" height="8" fill="{GRID}"/><line x1="0" y1="0" x2="0" y2="8" stroke="{BG}" stroke-width="3"/></pattern></defs>'
    Wk=[(('1928','1928'),None,'url(#h)'),(('1936 obreros\nmanuales','1936 manual\nworkers'),48,RED),(('1936 comercio\ny oficinas','1936 commerce\nand offices'),44,DG)]
    for i,(lab,v,c) in enumerate(Wk):
        x=650+i*160
        if v is None:
            h=(30/50)*(yb-ytop); y=yb-h
            s+=f'<rect x="{x}" y="{y:.1f}" width="120" height="{h:.1f}" fill="{c}" stroke="{INK}" stroke-width=".6" stroke-dasharray="5 4"/>'
            for k,l in enumerate(wrap(('sin tope semanal en el texto leído' if es else 'no weekly cap in the text read'),14)): s+=T(x+60,y+34+k*20,l,15,c=INK,it=True)
        else:
            h=(v/50)*(yb-ytop); y=yb-h
            s+=f'<rect x="{x}" y="{y:.1f}" width="120" height="{h:.1f}" fill="{c}" stroke="{INK}" stroke-width=".6"/>'
            s+=T(x+60,y-9,str(v),22,w=700)
        for k,l in enumerate(lab[0 if es else 1].split('\n')): s+=T(x+60,yb+26+k*20,l,16)
    s+=f'<line x1="630" y1="{yb}" x2="1130" y2="{yb}" stroke="{INK}" stroke-width="1.5"/>'
    src=('Fuentes: Boletín 549 (EE. UU., 1931), arts. 9 y 10; anuario de la OIT 1936-37. Elaboración propia.' if es else 'Sources: Bulletin 549 (US, 1931), arts. 9 and 10; ILO Year-Book 1936–37. Own elaboration.')
    return s+foot(W,H,src)

def linea(es):
    W,H=1200,675
    s=head(W,H,('La ley que nadie retiró: 1928 a 1991' if es else 'The law nobody withdrew: 1928 to 1991'),
      ('Fechas del texto de la Ley Orgánica del Trabajo y de la OIT; una discrepancia señalada' if es else 'Dates from the Organic Labor Law text and the ILO; one discrepancy flagged'))
    x0,x1,y=80,1120,360
    X=lambda yr:x0+(yr-1928)/(1991-1928)*(x1-x0)
    s+=f'<rect x="{X(1936.54):.1f}" y="{y-16}" width="{X(1990.5)-X(1936.54):.1f}" height="32" fill="{GOLD}" opacity=".45"/>'
    s+=f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{INK}" stroke-width="2"/>'
    band=('Ley del Trabajo de 1936 en vigor: casi 55 años' if es else '1936 Labor Law in force: almost 55 years')
    s+=T(X(1960),y-34,band,19,w=700,c=DG)
    for yr in range(1930,1991,10):
        s+=f'<line x1="{X(yr):.1f}" y1="{y+16}" x2="{X(yr):.1f}" y2="{y+26}" stroke="{INK}"/>'+T(X(yr),y+46,str(yr),15,c=MUT)
    ev=[(1928.56,'23 jul 1928','Ley del Trabajo' if es else 'Labor Law',-1,DG,140),
        (1936.54,'16 jul 1936','Ley del Trabajo' if es else 'Labor Law',1,RED,140),
        (1938.92,'30 nov 1938','Primer reglamento' if es else 'First regulation',-1,DG,200),
        (1945.35,'4 may 1945','Reforma' if es else 'Amendment',1,DG,110),
        (1947.84,'3 nov 1947*','Reforma' if es else 'Amendment',-1,DG,110),
        (1966.53,'11 jul 1966','Reforma' if es else 'Amendment',1,DG,110),
        (1974.42,'4 jun 1974','Reforma' if es else 'Amendment',-1,DG,150),
        (1975.31,'25 abr y 5 may 1975' if es else '25 Apr and 5 May 1975','Reformas' if es else 'Amendments',1,DG,170),
        (1983.53,'12 jul 1983','Reforma' if es else 'Amendment',-1,DG,110),
        (1990.9,'1990-91','Ley Orgánica del Trabajo: deroga' if es else 'Organic Labor Law: repeals',1,RED,230)]
    for yr,d,lab,side,c,off in ev:
        x=X(yr); ya=y-off if side<0 else y+off-40
        ya=y-off*0.62 if side<0 else y+off*0.55+30
        s+=f'<line x1="{x:.1f}" y1="{y}" x2="{x:.1f}" y2="{ya:.1f}" stroke="{c}" stroke-width="1.5"/><circle cx="{x:.1f}" cy="{y}" r="5" fill="{c}"/>'
        anchor='end' if x>1000 else ('start' if x<140 else 'middle')
        tx=x if anchor=='middle' else (x+4 if anchor=='start' else x-4)
        dy=-24 if side<0 else 20
        s+=T(tx,ya+(dy if side<0 else 20),d,16,anchor,700,c)
        s+=T(tx,ya+(dy+19 if side<0 else 40),lab,15,anchor,400,INK)
    s+=T(W/2,H-86,('* La reforma de 1947 figura como del 13 de noviembre en un artículo universitario; damos la fecha de la Gaceta.' if es else '* The 1947 amendment appears as 13 November in a university article; we give the Gazette’s date.'),16,c=MUT,it=True)
    src=('Fuentes: artículo derogatorio de la Ley Orgánica del Trabajo (Gaceta Oficial n.º 5.152 Ext.); NATLEX/OIT; estudio sobre la jurisdicción del trabajo. Elaboración propia.' if es else 'Sources: repealing article of the Organic Labor Law (Gazette no. 5,152 Ext.); NATLEX/ILO; study on labor jurisdiction. Own elaboration.')
    return s+foot(W,H,src)

def fechas(es):
    W,H=1200,675
    s=head(W,H,('Los días de la huelga: tres cuentas posibles' if es else 'The strike days: three possible counts'),
      ('Solo la primera fila sale de un documento de la época' if es else 'Only the first row comes from a document of the period'))
    d0=date(1936,12,8); span=(date(1937,1,30)-d0).days
    x0,x1=130,1110
    X=lambda dt:x0+(dt-d0).days/span*(x1-x0)
    ya=170; yb=540
    for dt,lab in ((date(1936,12,10),'10 dic'),(date(1936,12,20),'20 dic'),(date(1936,12,31),'31 dic'),(date(1937,1,10),'10 ene'),(date(1937,1,20),'20 ene'),(date(1937,1,30),'30 ene')):
        if not es: lab=lab.replace('dic','Dec').replace('ene','Jan')
        s+=f'<line x1="{X(dt):.1f}" y1="{ya}" x2="{X(dt):.1f}" y2="{yb}" stroke="{GRID}"/>'+T(X(dt),yb+26,lab,15,c=MUT)
    rows=[((1936,12,14),(1937,1,25),'42 / 43',RED,('Ingenieros de minas y petróleo (1936 y 1937)','Mining and petroleum engineers (1936 and 1937)')),
          ((1936,12,11),(1937,1,22),'42 / 43',GOLD,('Pares de fechas de páginas de opinión','Date pairs from opinion pages')),
          ((1936,12,11),(1937,1,26),'46 / 47',GOLD,('Cuenta que coincide con la de un medio de opinión','Count that matches an opinion outlet’s'))]
    for i,(a,b,n,c,lab) in enumerate(rows):
        y=205+i*105; da=date(*a); db=date(*b)
        s+=T(x0,y-14,lab[0 if es else 1],17,'start',700,INK)
        s+=f'<rect x="{X(da):.1f}" y="{y}" width="{X(db)-X(da):.1f}" height="38" fill="{c}" stroke="{INK}" stroke-width=".8"/>'
        s+=T(X(da)-6,y+25,f'{da.day} '+('dic' if es else 'Dec'),16,'end',700)
        s+=T(X(db)+6,y+25,f'{db.day} '+('ene' if es else 'Jan'),16,'start',700)
        s+=T((X(da)+X(db))/2,y+26,n+(' días' if es else ' days'),19,w=700,c=BG)
    s+=T(W/2,yb+58,('Primera cifra: por diferencia de fechas. Segunda: contando ambos extremos.' if es else 'First figure: by date difference. Second: counting both ends.'),16,c=MUT,it=True)
    src=('Fuentes: AIME (1937); Journal of World-Systems Research (2024); páginas de opinión señaladas en el texto. Elaboración propia.' if es else 'Sources: AIME (1937); Journal of World-Systems Research (2024); opinion pages flagged in the text. Own elaboration.')
    return s+foot(W,H,src)

def barriles(es):
    W,H=1200,675
    s=head(W,H,('Barriles perdidos en la huelga, según los ingenieros' if es else 'Barrels lost in the strike, according to the engineers'),
      ('Total aproximado: unos 10 millones' if es else 'Approximate total: about 10 million'))
    x0,x1,y=110,1090,230; tot=10.0
    w1=(5.75/tot)*(x1-x0); w2=(x1-x0)-w1
    s+=f'<rect x="{x0}" y="{y}" width="{w1:.1f}" height="110" fill="{RED}" stroke="{INK}" stroke-width=".8"/>'
    s+=f'<rect x="{x0+w1:.1f}" y="{y}" width="{w2:.1f}" height="110" fill="{GOLD}" stroke="{INK}" stroke-width=".8"/>'
    s+=T(x0+w1/2,y+52,'5,75' if es else '5.75',44,w=700,c=BG)+T(x0+w1/2,y+88,('millones en 1936' if es else 'million in 1936'),20,c=BG)
    s+=T(x0+w1+w2/2,y+52,'≈ 4,25' if es else '≈ 4.25',44,w=700,c=INK)+T(x0+w1+w2/2,y+88,('millones: el resto, en 1937' if es else 'million: the rest, in 1937'),20,c=INK)
    s+=f'<line x1="{x0}" y1="{y+140}" x2="{x1}" y2="{y+140}" stroke="{INK}" stroke-width="1.5"/>'
    s+=T(x0,y+170,'0',16,'start',c=MUT)+T(x1,y+170,('≈ 10 millones' if es else '≈ 10 million'),16,'end',c=MUT)
    for k,l in enumerate(wrap(('El resto se obtiene restando de los unos diez millones que dan los ingenieros; es una cifra aproximada. En lo que leímos de estas fuentes no hay datos sobre obreros muertos o heridos.' if es else 'The rest is obtained by subtracting from the roughly ten million the engineers give; it is an approximate figure. In what we read of these sources there is no data on workers killed or wounded.'),95)):
        s+=T(W/2,y+230+k*24,l,18,c=MUT,it=True)
    src=('Fuente: AIME, balance de la industria venezolana de 1937 (unos 10.000.000 de barriles; 5.750.000 en 1936). Elaboración propia.' if es else 'Source: AIME, review of the Venezuelan industry for 1937 (about 10,000,000 barrels; 5,750,000 in 1936). Own elaboration.')
    return s+foot(W,H,src)

for name,fn in (('jornada',jornada),('linea-ley',linea),('fechas',fechas),('barriles',barriles)):
    for es,lang in ((True,'es'),(False,'en')):
        p=OUT+f'{name}-{lang}.svg'
        open(p,'w',encoding='utf-8').write(fn(es)); print(p)

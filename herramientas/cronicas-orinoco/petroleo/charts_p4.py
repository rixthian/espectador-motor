# -*- coding: utf-8 -*-
# Gráficas SVG de V-07 (una por idioma). Solo cifras citadas en la crónica.
import os, html, sys
from datetime import date
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from charts_p3 import BG,INK,GOLD,DG,RED,GRID,MUT,F,e,head,foot,T,wrap
OUT='/home/claude/work/motor-aa/imagenes/petroleo/'

def votos46(es):
    W,H=1200,675
    s=head(W,H,('La Constituyente de 1946: dos cuentas' if es else 'The Constituent Assembly of 1946: two counts'),
      ('Porcentaje de votos por partido, el 27 de octubre de 1946' if es else 'Share of votes by party, 27 October 1946'))
    x0=260; xmax=900; top=150; rh=82
    sc=lambda v:(v/80)*(xmax-x0)
    for g in (0,20,40,60,80):
        x=x0+sc(g)
        s+=f'<line x1="{x:.1f}" y1="{top-10}" x2="{x:.1f}" y2="{top+4*rh}" stroke="{GRID}"/>'+T(x,top+4*rh+22,f'{g} %',15,c=MUT)
    P=[('AD',78.43,77.40,137),('COPEI',10.09,13.5,19),('URD',3.55,5.04,2),('PCV',3.63,3.62,2)]
    for i,(n,a,b,seats) in enumerate(P):
        y=top+i*rh
        s+=T(x0-16,y+40,n,26,'end',700)
        s+=f'<rect x="{x0}" y="{y}" width="{sc(a):.1f}" height="28" fill="{DG}" stroke="{INK}" stroke-width=".6"/>'
        s+=f'<rect x="{x0}" y="{y+32}" width="{sc(b):.1f}" height="28" fill="{RED}" stroke="{INK}" stroke-width=".6"/>'
        fa=(f'{a:.2f}' if a<10 else f'{a:.2f}'); fb=(f'{b:.2f}' if b!=13.5 else '13.5')
        if es: fa=fa.replace('.',','); fb=fb.replace('.',',')
        s+=T(x0+sc(a)+8,y+21,fa,17,'start',700)
        s+=T(x0+sc(b)+8,y+53,fb,17,'start',700)
        s+=T(1085,y+40,(f'{seats} bancas' if es else f'{seats} seats'),19,'end',700,c=DG)
    s+=f'<rect x="{x0}" y="{top+4*rh+48}" width="22" height="14" fill="{DG}"/>'+T(x0+30,top+4*rh+60,('Nohlen, tablas citadas de segunda mano' if es else 'Nohlen, tables cited second-hand'),16,'start')
    s+=f'<rect x="{x0+380}" y="{top+4*rh+48}" width="22" height="14" fill="{RED}"/>'+T(x0+410,top+4*rh+60,('López Maya, archivos del Consejo Supremo Electoral' if es else 'López Maya, Supreme Electoral Council archives'),16,'start')
    src=('Las bancas coinciden en las fuentes (137, 19, 2 y 2 de 160). Los porcentajes no. Elaboración propia.' if es else 'Seats agree across sources (137, 19, 2 and 2 of 160). Percentages do not. Own elaboration.')
    return s+foot(W,H,src)

def presid47(es):
    W,H=1200,675
    s=head(W,H,('La elección presidencial del 14 de diciembre de 1947' if es else 'The presidential election of 14 December 1947'),
      ('Votos y porcentaje de cada candidato' if es else 'Votes and share for each candidate'))
    C=[(('Rómulo Gallegos','Acción Democrática'),871752,'74,35',DG),(('Rafael Caldera','COPEI'),262204,'22,36',GOLD),(('Gustavo Machado','Partido Comunista' if es else 'Communist Party'),38587,'3,29',RED)]
    yb=500; ytop=170; mx=900000
    for i,(lab,v,pc,c) in enumerate(C):
        x=170+i*290; h=(v/mx)*(yb-ytop); y=yb-h
        s+=f'<rect x="{x}" y="{y:.1f}" width="200" height="{h:.1f}" fill="{c}" stroke="{INK}" stroke-width=".7"/>'
        num=f'{v:,}'.replace(',','.' if es else ',')
        s+=T(x+100,y-34,num,26,w=700)
        s+=T(x+100,y-10,(pc if es else pc.replace(',','.'))+' %',20,c=MUT)
        s+=T(x+100,yb+30,lab[0],20,w=700)
        s+=T(x+100,yb+54,lab[1],16,c=MUT)
    s+=f'<line x1="140" y1="{yb}" x2="1060" y2="{yb}" stroke="{INK}" stroke-width="1.5"/>'
    nota=('Un periódico regional da para Machado 36.514 votos; la Gaceta Oficial 22.507 sería la puerta para cerrar la cifra.' if es else 'A regional newspaper gives Machado 36,514 votes; Official Gazette 22,507 would be the door to close the figure.')
    s+=T(W/2,H-96,nota,16,c=MUT,it=True)
    src=('Fuente: tabla de Nohlen a partir del Consejo Supremo Electoral, vista de segunda mano; un periódico regional. Elaboración propia.' if es else 'Source: Nohlen’s table drawn from the Supreme Electoral Council, seen second-hand; a regional newspaper. Own elaboration.')
    return s+foot(W,H,src)

def trienio(es):
    W,H=1200,675
    s=head(W,H,('Entre dos golpes: octubre de 1945 a noviembre de 1948' if es else 'Between two coups: October 1945 to November 1948'),
      ('Las fechas que usa esta crónica' if es else 'The dates this chronicle uses'))
    x0,x1,y=90,1110,360
    d0=date(1945,10,1); d1=date(1948,12,15); span=(d1-d0).days
    X=lambda d:x0+(d-d0).days/span*(x1-x0)
    s+=f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{INK}" stroke-width="2"/>'
    for yr,mo in ((1946,1),(1947,1),(1948,1)):
        x=X(date(yr,mo,1)); s+=f'<line x1="{x:.1f}" y1="{y-10}" x2="{x:.1f}" y2="{y+10}" stroke="{INK}"/>'+T(x,y+30,str(yr),15,c=MUT)
    ev=[(date(1945,10,18),'18 oct 1945','Golpe y Junta' if es else 'Coup and Junta',-1,RED,110),
        (date(1945,11,17),'17 nov 1945','Comisión de juristas' if es else 'Commission of jurists',1,DG,90),
        (date(1946,3,15),'15 mar 1946','Estatuto Electoral' if es else 'Electoral Statute',-1,DG,170),
        (date(1946,10,27),'27 oct 1946','Constituyente' if es else 'Constituent Assembly',1,DG,130),
        (date(1947,7,5),'5 jul 1947','Constitución' if es else 'Constitution',-1,DG,110),
        (date(1947,12,14),'14 dic 1947','Elige a Gallegos' if es else 'Gallegos elected',1,DG,100),
        (date(1948,2,15),'15 feb 1948','Toma de posesión' if es else 'Inauguration',-1,DG,160)]
    for d,dt,lab,side,c,off in ev:
        if not es:
            for a_,b_ in (('oct','Oct'),('nov','Nov'),('mar','Mar'),('jul','Jul'),('dic','Dec'),('feb','Feb')): dt=dt.replace(a_,b_)
        x=X(d); ya=y-off if side<0 else y+off
        s+=f'<line x1="{x:.1f}" y1="{y}" x2="{x:.1f}" y2="{ya}" stroke="{c}" stroke-width="1.5"/><circle cx="{x:.1f}" cy="{y}" r="5" fill="{c}"/>'
        dy=-22 if side<0 else 22
        s+=T(x,ya+dy,dt,16,w=700,c=c)+T(x,ya+dy+(-20 if side<0 else 20),lab,15)
    for d in (date(1948,11,12),date(1948,11,17),date(1948,11,23),date(1948,11,24)):
        x=X(d); s+=f'<line x1="{x:.1f}" y1="{y-14}" x2="{x:.1f}" y2="{y+14}" stroke="{RED}" stroke-width="2.5"/>'
    xe=X(date(1948,11,24))
    s+=f'<line x1="{xe:.1f}" y1="{y-14}" x2="{xe:.1f}" y2="{y-150}" stroke="{RED}" stroke-width="1.5"/>'
    L=(['Noviembre de 1948','12: «mitad y mitad»','17: exigencias del Ejército','23: telegrama de las 4 a. m.','24: golpe'] if es else ['November 1948','12: “fifty-fifty”','17: the Army’s demands','23: the 4 a.m. telegram','24: coup'])
    for k,l in enumerate(L): s+=T(xe-8,y-150+k*22,l,16,'end',700 if k in (0,4) else 400,c=RED if k in (0,4) else INK)
    src=('Fuentes: decretos y documentos citados en el texto; telegramas del Departamento de Estado (1945 y 1948). Elaboración propia.' if es else 'Sources: decrees and documents cited in the text; State Department telegrams (1945 and 1948). Own elaboration.')
    return s+foot(W,H,src)

def dudas(es):
    W,H=1200,675
    s=head(W,H,('Lo que no cuadra' if es else 'What does not add up'),
      ('Ocho datos en los que las fuentes no coinciden' if es else 'Eight points on which the sources disagree'))
    cols=[50,330,700]; wid=[34,46,52]
    hd=(['Dato','Una versión','Otra versión'] if es else ['Point','One version','Another version'])
    y=130
    s+=f'<rect x="40" y="{y-22}" width="{W-80}" height="32" fill="#efe5c4" stroke="{GRID}"/>'
    for c,h in zip(cols,hd): s+=T(c,y,h,17,'start',700,DG)
    R_es=[('Fundación de AD','«Durante el trienio» (libro guía)','13 de septiembre de 1941'),
          ('Congreso sindical de 1947','«Tercero» (libro guía)','«II Congreso» (artículo)'),
          ('Disolución de la CTV','1949, por huelga o golpe (libro)','1950 en más de una fuente; decreto no hallado'),
          ('Votos de AD en 1946','78,43 % (tablas de Nohlen)','77,40 % (López Maya, archivos)'),
          ('Votos de Machado, 1947','38.587 (tabla de Nohlen)','36.514 (periódico regional)'),
          ('Huelga general, nov. 1948','Fracasó en menos de 24 horas (circular)','Nunca se convocó (Rodríguez, 1999)'),
          ('Séptimo miembro de la Junta','Luis Beltrán Prieto (telegrama, 1945)','Valmore Rodríguez (pie de foto)'),
          ('Medida «mitad y mitad»','1949 (libro guía)','12 de noviembre de 1948')]
    R_en=[('Founding of AD','“During the trienio” (guide book)','13 September 1941'),
          ('1947 union congress','“Third” (guide book)','“II Congreso” (article)'),
          ('Dissolution of the CTV','1949, by strike or coup (book)','1950 in more than one source; decree not found'),
          ('AD votes in 1946','78.43% (Nohlen tables)','77.40% (López Maya, archives)'),
          ('Machado’s votes, 1947','38,587 (Nohlen table)','36,514 (regional newspaper)'),
          ('General strike, Nov. 1948','Fizzled in under 24 hours (circular)','Never called (Rodríguez, 1999)'),
          ('Seventh member of the Junta','Luis Beltrán Prieto (telegram, 1945)','Valmore Rodríguez (photo caption)'),
          ('“Fifty-fifty” measure','1949 (guide book)','12 November 1948')]
    R=R_es if es else R_en
    y=y+36
    for i,row in enumerate(R):
        if i%2==0: s+=f'<rect x="40" y="{y-20}" width="{W-80}" height="52" fill="#f6eed2"/>'
        for c,w,t,bold in zip(cols,wid,row,(True,False,False)):
            for k,l in enumerate(wrap(t,w)[:2]): s+=T(c,y+k*19,l,15.5,'start',700 if bold else 400)
        y+=52
    src=('Fuentes: las citadas en cada parte de la crónica. No damos por buena ninguna versión sin su documento. Elaboración propia.' if es else 'Sources: those cited in each part of the chronicle. We take no version as settled without its document. Own elaboration.')
    return s+foot(W,H,src)

if __name__=='__main__':
    for name,fn in (('votos46',votos46),('presid47',presid47),('trienio',trienio),('dudas',dudas)):
        for es,lang in ((True,'es'),(False,'en')):
            p=OUT+f'{name}-{lang}.svg'
            open(p,'w',encoding='utf-8').write(fn(es)); print(p)

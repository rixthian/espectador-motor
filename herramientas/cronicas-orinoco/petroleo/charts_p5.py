# -*- coding: utf-8 -*-
# Gráficas SVG de V-08 (una por idioma). Solo cifras citadas en la crónica.
import os, sys
from datetime import date
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from charts_p3 import BG,INK,GOLD,DG,RED,GRID,MUT,F,e,head,foot,T,wrap
OUT='/home/claude/work/motor-aa/imagenes/petroleo/'

def meses58(es):
    W,H=1200,675
    s=head(W,H,('Nueve meses y ocho días: 1958' if es else 'Nine months and eight days: 1958'),
      ('Las fechas que usa esta crónica, del plebiscito a la toma de posesión' if es else 'The dates this chronicle uses, from the plebiscite to the inauguration'))
    x0,x1,y=90,1110,370
    d0=date(1957,12,1); d1=date(1959,2,28); span=(d1-d0).days
    X=lambda d:x0+(d-d0).days/span*(x1-x0)
    s+=f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{INK}" stroke-width="2"/>'
    for yr,mo,lab in ((1958,1,'1958'),(1959,1,'1959')):
        x=X(date(yr,mo,1)); s+=f'<line x1="{x:.1f}" y1="{y-10}" x2="{x:.1f}" y2="{y+10}" stroke="{INK}" stroke-width="2"/>'+T(x,y-16,lab,16,w=700,c=MUT)
    # franja entre la caída y la firma
    xa=X(date(1958,1,23)); xb=X(date(1958,10,31))
    s+=f'<rect x="{xa:.1f}" y="{y-5}" width="{xb-xa:.1f}" height="10" fill="{RED}" opacity=".75"/>'
    s+=T((xa+xb)/2,y+24,('9 meses y 8 días' if es else '9 months and 8 days'),16,w=700,c=RED)
    M={'ene':'Jan','ago':'Aug','sep':'Sep','oct':'Oct','nov':'Nov','dic':'Dec','feb':'Feb','jul':'Jul'}
    ev=[(date(1957,12,15),'15 dic 1957','Plebiscito','Plebiscite',-1,1,DG),
        (date(1958,1,1),'1-2 ene','Alzamiento fallido','Failed uprising',1,1,DG),
        (date(1958,1,23),'21-23 ene','Huelga y caída','Strike and fall',-1,2,RED),
        (date(1958,7,23),'23-24 jul','Crisis Castro León','Castro León crisis',1,1,DG),
        (date(1958,8,24),'24 ago','Sale Pérez Morales','Pérez Morales removed',-1,2,DG),
        (date(1958,9,7),'7 sep','Alzamiento abortado','Aborted uprising',1,2,DG),
        (date(1958,10,18),'18 y 21 oct','Candidatura\nde Larrazábal','Larrazábal’s\ncandidacy',-1,1,DG),
        (date(1958,10,31),'31 oct','Pacto de Punto Fijo','Pact of Punto Fijo',-1,3,RED),
        (date(1958,11,14),'14 nov','Sale Larrazábal','Larrazábal leaves',1,2,DG),
        (date(1958,12,7),'7 dic','Elecciones','Elections',-1,2,DG),
        (date(1958,12,19),'19 dic','Decreto del impuesto','Tax decree',1,1,DG),
        (date(1959,2,13),'13 feb 1959','Toma de posesión','Inauguration',1,2,DG)]
    for d,dt,l_es,l_en,side,lvl,c in ev:
        if not es:
            for a_,b_ in M.items(): dt=dt.replace(a_,b_)
            dt=dt.replace(' y ',' and ')
        lab=l_es if es else l_en
        x=X(d); off=62*lvl; ya=y-off if side<0 else y+off+8
        s+=f'<line x1="{x:.1f}" y1="{y}" x2="{x:.1f}" y2="{ya}" stroke="{c}" stroke-width="1.5"/><circle cx="{x:.1f}" cy="{y}" r="5" fill="{c}"/>'
        lines=lab.split('\n'); an='end' if 'Larraz' in lab and 'Sale' not in lab and 'leaves' not in lab else 'middle'
        xt=x-6 if an=='end' else x
        dy=-24 if side<0 else 26
        s+=T(xt,ya+dy,dt,16,an,700,c)
        for k,l in enumerate(reversed(lines) if side<0 else lines):
            s+=T(xt,ya+dy+(-19 if side<0 else 19)*(k+1),l,15,an)
    src=('Fuentes: documentos citados en el texto (memorando de Rubottom, estimación de septiembre, Pacto, Boletín de la Academia de la Historia, Time). Elaboración propia.' if es else 'Sources: documents cited in the text (Rubottom memorandum, September estimate, Pact, Bulletin of the Academy of History, Time). Own elaboration.')
    return s+foot(W,H,src)

def votos58(es):
    W,H=1200,675
    s=head(W,H,('La elección del 7 de diciembre de 1958' if es else 'The election of 7 December 1958'),
      ('Votos y porcentaje de los votos válidos' if es else 'Votes and share of valid votes'))
    C=[(('Rómulo Betancourt','Acción Democrática'),1284092,'49,18',DG),(('Wolfgang Larrazábal','URD, PCV y otros' if es else 'URD, PCV and others'),903479,'34,61',RED),(('Rafael Caldera','COPEI'),423262,'16,21',GOLD)]
    yb=480; ytop=170; mx=1400000
    for i,(lab,v,pc,c) in enumerate(C):
        x=170+i*290; h=(v/mx)*(yb-ytop); y=yb-h
        s+=f'<rect x="{x}" y="{y:.1f}" width="200" height="{h:.1f}" fill="{c}" stroke="{INK}" stroke-width=".7"/>'
        num=f'{v:,}'.replace(',','.' if es else ',')
        s+=T(x+100,y-34,num,26,w=700)
        s+=T(x+100,y-10,(pc if es else pc.replace(',','.'))+' %',20,c=MUT)
        s+=T(x+100,yb+30,lab[0],20,w=700)
        s+=T(x+100,yb+54,lab[1],16,c=MUT)
    s+=f'<line x1="140" y1="{yb}" x2="1060" y2="{yb}" stroke="{INK}" stroke-width="1.5"/>'
    n1=('Inscritos: 2.913.801. Participación: 93,42 %. Nulos: 111.220 en una tabla y 104.732 en otra.' if es else 'Registered: 2,913,801. Turnout: 93.42%. Null votes: 111,220 in one table and 104,732 in another.')
    n2=('Con 111.220 nulos la participación sale en 93,42 %; con 104.732, en 93,2 %.' if es else 'With 111,220 null votes turnout comes out at 93.42%; with 104,732, at 93.2%.')
    s+=T(W/2,H-110,n1,16,c=MUT,it=True)+T(W/2,H-88,n2,16,c=MUT,it=True)
    src=('Fuente: tablas secundarias que citan a Nohlen; los porcentajes los comprobamos con la suma de los tres candidatos (2.610.833). Elaboración propia.' if es else 'Source: secondary tables citing Nohlen; we checked the percentages against the sum of the three candidates (2,610,833). Own elaboration.')
    return s+foot(W,H,src)

def reparto58(es):
    W,H=1200,675
    s=head(W,H,('Lo que cambió el decreto de diciembre de 1958' if es else 'What the December 1958 decree changed'),
      ('Impuesto sobre la renta y parte del Estado en las ganancias petroleras' if es else 'Income tax and the State’s share of oil profits'))
    s+=T(300,148,('Tasas del impuesto (porcentaje)' if es else 'Tax rates (percent)'),21,w=700)
    yb=500; ytop=190
    D=[(('Tasa más baja','Lowest rate'),1.5,2,'2'),(('Tasa más alta','Highest rate'),26,45,'45')]
    for i,(lab,a,b,_) in enumerate(D):
        x=100+i*250
        for j,(v,c) in enumerate(((a,GOLD),(b,RED))):
            h=(v/50)*(yb-ytop); y=yb-h; xx=x+j*100
            s+=f'<rect x="{xx}" y="{y:.1f}" width="90" height="{h:.1f}" fill="{c}" stroke="{INK}" stroke-width=".6"/>'
            vv=(str(v).replace('.',',') if es else str(v))
            s+=T(xx+45,y-9,vv+' %',20,w=700)
        s+=T(x+95,yb+28,lab[0 if es else 1],17,w=700)
    s+=f'<line x1="80" y1="{yb}" x2="580" y2="{yb}" stroke="{INK}" stroke-width="1.5"/>'
    s+=f'<rect x="100" y="{yb+48}" width="22" height="14" fill="{GOLD}"/>'+T(130,yb+60,('Antes' if es else 'Before'),16,'start')
    s+=f'<rect x="220" y="{yb+48}" width="22" height="14" fill="{RED}"/>'+T(250,yb+60,('Después (efecto 20 dic 1958)' if es else 'After (effective 20 Dec 1958)'),16,'start')
    s+=T(880,148,('Parte del Estado, % del ingreso' if es else 'State’s share, % of income'),21,w=700)
    B=[(('1957\npagado','1957\npaid'),51,DG),(('1957 con\nla nueva tasa','1957 with\nthe new rate'),66,RED),(('1958\npronóstico','1958\nforecast'),60,RED),(('Creole,\nestimación','Creole,\nestimate'),65,GOLD)]
    for i,(lab,v,c) in enumerate(B):
        x=660+i*120; h=(v/70)*(yb-ytop); y=yb-h
        s+=f'<rect x="{x}" y="{y:.1f}" width="90" height="{h:.1f}" fill="{c}" stroke="{INK}" stroke-width=".6"/>'
        s+=T(x+45,y-9,f'{v} %',20,w=700)
        for k,l in enumerate(lab[0 if es else 1].split('\n')): s+=T(x+45,yb+26+k*19,l,15.5)
    s+=f'<line x1="640" y1="{yb}" x2="1140" y2="{yb}" stroke="{INK}" stroke-width="1.5"/>'
    s+=T(890,yb+78,('Cálculos de Mayobre y de la Creole (memorando del 24 dic.)' if es else 'Calculations by Mayobre and Creole (memo of 24 Dec.)'),15,c=MUT,it=True)
    src=('Fuente: FRUS 1958-1960, vol. V, suplemento en microficha, memorando del 24 de diciembre de 1958 e instrucción del 19 de enero de 1959. Elaboración propia.' if es else 'Source: FRUS 1958–1960, vol. V, microfiche supplement, memorandum of 24 December 1958 and instruction of 19 January 1959. Own elaboration.')
    return s+foot(W,H,src)

def dudas58(es):
    W,H=1200,675
    s=head(W,H,('Lo que no cuadra' if es else 'What does not add up'),
      ('Ocho datos en los que las fuentes no coinciden' if es else 'Eight points on which the sources disagree'))
    cols=[50,330,700]; wid=[34,46,52]
    hd=(['Dato','Una versión','Otra versión'] if es else ['Point','One version','Another version'])
    y=130
    s+=f'<rect x="40" y="{y-22}" width="{W-80}" height="32" fill="#efe5c4" stroke="{GRID}"/>'
    for c,h in zip(cols,hd): s+=T(c,y,h,17,'start',700,DG)
    R_es=[('Fecha del Pacto','18 de octubre (texto de un profesor)','31 de octubre de 1958 (el documento)'),
          ('Fecha del plebiscito','2 de dic., 15 de nov. o 1 de nov.','15 de diciembre de 1957'),
          ('Firmantes del Pacto','Incluye a Larrazábal (enciclopedia en línea)','Nueve delegados de AD, COPEI y URD (documento)'),
          ('La Junta Patriótica','«Liderada por AD» (artículo de opinión)','Presidida por Ojeda, de URD (fuentes secundarias)'),
          ('Salida de Larrazábal','21 de octubre (testigo: anuncio y renuncia)','14 de noviembre (fuentes secundarias)'),
          ('Crisis de julio','Sin plan golpista formal (el ministro testigo)','Pidió apoyo para un golpe (estimación de EE. UU.)'),
          ('Votos nulos, 7 de dic.','111.220 (cuadra con 93,42 %)','104.732 (daría 93,2 %)'),
          ('Los intentos de 1958','Frenados por huelgas (libro guía)','El Ejército sofocó el del 7 de sep. (NIE)')]
    R_en=[('Date of the Pact','18 October (a professor’s text)','31 October 1958 (the document)'),
          ('Date of the plebiscite','2 Dec., 15 Nov. or 1 Nov.','15 December 1957'),
          ('Signatories of the Pact','Includes Larrazábal (online encyclopedia)','Nine delegates of AD, COPEI and URD (document)'),
          ('The Junta Patriótica','“Led by AD” (opinion article)','Presided by Ojeda, of URD (secondary sources)'),
          ('Larrazábal’s exit','21 October (witness: announcement and resignation)','14 November (secondary sources)'),
          ('The July crisis','No formal coup plan (the witness minister)','Sought support for a coup (US estimate)'),
          ('Null votes, 7 Dec.','111,220 (fits 93.42%)','104,732 (would give 93.2%)'),
          ('The attempts of 1958','Halted by strikes (guide book)','The Army suppressed that of 7 Sep. (NIE)')]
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
    for name,fn in (('meses58',meses58),('votos58',votos58),('reparto58',reparto58),('dudas58',dudas58)):
        for es,lang in ((True,'es'),(False,'en')):
            p=OUT+f'{name}-{lang}.svg'
            open(p,'w',encoding='utf-8').write(fn(es)); print(p)

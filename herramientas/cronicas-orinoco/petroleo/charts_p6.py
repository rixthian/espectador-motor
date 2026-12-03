# -*- coding: utf-8 -*-
# Gráficas SVG de V-04 (una por idioma). Solo cifras citadas en la crónica.
import os, sys
from datetime import date
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from charts_p3 import BG,INK,GOLD,DG,RED,GRID,MUT,F,e,head,foot,T,wrap
OUT='/home/claude/work/motor-aa/imagenes/petroleo/'

def ley76(es):
    W,H=1200,675
    s=head(W,H,('Qué dice la ley y qué no' if es else 'What the law says and what it does not'),
      ('Ley que reserva al Estado la industria y el comercio de los hidrocarburos, 29 de agosto de 1975' if es else 'Law that reserves to the State the industry and trade of hydrocarbons, 29 August 1975'))
    cols=[50,200,700]; wid=[14,46,36]
    hd=(['Artículo','Qué dice el texto','Qué no dice, o matiz'] if es else ['Article','What the text says','What it does not say, or nuance'])
    y=128
    s+=f'<rect x="40" y="{y-22}" width="{W-80}" height="32" fill="#efe5c4" stroke="{GRID}"/>'
    for c,h in zip(cols,hd): s+=T(c,y,h,19,'start',700,DG)
    R_es=[('Título','Reserva al Estado la industria y el comercio de los hidrocarburos','No usa la palabra «nacionalización»'),
          ('Art. 1','Reserva la industria y extingue las concesiones al 31-dic-1975','No cambia la propiedad del subsuelo: ya era de la Nación'),
          ('Art. 5','Operación directa o convenios; «en casos especiales», asociación con control del Estado y venia de las Cámaras','No excluye toda asociación, lo que pedía Pérez Alfonzo'),
          ('Arts. 6 y 24','La palabra «nacionalización» está en el art. 6 (base Cuarta); «nacionalizada», en el 24','SIC (1976) dijo que la palabra no aparecía'),
          ('Art. 15','Indemnización sin pasar del valor neto contable','No mide reservas ni la inversión que declaraban las compañías'),
          ('Art. 16','Pago hasta en 10 años o con títulos de deuda al 6 % como máximo','Pago real: bonos a 5 años al 6 % (Bureau of Mines, 1975)'),
          ('Art. 19','Fondo de garantía del 10 % de la inversión bruta','En mayo de 1979 tenía unos US$560 M en bonos (Senado, 1980)'),
          ('Art. 28','Deroga la Ley de Hidrocarburos de 1943 y la de Bienes Afectos a Reversión','Las concesiones de 1943 empezaban a vencer en 1983')]
    R_en=[('Title','Reserves to the State the industry and trade of hydrocarbons','Does not use the word “nationalization”'),
          ('Art. 1','Reserves the industry and extinguishes the concessions on 31 Dec 1975','Does not change ownership of the subsoil: it was already the Nation’s'),
          ('Art. 5','Direct operation or agreements; “in special cases,” association with State control and consent of the Chambers','Does not exclude all association, which Pérez Alfonzo wanted'),
          ('Arts. 6 and 24','The word “nationalization” is in art. 6 (base Fourth); “nationalized,” in art. 24','SIC (1976) said the word did not appear'),
          ('Art. 15','Compensation not to exceed net book value','Does not measure reserves or the investment the companies declared'),
          ('Art. 16','Payment over up to 10 years or with debt securities at 6% at most','Actual payment: 5-year bonds at 6% (Bureau of Mines, 1975)'),
          ('Art. 19','Guarantee fund of 10% of gross investment','In May 1979 it held some US$560 M in bonds (Senate, 1980)'),
          ('Art. 28','Repeals the Hydrocarbons Law of 1943 and the Law on Goods Subject to Reversion','The 1943 concessions began to expire in 1983')]
    R=R_es if es else R_en
    y=y+38
    for i,row in enumerate(R):
        if i%2==0: s+=f'<rect x="40" y="{y-22}" width="{W-80}" height="58" fill="#f6eed2"/>'
        for c,w,t,bold in zip(cols,wid,row,(True,False,False)):
            for k,l in enumerate(wrap(t,w+ (8 if c==700 else 12 if c==200 else 0))[:2]): s+=T(c,y+k*21,l,17,'start',700 if bold else 400)
        y+=58
    src=('Fuente: texto de la ley (Justia, copia de la Gaceta Extraordinaria n.º 1.769). Las dos últimas columnas combinan otras fuentes, citadas en el texto. Elaboración propia.' if es else 'Source: text of the law (Justia, copy of Extraordinary Gazette No. 1,769). The last column combines other sources, cited in the text. Our own work.')
    return s+foot(W,H,src)

def pago76(es):
    W,H=1200,675
    s=head(W,H,('El precio: del 13 de octubre al 16 de diciembre de 1975' if es else 'The price: 13 October to 16 December 1975'),
      ('Calendario de la oferta y cifras de la compensación según cada fuente' if es else 'Calendar of the offer and compensation figures according to each source'))
    x0,x1,y=80,1120,262
    d0=date(1975,8,25); d1=date(1976,1,5); span=(d1-d0).days
    X=lambda d:x0+(d-d0).days/span*(x1-x0)
    s+=f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{INK}" stroke-width="2"/>'
    ev=[(date(1975,8,29),'29 ago','Ley (Gaceta 1.769)','Law (Gazette 1,769)',-1,1,DG),
        (date(1975,10,13),'13 oct','Oferta formal','Formal offer',-1,2,RED),
        (date(1975,10,19),'19 oct','Gestión de EE. UU.','US approach',1,1,DG),
        (date(1975,10,28),'28 oct','Aceptan casi todas','Almost all accept',-1,1,DG),
        (date(1975,11,19),'19 nov','≈ US$1.030 M','≈ US$1,030 M',1,1,DG),
        (date(1975,12,16),'16 dic','Congreso aprueba','Congress approves',-1,1,DG),
        (date(1975,12,31),'31 dic','Fin de concesiones','Concessions end',1,2,RED)]
    M={'ago':'Aug','oct':'Oct','nov':'Nov','dic':'Dec'}
    for d,dt,l_es,l_en,side,lvl,c in ev:
        if not es:
            for a_,b_ in M.items(): dt=dt.replace(a_,b_)
        lab=l_es if es else l_en
        x=X(d); off=24+26*lvl; ya=y-off if side<0 else y+off
        s+=f'<line x1="{x:.1f}" y1="{y}" x2="{x:.1f}" y2="{ya}" stroke="{c}" stroke-width="1.5"/><circle cx="{x:.1f}" cy="{y}" r="5" fill="{c}"/>'
        dy=-24 if side<0 else 40
        an='start' if lab.startswith(('Ley','Law')) else 'middle'
        s+=T(x,ya+(-26 if side<0 else 22),dt,17,an,700,c)+T(x,ya+(-6 if side<0 else 42),lab,16,an)
    # plazos
    xa,xb=X(date(1975,8,29)),X(date(1975,10,13))
    s+=f'<rect x="{xa:.1f}" y="{y-4}" width="{xb-xa:.1f}" height="8" fill="{GOLD}" opacity=".8"/>'
    s+=T((xa+xb)/2+30,y+22,('45 días (ley)' if es else '45 days (law)'),15,w=700,c=DG)
    xc=X(date(1975,10,28))
    s+=f'<rect x="{xb:.1f}" y="{y-4}" width="{xc-xb:.1f}" height="8" fill="{RED}" opacity=".75"/>'
    s+=T(xb+22,y-12,('15 días (telegrama)' if es else '15 days (telegram)'),14,'start',700,RED)
    # barras
    by=410
    s+=T(W/2,by-22,('Total de la compensación, millones de dólares' if es else 'Total compensation, million dollars'),20,w=700)
    D=[(('Pratt','Pratt'),1000,'≈ 1.000' if es else '≈ 1,000',DG),
       (('Bureau of Mines 1975','Bureau of Mines 1975'),1010,'1.010 + 22,7' if es else '1,010 + 22.7',GOLD),
       (('Bureau of Mines 1976','Bureau of Mines 1976'),1020,'1.020' if es else '1,020',GOLD),
       (('Doc. EE. UU., 19 nov','US docs, 19 Nov'),1030,'≈ 1.030' if es else '≈ 1,030',RED),
       (('Senado EE. UU. 1980','US Senate 1980'),1100,'1.100 + 22,7' if es else '1,100 + 22.7',DG)]
    xl=330; xr=1060; vmin=900; vmax=1150
    for i,(lab,v,txt,c) in enumerate(D):
        yy=by+i*39
        s+=T(xl-12,yy+18,lab[0 if es else 1],17,'end')
        wbar=(v-vmin)/(vmax-vmin)*(xr-xl)
        s+=f'<rect x="{xl}" y="{yy}" width="{wbar:.1f}" height="26" fill="{c}" stroke="{INK}" stroke-width=".6"/>'
        s+=T(xl+wbar+10,yy+19,txt,17,'start',700)
    s+=T(xl,by+5*39+8,('El eje empieza en 900 para ver las diferencias; no se concilian, se muestran.' if es else 'The axis starts at 900 to show the differences; they are not reconciled, only shown.'),15,'start',400,MUT,True)
    src=('Fuentes: ley, telegramas del Departamento de Estado, Bureau of Mines, Senado de EE. UU., Pratt. Cada barra es la cifra de esa fuente, no una media. Elaboración propia.' if es else 'Sources: law, State Department telegrams, Bureau of Mines, US Senate, Pratt. Each bar is that source’s figure, not an average. Our own work.')
    return s+foot(W,H,src)

def camino76(es):
    W,H=1200,675
    s=head(W,H,('Del voto al traspaso: 1973-1976' if es else 'From the vote to the transfer: 1973–1976'),
      ('Antes, en 1971: leyes de reversión y del gas natural. Dos escalas: arriba, 19 meses; abajo, 6 meses y medio' if es else 'Before, in 1971: laws on reversion and on natural gas. Two scales: above, 19 months; below, 6.5 months'))
    M={'dic':'Dec','mar':'Mar','may':'May','jul':'Jul','ago':'Aug','oct':'Oct','nov':'Nov','ene':'Jan','abr':'Apr'}
    def row(y,d0,d1,ticks,ev):
        x0,x1=70,1130; span=(d1-d0).days
        X=lambda d:x0+(d-d0).days/span*(x1-x0)
        o=f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{INK}" stroke-width="2"/>'
        for d,lab in ticks:
            x=X(d); o+=f'<line x1="{x:.1f}" y1="{y-8}" x2="{x:.1f}" y2="{y+8}" stroke="{INK}" stroke-width="2"/>'+T(x,y+26,lab,14,w=700,c=MUT)
        for d,dt,l_es,l_en,side,lvl,c in ev:
            if not es:
                for a_,b_ in M.items(): dt=dt.replace(a_,b_)
            lab=l_es if es else l_en
            x=X(d); off=26+34*lvl; ya=y-off if side<0 else y+off
            o+=f'<line x1="{x:.1f}" y1="{y}" x2="{x:.1f}" y2="{ya}" stroke="{c}" stroke-width="1.5"/><circle cx="{x:.1f}" cy="{y}" r="5" fill="{c}"/>'
            an='end' if x>1030 else 'start' if x<130 else 'middle'
            lines=wrap(lab,26)
            if side<0:
                for k,l in enumerate(lines[::-1]): o+=T(x,ya-8-k*17,l,14,an)
                o+=T(x,ya-8-len(lines)*17,dt,15,an,700,c)
            else:
                o+=T(x,ya+18,dt,15,an,700,c)
                for k,l in enumerate(lines): o+=T(x,ya+35+k*17,l,14,an)
        return o
    ev1=[(date(1973,12,9),'dic 1973','Elección de Pérez','Pérez elected',-1,1,DG),
         (date(1974,3,12),'2-22 mar 1974','Toma de posesión (12); proyectos y decreto de la Comisión','Inauguration (12th); bills and Commission decree',1,1,DG),
         (date(1974,5,16),'may 1974','Se instala la Comisión','Commission installed',-1,1,DG),
         (date(1974,12,23),'dic 1974','Informe de la Comisión','Commission report',1,1,DG),
         (date(1975,3,11),'11 mar 1975','Proyecto del Gobierno','Government bill',-1,1,DG),
         (date(1975,5,7),'7 may','Subcomisión: Pérez Alfonzo','Subcommittee: Pérez Alfonzo',1,1,DG)]
    t1=[(date(1974,1,1),'1974'),(date(1975,1,1),'1975')]
    ev2=[(date(1975,7,9),'9 jul','Voto del art. 5: 104 a 94','Vote on art. 5: 104 to 94',-1,1,RED),
         (date(1975,8,21),'21 ago','Sanción del Congreso','Congress sanctions',1,1,DG),
         (date(1975,8,29),'29-30 ago','Ley y decreto 1.123','Law and decree 1,123',-1,2,RED),
         (date(1975,10,13),'13 oct','Oferta formal','Formal offer',1,1,DG),
         (date(1975,11,19),'19 nov','Pago ≈ US$1.030 M','Payment ≈ US$1,030 M',-1,1,DG),
         (date(1975,12,16),'16 dic','Congreso aprueba los acuerdos','Congress approves the agreements',1,1,DG),
         (date(1975,12,31),'31 dic - 1 ene','Concesiones extinguidas; traspaso','Concessions extinguished; transfer',-1,1,RED)]
    t2=[(date(1975,8,1),'ago'),(date(1975,9,1),'sep'),(date(1975,10,1),'oct'),(date(1975,11,1),'nov'),(date(1975,12,1),'dic'),(date(1976,1,1),'1976')]
    if not es:
        t2=[(d,{'ago':'Aug','sep':'Sep','oct':'Oct','nov':'Nov','dic':'Dec'}.get(l,l)) for d,l in t2]
    s+=row(200,date(1973,11,15),date(1975,6,1),t1,ev1)
    s+=f'<line x1="40" y1="338" x2="{W-40}" y2="338" stroke="{GRID}" stroke-dasharray="6 6"/>'
    s+=row(470,date(1975,7,1),date(1976,1,20),t2,ev2)
    src=('Fuentes: SIC (1976), Caracas Chronicles (2018), Brewer-Carías, Pratt, texto de la ley; fechas con discrepancias explicadas en el texto. Elaboración propia.' if es else 'Sources: SIC (1976), Caracas Chronicles (2018), Brewer-Carías, Pratt, text of the law; dates with discrepancies explained in the text. Our own work.')
    return s+foot(W,H,src)

if __name__=='__main__':
    for name,fn in (('ley76',ley76),('pago76',pago76),('camino76',camino76)):
        for es,lang in ((True,'es'),(False,'en')):
            p=OUT+f'{name}-{lang}.svg'
            open(p,'w',encoding='utf-8').write(fn(es)); print(p)

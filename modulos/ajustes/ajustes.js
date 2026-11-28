/*! El Espectador de historias · módulo «ajustes de lectura» (botón Aa)
 * Tamaño y tipo de letra, interlineado, ancho de columna y fondo; tiempo que queda
 * y "seguir donde lo dejaste". Todo se guarda solo en el dispositivo de cada lector. */
!function(){
  'use strict';
  var D=document,W=window,H=D.documentElement;
  function init(){
  if(W.EHAjustes)return true;
  var raiz=D.querySelector('.sbz-lec'),barra=raiz&&raiz.querySelector('.sl-barra');
  if(!raiz||!barra)return false;
  W.EHAjustes=1;

  var KEY='eh-aa',POS='eh-pos:'+location.pathname;
  var DEF={t:1,f:'l',i:1,w:1,b:''};          // tamaño, fuente, interlineado, ancho, fondo ('' = el del sitio)
  var ESC=[.85,1,1.15,1.3,1.5],LH=[1.5,1.75,2.05],ANCHO=[620,0,1000],BASE=18;
  var FUENTE={
    l:'inherit',
    s:'Inter,"Helvetica Neue",Arial,system-ui,sans-serif',
    d:'"Atkinson Hyperlegible",Verdana,Tahoma,sans-serif'
  };
  function lee(k){try{return localStorage.getItem(k);}catch(e){return null;}}
  function guarda(k,v){try{localStorage.setItem(k,v);}catch(e){}}
  var S=(function(){var o={},g=null;try{g=JSON.parse(lee(KEY)||'null');}catch(e){}
    for(var k in DEF)o[k]=(g&&g[k]!==undefined)?g[k]:DEF[k];
    if(!(o.t>=0&&o.t<ESC.length))o.t=DEF.t;if(!FUENTE[o.f])o.f=DEF.f;
    if(!(o.i>=0&&o.i<LH.length))o.i=DEF.i;if(!(o.w>=0&&o.w<ANCHO.length))o.w=DEF.w;
    if(['','light','beige','dark'].indexOf(o.b)<0)o.b='';return o;})();

  function idioma(){var v=raiz.querySelector('.sl-v:not([hidden])');return (v&&v.getAttribute('lang')==='en')?'en':'es';}
  var T={
    es:{aa:'Ajustes de lectura',tam:'Tamaño de letra',fue:'Tipo de letra',lib:'Libro',sin:'Sin serifas',fac:'Fácil lectura',
        esp:'Espacio entre líneas',anc:'Ancho del texto',est:'Estrecho',nor:'Normal',amp:'Amplio',fon:'Fondo',cla:'Claro',cre:'Crema',noc:'Noche',
        rei:'Restablecer',llev:'Llevas',quedan:'quedan',min:'min',cer:'Cerrar',seg:'Seguir donde lo dejaste',ini:'Desde el inicio',cont:'Continuar',
        menos:'Más pequeña',mas:'Más grande',com:'Compacto'},
    en:{aa:'Reading settings',tam:'Text size',fue:'Typeface',lib:'Book',sin:'Sans serif',fac:'Easy reading',
        esp:'Line spacing',anc:'Text width',est:'Narrow',nor:'Normal',amp:'Wide',fon:'Background',cla:'Light',cre:'Cream',noc:'Night',
        rei:'Reset',llev:'Read',quedan:'left',min:'min',cer:'Close',seg:'Pick up where you left off',ini:'From the start',cont:'Continue',
        menos:'Smaller',mas:'Larger',com:'Tight'}};
  function t(k){return T[idioma()][k];}

  /* ---------- Estilos (se inyectan una sola vez) ---------- */
  var css='' +
    'html[data-aa-on] .sbz-lec .sl-v :is(p.sl-n,li.sl-n,p.sl-capitular){font-size:calc(var(--aa-b,18px) * var(--aa-esc,1))!important;line-height:var(--aa-lh,1.75)!important;}' +
  'html[data-aa-on] .sbz-lec .sl-v .sl-dek{font-size:calc((var(--aa-b,18px) + 1px) * var(--aa-esc,1))!important;line-height:var(--aa-lh,1.75)!important}' +
  'html[data-aa-f] .sbz-lec .sl-v :is(p.sl-n,li.sl-n,p.sl-capitular,.sl-dek){font-family:var(--aa-ff)!important}' +
  '.eh-aa-btn{display:inline-flex;align-items:center;justify-content:center}.eh-aa-btn svg{display:block}.eh-aa-btn{font-weight:700;letter-spacing:.01em}.eh-aa-btn b{font:700 15px/1 Georgia,serif}.eh-aa-btn b i{font:700 11px/1 Georgia,serif;font-style:normal}' +
  '#eh-aa-p{position:fixed;z-index:2147483000;width:min(340px,calc(100vw - 16px));box-sizing:border-box;padding:14px 14px 12px;border-radius:14px;max-height:calc(100vh - 16px);overflow:auto;' +
   'background:var(--tarjeta,var(--white,#fffdf6));color:var(--fg,var(--ink,#2a2418));border:1px solid var(--linea,#cdbf9d);box-shadow:0 18px 44px rgba(0,0,0,.28);font:500 14px/1.35 system-ui,-apple-system,"Segoe UI",sans-serif}' +
  '#eh-aa-p[hidden]{display:none}' +
  '#eh-aa-p h2{margin:0 0 10px;font:800 11px/1 system-ui,sans-serif;letter-spacing:.09em;text-transform:uppercase;color:var(--acento,var(--accent,#7a1f2b));display:flex;justify-content:space-between;align-items:center}' +
  '#eh-aa-p h2 button{all:unset;cursor:pointer;font:600 20px/1 system-ui;padding:2px 8px;border-radius:8px}' +
  '#eh-aa-p .aa-f{margin:0 0 11px}#eh-aa-p .aa-f>span{display:block;margin:0 0 5px;font-size:12px;opacity:.75}' +
  '#eh-aa-p .aa-r{display:flex;gap:6px}' +
  '#eh-aa-p .aa-r button{flex:1;min-height:40px;padding:6px 4px;border-radius:10px;border:1px solid var(--linea,#cdbf9d);background:transparent;color:inherit;font:600 13px/1.1 system-ui,sans-serif;cursor:pointer}' +
  '#eh-aa-p .aa-r button[aria-pressed="true"]{background:var(--acento,var(--accent,#7a1f2b));border-color:var(--acento,var(--accent,#7a1f2b));color:var(--acentofg,#fff)}' +
  '#eh-aa-p .aa-r button:focus-visible,.eh-aa-btn:focus-visible,#eh-aa-p h2 button:focus-visible{outline:3px solid #e8a33d;outline-offset:2px}' +
  '#eh-aa-p .aa-tam{display:flex;align-items:center;gap:8px}#eh-aa-p .aa-tam button{flex:0 0 52px;font-size:15px}' +
  '#eh-aa-p .aa-tam output{flex:1;text-align:center;font-weight:700}' +
  '#eh-aa-p .aa-prog{margin:2px 0 10px;font-size:13px}#eh-aa-p .aa-bar{height:5px;border-radius:3px;background:var(--linea,#d9cfb4);margin-top:6px;overflow:hidden}#eh-aa-p .aa-bar i{display:block;height:100%;width:0;background:var(--acento,var(--accent,#7a1f2b))}' +
  '#eh-aa-p .aa-rei{all:unset;cursor:pointer;font:600 12px system-ui;text-decoration:underline;opacity:.8;padding:6px 2px}' +
  '#eh-aa-t{position:fixed;left:50%;bottom:16px;transform:translateX(-50%);z-index:2147482999;max-width:calc(100vw - 20px);box-sizing:border-box;display:flex;flex-wrap:wrap;gap:8px;align-items:center;justify-content:center;padding:10px 14px;border-radius:14px;' +
   'background:#0f1424;color:#f4ecd8;box-shadow:0 12px 34px rgba(0,0,0,.35);font:600 14px/1.3 system-ui,sans-serif}' +
  '#eh-aa-t button{border:1px solid #d9b45a;background:transparent;color:#f4ecd8;border-radius:999px;padding:7px 14px;font:700 13px system-ui;cursor:pointer;min-height:38px}' +
  '#eh-aa-t button:first-of-type{background:#d9b45a;color:#0f1424}' +
  '#eh-aa-t button:focus-visible{outline:3px solid #e8a33d;outline-offset:2px}' +
  '@media (max-width:640px){#eh-aa-p{left:8px!important;right:8px!important;top:auto!important;bottom:8px!important;width:auto}}' +
  '@media (prefers-reduced-motion:no-preference){#eh-aa-p:not([hidden]){animation:eh-aa-in .16s ease-out}@keyframes eh-aa-in{from{opacity:0;transform:translateY(6px)}}}';
  var st=D.createElement('style');st.id='eh-aa-css';st.textContent=css;D.head.appendChild(st);

  /* ---------- Medir cómo está escrito el artículo (para escalar desde ahí) ---------- */
  function mide(){
    var v=raiz.querySelector('.sl-v:not([hidden])'),ps=v?v.querySelectorAll('p.sl-n'):[],q=null,i;
    for(i=0;i<ps.length;i++){if(ps[i].textContent.length>180){q=ps[i];break;}}
    if(!q)return;
    var on=H.hasAttribute('data-aa-on');if(on)H.removeAttribute('data-aa-on');
    var c=W.getComputedStyle(q),fs=parseFloat(c.fontSize),lh=parseFloat(c.lineHeight);
    if(on)H.setAttribute('data-aa-on','1');
    if(fs>=12&&fs<=34){BASE=fs;if(lh>fs){var r=Math.round(lh/fs*100)/100;LH=[Math.max(1.35,Math.round((r-.2)*100)/100),r,Math.round((r+.3)*100)/100];}}
  }

  /* ---------- Aplicar ajustes ---------- */
  var fontCargada=false;
  function cargaFuente(){
    if(fontCargada)return;fontCargada=true;
    var l=D.createElement('link');l.rel='stylesheet';
    l.href='https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:ital,wght@0,400;0,700;1,400&display=swap';D.head.appendChild(l);
  }
  function aplica(){
    var cambia=S.t!==DEF.t||S.f!==DEF.f||S.i!==DEF.i||S.w!==DEF.w;
    if(cambia)H.setAttribute('data-aa-on','1');else H.removeAttribute('data-aa-on');
    H.style.setProperty('--aa-esc',String(ESC[S.t]));H.style.setProperty('--aa-lh',String(LH[S.i]));H.style.setProperty('--aa-ff',FUENTE[S.f]);
    raiz.style.setProperty('--aa-b',BASE+'px');raiz.style.setProperty('--aa-esc',String(ESC[S.t]));raiz.style.setProperty('--aa-lh',String(LH[S.i]));raiz.style.setProperty('--aa-ff',FUENTE[S.f]);
    H.setAttribute('data-aa-w',String(S.w));
    if(ANCHO[S.w])raiz.style.setProperty('max-width',ANCHO[S.w]+'px','important');else raiz.style.removeProperty('max-width');
    if(S.f==='l')H.removeAttribute('data-aa-f');else H.setAttribute('data-aa-f',S.f);
    if(S.f==='d')cargaFuente();
  }
  function fondo(b){
    if(!b)return;
    var bt=D.querySelector('#eh-temabar [data-t="'+b+'"]');
    if(bt){bt.click();return;}
    H.setAttribute('data-tema',b);guarda('eh-tema',b);
  }
  function persiste(){guarda(KEY,JSON.stringify(S));}

  /* ---------- Botón Aa y panel ---------- */
  var btn=D.createElement('button');btn.type='button';btn.className='sl-b eh-aa-btn';btn.setAttribute('aria-haspopup','dialog');btn.setAttribute('aria-expanded','false');
  btn.innerHTML='<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true" focusable="false" fill="currentColor"><circle cx="12" cy="12" r="10.2" fill="none" stroke="currentColor" stroke-width="1.6"/><circle cx="12" cy="6.6" r="1.7"/><path d="M6.2 9.4c3.8 1 7.8 1 11.6 0 .5-.1.8.2.9.6.1.4-.1.8-.6.9-1.2.3-2.3.5-3.4.6v2.3l1.4 4.6c.1.4-.1.8-.5.9-.4.1-.8-.1-.9-.5L12 14.6l-1.7 4.8c-.1.4-.5.6-.9.5-.4-.1-.6-.5-.5-.9l1.4-4.6v-2.3c-1.1-.1-2.2-.3-3.4-.6-.5-.1-.7-.5-.6-.9.1-.4.5-.7.9-.6z"/></svg>';btn.title=t('aa');btn.setAttribute('aria-label',t('aa'));
  var primero=barra.querySelector('[data-sl="idioma"]');
  if(primero)barra.insertBefore(btn,primero);else barra.appendChild(btn);

  var p=D.createElement('div');p.id='eh-aa-p';p.hidden=true;p.setAttribute('role','dialog');p.setAttribute('aria-modal','false');
  D.body.appendChild(p);

  function fila(clave,opts,actual,txt){
    return '<div class="aa-r" role="group">'+opts.map(function(o,i){return '<button type="button" data-k="'+clave+'" data-v="'+o[0]+'" aria-pressed="'+(String(o[0])===String(actual)?'true':'false')+'">'+o[1]+'</button>';}).join('')+'</div>';
  }
  function palabras(){var v=raiz.querySelector('.sl-v:not([hidden])');return v?(v.innerText.trim().split(/\s+/).length):0;}
  function avance(){
    var v=raiz.querySelector('.sl-v:not([hidden])');if(!v)return 0;
    var r=v.getBoundingClientRect(),h=r.height-W.innerHeight*.6;if(h<=0)return 1;
    return Math.max(0,Math.min(1,(W.innerHeight*.25-r.top)/h));
  }
  function textoProg(){
    var a=avance(),tot=palabras()/ (idioma()==='en'?230:210),resta=Math.max(0,Math.ceil(tot*(1-a)));
    return {pct:Math.round(a*100),txt:t('llev')+' '+Math.round(a*100)+' % · '+(resta<=0?'':t('quedan')+' '+resta+' '+t('min'))};
  }
  function dibuja(){
    var pr=textoProg();
    p.innerHTML='<h2><span>'+t('aa')+'</span><button type="button" data-k="x" aria-label="'+t('cer')+'">&times;</button></h2>'+
     '<div class="aa-prog"><span class="aa-pt">'+pr.txt+'</span><div class="aa-bar"><i style="width:'+pr.pct+'%"></i></div></div>'+
     '<div class="aa-f"><span>'+t('tam')+'</span><div class="aa-r aa-tam"><button type="button" data-k="t-" aria-label="'+t('menos')+'"'+(S.t<=0?' disabled':'')+'>A&minus;</button><output>'+Math.round(ESC[S.t]*100)+' %</output><button type="button" data-k="t+" aria-label="'+t('mas')+'"'+(S.t>=ESC.length-1?' disabled':'')+'>A+</button></div></div>'+
     '<div class="aa-f"><span>'+t('fue')+'</span>'+fila('f',[['l',t('lib')],['s',t('sin')],['d',t('fac')]],S.f)+'</div>'+
     '<div class="aa-f"><span>'+t('esp')+'</span>'+fila('i',[[0,t('com')],[1,t('nor')],[2,t('amp')]],S.i)+'</div>'+
     '<div class="aa-f"><span>'+t('anc')+'</span>'+fila('w',[[0,t('est')],[1,t('nor')],[2,t('amp')]],S.w)+'</div>'+
     '<div class="aa-f"><span>'+t('fon')+'</span>'+fila('b',[['light',t('cla')],['beige',t('cre')],['dark',t('noc')]],S.b||H.getAttribute('data-tema')||'')+'</div>'+
     '<button type="button" class="aa-rei" data-k="r">'+t('rei')+'</button>';
  }
  function coloca(){
    if(W.innerWidth<=640)return;
    var r=btn.getBoundingClientRect(),w=Math.min(340,W.innerWidth-16);
    var izq=Math.max(8,Math.min(W.innerWidth-w-8,r.right-w));
    p.style.left=izq+'px';p.style.right='auto';
    p.style.top=Math.max(8,Math.min(r.bottom+8,W.innerHeight-p.offsetHeight-8))+'px';p.style.bottom='auto';
  }
  function abre(){dibuja();p.hidden=false;btn.setAttribute('aria-expanded','true');coloca();var f=p.querySelector('button[aria-pressed="true"],button');if(f)f.focus();ticker=setInterval(refresca,1000);}
  var ticker=0;
  function cierra(dev){p.hidden=true;btn.setAttribute('aria-expanded','false');clearInterval(ticker);if(dev)btn.focus();}
  function refresca(){if(p.hidden)return;var pr=textoProg(),a=p.querySelector('.aa-pt'),b=p.querySelector('.aa-bar i');if(a)a.textContent=pr.txt;if(b)b.style.width=pr.pct+'%';}

  btn.addEventListener('click',function(){if(p.hidden)abre();else cierra(true);});
  p.addEventListener('click',function(e){
    var b=e.target.closest('button');if(!b||b.disabled)return;var k=b.getAttribute('data-k'),v=b.getAttribute('data-v');
    if(k==='x'){cierra(true);return;}
    if(k==='t-')S.t=Math.max(0,S.t-1);else if(k==='t+')S.t=Math.min(ESC.length-1,S.t+1);
    else if(k==='f')S.f=v;else if(k==='i')S.i=+v;else if(k==='w')S.w=+v;
    else if(k==='b'){S.b=v;fondo(v);}
    else if(k==='r'){S.t=DEF.t;S.f=DEF.f;S.i=DEF.i;S.w=DEF.w;S.b='';}
    aplica();persiste();var y=D.activeElement&&D.activeElement.getAttribute&&D.activeElement.getAttribute('data-k');dibuja();
    var sel=y?p.querySelector('button[data-k="'+y+'"]'+(v!==null?'[data-v="'+v+'"]':'')):null;if(sel&&!sel.disabled)sel.focus();coloca();
  });
  D.addEventListener('keydown',function(e){if(e.key==='Escape'&&!p.hidden)cierra(true);});
  D.addEventListener('pointerdown',function(e){if(!p.hidden&&!p.contains(e.target)&&!btn.contains(e.target))cierra(false);},true);
  W.addEventListener('resize',function(){if(!p.hidden)coloca();},{passive:true});
  raiz.addEventListener('click',function(e){if(e.target.closest('[data-sl="idioma"]')&&!p.hidden)setTimeout(function(){btn.title=t('aa');btn.setAttribute('aria-label',t('aa'));dibuja();},60);});

  /* ---------- Seguir donde lo dejaste ---------- */
  var tmr=0,rz=0;
  function guardaPos(){
    var a=avance();
    if(a<.03||a>.97){try{localStorage.removeItem(POS);}catch(e){}return;}
    guarda(POS,JSON.stringify({a:a,d:Date.now()}));
  }
  W.addEventListener('scroll',function(){clearTimeout(tmr);tmr=setTimeout(guardaPos,600);},{passive:true});
  function aAvance(a){
    var v=raiz.querySelector('.sl-v:not([hidden])');if(!v)return;
    var r=v.getBoundingClientRect(),h=r.height-W.innerHeight*.6,y=W.scrollY+r.top+a*h-W.innerHeight*.25;
    W.scrollTo({top:Math.max(0,y),behavior:(W.matchMedia&&W.matchMedia('(prefers-reduced-motion: reduce)').matches)?'auto':'smooth'});
  }
  function ofrece(){
    var g=null;try{g=JSON.parse(lee(POS)||'null');}catch(e){}
    if(!g||!(g.a>.03&&g.a<.97)||Date.now()-g.d>60*24*3600*1000)return;
    if(location.hash||W.scrollY>120)return;
    var bar=D.createElement('div');bar.id='eh-aa-t';bar.setAttribute('role','status');
    bar.innerHTML='<span>'+t('seg')+' ('+Math.round(g.a*100)+' %)</span><button type="button" data-a="s">'+t('cont')+'</button><button type="button" data-a="n">'+t('ini')+'</button>';
    D.body.appendChild(bar);
    function fuera(){if(bar.parentNode)bar.parentNode.removeChild(bar);}
    bar.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;if(b.getAttribute('data-a')==='s')aAvance(g.a);else{try{localStorage.removeItem(POS);}catch(x){}}fuera();});
    setTimeout(fuera,14000);
  }

  /* ---------- Arranque ---------- */
  mide();aplica();
  W.addEventListener('resize',function(){clearTimeout(rz);rz=setTimeout(function(){mide();aplica();},250);},{passive:true});
  if(S.b)setTimeout(function(){if(H.getAttribute('data-tema')!==S.b)fondo(S.b);},400);
  setTimeout(ofrece,900);
  return true;
  }
  /* Si la página aún no ha puesto el artículo (móvil, carga lenta), espera hasta 15 s */
  if(!init()&&D.querySelector('[data-eh-art],.post-body,#eh-app,.sbz-lec,body')){
    var n=0,iv=setInterval(function(){if(init()||++n>60)clearInterval(iv);},250);
  }
}();

/* Salas de estudio de la Mapoteca. Una tarjeta por mapa antiguo; cada uno se abre en un visor de zoom profundo
   (OpenSeadragon) que carga solo los cuadros que se ven, a la resolución completa del original. */
(function(){
var ST=window.MtEstudio=window.MtEstudio||{};
function esc(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function js(u){return new Promise(function(r,j){if(window.OpenSeadragon)return r();var s=document.createElement('script');s.src=u;s.onload=r;s.onerror=j;document.head.appendChild(s)})}
function css(u){if(document.querySelector('link[href="'+u+'"]'))return;var l=document.createElement('link');l.rel='stylesheet';l.href=u;document.head.appendChild(l)}
function fmt(n){return n.toString().replace(/\B(?=(\d{3})+(?!\d))/g,'.')}
ST.iniciar=function(o){
 var cont=document.getElementById(o.contenedor);if(!cont||cont.__ok)return;cont.__ok=1;
 css(o.css);
 fetch(o.base+'mapas.json').then(function(r){return r.json()}).then(function(d){montar(d.mapas,o,cont)}).catch(function(){cont.innerHTML='<p>No se pudieron cargar los mapas de estudio ahora.</p>'});
};
function montar(L,o,cont){
 var g=document.createElement('div');g.className='mt-sg';
 L.forEach(function(m){
  var ok=m.estado==='listo',b=document.createElement(ok?'button':'div');
  b.className='mt-sc'+(ok?'':' mt-pend');if(ok){b.type='button';b.onclick=function(){abre(m.id)}}
  var img=ok?'<div class="mt-sc-img" style="background-image:url('+o.base+m.id+'/mini.jpg)" role="img" aria-label="'+esc(m.titulo)+'"></div>':'<div class="mt-sc-img">Próximamente</div>';
  b.innerHTML=img+'<div class="mt-sc-t"><small>Siglo '+esc(m.siglo)+' · '+esc(m.fecha)+'</small><b>'+esc(m.titulo)+'</b><span>'+esc(m.resumen)+'</span>'+(ok?'<span class="mt-sc-px">'+fmt(m.ancho)+' × '+fmt(m.alto)+' px</span>':'')+'</div>';
  g.appendChild(b)});
 cont.appendChild(g);
 var v=null,osd=null,idx=-1,listos=L.filter(function(m){return m.estado==='listo'});
 function crea(){
  v=document.createElement('div');v.className='mt-vz';v.hidden=true;v.setAttribute('role','dialog');v.setAttribute('aria-modal','true');v.setAttribute('aria-label','Visor de mapa antiguo');
  v.innerHTML='<div class="mt-vz-lienzo"><div class="mt-vz-osd" id="mt-vz-osd"></div>'+
  '<div class="mt-vz-bar"><button type="button" id="mt-vz-mas" aria-label="Acercar">+</button><button type="button" id="mt-vz-menos" aria-label="Alejar">−</button><button type="button" id="mt-vz-casa" aria-label="Ver el mapa completo">⌂</button><button type="button" id="mt-vz-full" aria-label="Pantalla completa">⛶</button></div>'+
  '<div class="mt-vz-nav"><button type="button" id="mt-vz-ant" aria-label="Mapa anterior">‹</button><button type="button" id="mt-vz-sig" aria-label="Mapa siguiente">›</button></div>'+
  '<div class="mt-vz-info" id="mt-vz-info" aria-live="polite"></div>'+
  '<button type="button" class="mt-vz-x" id="mt-vz-x" aria-label="Cerrar">✕</button></div><aside class="mt-vz-ficha" id="mt-vz-ficha"></aside>';
  document.body.appendChild(v);
  function $(i){return document.getElementById(i)}
  $('mt-vz-x').onclick=cierra;$('mt-vz-ant').onclick=function(){salta(-1)};$('mt-vz-sig').onclick=function(){salta(1)};
  $('mt-vz-mas').onclick=function(){osd&&osd.viewport.zoomBy(1.6).applyConstraints()};
  $('mt-vz-menos').onclick=function(){osd&&osd.viewport.zoomBy(1/1.6).applyConstraints()};
  $('mt-vz-casa').onclick=function(){osd&&osd.viewport.goHome()};
  $('mt-vz-full').onclick=function(){if(document.fullscreenElement)document.exitFullscreen();else if(v.requestFullscreen)v.requestFullscreen()};
  document.addEventListener('keydown',function(e){if(v.hidden)return;if(e.key==='Escape'&&!document.fullscreenElement)cierra();else if(e.key==='+'||e.key==='=')$('mt-vz-mas').click();else if(e.key==='-')$('mt-vz-menos').click()});
 }
 function ficha(m){
  var f=document.getElementById('mt-vz-ficha');
  function fila(t,x){return x?'<dt>'+t+'</dt><dd>'+x+'</dd>':''}
  f.innerHTML='<small>Siglo '+esc(m.siglo)+'</small><h4>'+esc(m.titulo)+'</h4>'+
  '<dl>'+fila('Fecha',esc(m.fecha))+fila('Autor',esc(m.autor))+fila('Se conserva en',esc(m.conservacion))+fila('Qué muestra',esc(m.cobertura))+
  fila('Archivo mostrado',esc(m.archivo)+' · '+fmt(m.ancho)+' × '+fmt(m.alto)+' px')+fila('Licencia',esc(m.licencia))+'</dl>'+
  (m.nota?'<p>'+esc(m.nota)+'</p>':'')+
  (m.pendiente?'<p><b>Por verificar:</b> '+esc(m.pendiente)+'</p>':'')+
  '<p><a href="'+esc(m.fuente)+'" target="_blank" rel="noopener">Ver el archivo original y su ficha</a></p>';
  f.scrollTop=0;
 }
 function abre(id,sinHash){
  var m=L.filter(function(x){return x.id===id})[0];if(!m||m.estado!=='listo')return;
  js(o.osd).then(function(){
   if(!v)crea();v.hidden=false;document.documentElement.style.overflow='hidden';
   idx=listos.indexOf(m);ficha(m);
   if(osd){osd.destroy();osd=null}
   document.getElementById('mt-vz-osd').innerHTML='';
   osd=OpenSeadragon({id:'mt-vz-osd',tileSources:o.base+m.id+'/mapa.dzi',showNavigationControl:false,showNavigator:true,navigatorPosition:'BOTTOM_RIGHT',navigatorSizeRatio:.16,
    maxZoomPixelRatio:3,minZoomImageRatio:.85,visibilityRatio:.9,constrainDuringPan:true,animationTime:.9,blendTime:.25,springStiffness:8,imageLoaderLimit:6,crossOriginPolicy:'Anonymous',
    gestureSettingsMouse:{clickToZoom:false,dblClickToZoom:true},gestureSettingsTouch:{pinchToZoom:true,flickEnabled:true}});
   osd.addHandler('zoom',act);osd.addHandler('open',act);
   function act(){var z=osd.viewport.viewportToImageZoom(osd.viewport.getZoom());document.getElementById('mt-vz-info').textContent=Math.round(z*100)+' % del tamaño real'}
   if(!sinHash)try{history.replaceState(null,'',(location.hash.replace(/[#&]?mundo=[^&]*/,'')||'#')+(location.hash.length>1?'&':'')+'mundo='+id)}catch(e){}
   document.getElementById('mt-vz-x').focus();
  }).catch(function(){alert('No se pudo cargar el visor ahora. Prueba de nuevo en un momento.')});
 }
 function salta(d){if(!listos.length)return;abre(listos[(idx+d+listos.length)%listos.length].id)}
 function cierra(){if(!v)return;v.hidden=true;document.documentElement.style.overflow='';if(osd){osd.destroy();osd=null}if(document.fullscreenElement)document.exitFullscreen();try{history.replaceState(null,'',location.hash.replace(/[#&]?mundo=[^&]*/,'')||location.pathname+location.search)}catch(e){}}
 var h=location.hash.match(/mundo=([\w-]+)/);if(h)abre(h[1],true);
}
})();

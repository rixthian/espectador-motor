/* Documento de un mapa: una página propia por mapa, con título, ficha y visor de zoom profundo. */
(function(){
var D=window.MtDocumento=window.MtDocumento||{};
function esc(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function fmt(n){return n.toString().replace(/\B(?=(\d{3})+(?!\d))/g,'.')}
function js(u){return new Promise(function(r,j){if(window.OpenSeadragon)return r();var s=document.createElement('script');s.src=u;s.onload=r;s.onerror=j;document.head.appendChild(s)})}
function css(u){if(document.querySelector('link[href="'+u+'"]'))return;var l=document.createElement('link');l.rel='stylesheet';l.href=u;document.head.appendChild(l)}
D.iniciar=function(o){
 var c=document.getElementById(o.contenedor);if(!c||c.__ok)return;c.__ok=1;css(o.css);
 fetch(o.base+'mapas.json').then(function(r){return r.json()}).then(function(d){
  var m=d.mapas.filter(function(x){return x.id===o.id})[0];
  if(!m||m.estado!=='listo'){c.innerHTML='<p>Este mapa todavía no está disponible.</p>';return}
  function f(t,x){return x?'<dt>'+t+'</dt><dd>'+x+'</dd>':''}
  c.className='mt-doc';
  c.innerHTML='<header><small>Mapa histórico · Siglo '+esc(m.siglo)+'</small><h1>'+esc(m.titulo)+'</h1><p class="mt-doc-lead">'+esc(m.resumen)+'</p></header>'+
  '<div class="mt-doc-vis"><div class="mt-doc-osd" id="'+o.contenedor+'-osd"></div>'+
  '<div class="mt-doc-bar"><button type="button" data-a="mas" aria-label="Acercar">+</button><button type="button" data-a="menos" aria-label="Alejar">−</button><button type="button" data-a="casa" aria-label="Ver el mapa completo">⌂</button><button type="button" data-a="full" aria-label="Pantalla completa">⛶</button></div>'+
  '<div class="mt-doc-zoom" aria-live="polite"></div></div>'+
  '<section class="mt-doc-ficha"><h2>Ficha del documento</h2><dl>'+f('Fecha',esc(m.fecha))+f('Autor',esc(m.autor))+f('Se conserva en',esc(m.conservacion))+f('Qué muestra',esc(m.cobertura))+f('Archivo mostrado',esc(m.archivo)+' · '+fmt(m.ancho)+' × '+fmt(m.alto)+' px')+f('Licencia',esc(m.licencia))+'</dl>'+
  (m.nota?'<p>'+esc(m.nota)+'</p>':'')+(m.pendiente?'<p><b>Por verificar:</b> '+esc(m.pendiente)+'</p>':'')+
  '<p><a href="'+esc(m.fuente)+'" target="_blank" rel="noopener">Ver la fuente original</a></p></section>';
  js(o.osd).then(function(){
   var v=OpenSeadragon({id:o.contenedor+'-osd',tileSources:o.base+m.id+'/mapa.dzi',showNavigationControl:false,showNavigator:true,navigatorPosition:'BOTTOM_RIGHT',navigatorSizeRatio:.16,
    maxZoomPixelRatio:3,minZoomImageRatio:.85,visibilityRatio:.9,constrainDuringPan:true,animationTime:.9,blendTime:.25,imageLoaderLimit:6,crossOriginPolicy:'Anonymous',
    gestureSettingsMouse:{clickToZoom:false,dblClickToZoom:true},gestureSettingsTouch:{pinchToZoom:true}});
   var z=c.querySelector('.mt-doc-zoom');function act(){z.textContent=Math.round(v.viewport.viewportToImageZoom(v.viewport.getZoom())*100)+' % del tamaño real'}
   v.addHandler('zoom',act);v.addHandler('open',act);
   c.querySelector('.mt-doc-bar').onclick=function(e){var a=e.target.getAttribute&&e.target.getAttribute('data-a');if(!a)return;
    if(a==='mas')v.viewport.zoomBy(1.6).applyConstraints();else if(a==='menos')v.viewport.zoomBy(1/1.6).applyConstraints();else if(a==='casa')v.viewport.goHome();
    else{var w=c.querySelector('.mt-doc-vis');if(document.fullscreenElement)document.exitFullscreen();else if(w.requestFullscreen)w.requestFullscreen()}};
  });
 }).catch(function(){c.innerHTML='<p>No se pudo cargar este mapa ahora.</p>'});
};
})();

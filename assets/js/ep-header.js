(function(){
  var h=document.getElementById('site-header'); if(!h||!h.classList.contains('eph'))return;
  var b=h.querySelector('.eph-burger'),m=h.querySelector('.eph-m');
  if(b&&m)b.addEventListener('click',function(){var o=m.classList.toggle('open');b.setAttribute('aria-expanded',o)});
  var more=h.querySelector('.eph-nav .eph-more');
  document.addEventListener('click',function(e){if(more&&more.open&&!more.contains(e.target))more.open=false});
  document.addEventListener('keydown',function(e){if(e.key==='Escape'){if(more)more.open=false;if(m&&m.classList.contains('open')){m.classList.remove('open');b.setAttribute('aria-expanded','false')}}});
  window.addEventListener('resize',function(){if(window.innerWidth>=1100&&m)m.classList.remove('open')});
})();

(function(){
  var d=document, de=d.documentElement;
  de.classList.add('js');
  // menú móvil
  var b=d.querySelector('.burger'), m=d.getElementById('menu');
  if(b&&m){
    b.addEventListener('click',function(){
      var o=m.classList.toggle('open'); b.setAttribute('aria-expanded',o);
    });
    m.addEventListener('click',function(e){ if(e.target.tagName==='A'){m.classList.remove('open');b.setAttribute('aria-expanded','false');} });
  }
  // revelado suave al hacer scroll (con escalonado corto)
  var els=[].slice.call(d.querySelectorAll('.reveal'));
  if(!('IntersectionObserver' in window)){els.forEach(function(e){e.classList.add('in')});}
  else{
    var io=new IntersectionObserver(function(es){
      es.forEach(function(en){
        if(!en.isIntersecting) return;
        var sibs=[].slice.call(en.target.parentNode.children).filter(function(c){return c.classList.contains('reveal')});
        var i=Math.max(0,sibs.indexOf(en.target));
        en.target.style.setProperty('--d',Math.min(i,6)*60+'ms');
        en.target.classList.add('in'); io.unobserve(en.target);
      });
    },{rootMargin:'0px 0px -8% 0px',threshold:.05});
    els.forEach(function(e){io.observe(e)});
  }
  // formulario de contacto: abre el correo con el mensaje (demo, no se envía nada)
  var f=d.getElementById('form');
  if(f){
    f.addEventListener('submit',function(ev){
      ev.preventDefault();
      if(!f.checkValidity()){f.reportValidity();return;}
      var fd=new FormData(f);
      var body='Nombre: '+fd.get('nombre')+'\nEmail: '+fd.get('email')+'\n\n'+fd.get('mensaje');
      location.href='mailto:eldepositodelafe@gmail.com?subject='+encodeURIComponent('Mensaje desde la web')+'&body='+encodeURIComponent(body);
    });
  }
})();

<script>/*UPPLAGG-JS*/(function(){
  // Läs: markera avsnittet du läser i innehållslisten (bara visuellt, inget sparas).
  var toc = document.querySelector('#screen-las nav.toc');
  if (!toc || !('IntersectionObserver' in window)) return;
  var links = {}, arts = [];
  toc.querySelectorAll('a[href^="#"]').forEach(function (a) {
    var el = document.getElementById(a.getAttribute('href').slice(1));
    if (el) { links[el.id] = a; arts.push(el); }
  });
  var seen = {};
  function mark() {
    var best = null;
    arts.forEach(function (el) { if (seen[el.id]) { if (!best || el.getBoundingClientRect().top < best.getBoundingClientRect().top) best = el; } });
    if (!best) return;
    Object.keys(links).forEach(function (id) { if (id === best.id) links[id].setAttribute('aria-current', 'true'); else links[id].removeAttribute('aria-current'); });
  }
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) { seen[e.target.id] = e.isIntersecting; });
    mark();
  }, {rootMargin: '-20% 0px -55% 0px'});
  arts.forEach(function (el) { io.observe(el); });
})();</script><!--UPPLAGG-JS-END-->

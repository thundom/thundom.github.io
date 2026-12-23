// Picture carousel of the product page: plays by itself, swipe or arrows by hand.
// Without this script the pictures still scroll sideways by hand.
(function () {
  document.querySelectorAll('.carousel').forEach(function (box) {
    var track = box.querySelector('.track');
    var slides = Array.prototype.slice.call(track.children);
    var dots = box.querySelector('.dots');
    var toggle = box.querySelector('.toggle');
    var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    var delay = 3000, index = 0, timer = null, hovered = false, stopped = reduce;
    box.classList.add('js');

    slides.forEach(function (img, i) {
      var b = document.createElement('button');
      b.type = 'button';
      b.setAttribute('aria-label', (box.dataset.picture || 'Picture') + ' ' + (i + 1));
      b.addEventListener('click', function () { go(i); restart(); });
      dots.appendChild(b);
    });

    function mark() {
      Array.prototype.forEach.call(dots.children, function (b, i) {
        b.setAttribute('aria-current', i === index ? 'true' : 'false');
      });
    }

    var busyUntil = 0;
    function go(i) {
      var next = (i + slides.length) % slides.length;
      var far = Math.abs(next - index) > 1;
      index = next;
      busyUntil = Date.now() + 900;
      if (far && !reduce) {
        // A jump of more than one picture (back to the first, or a dot far away) happens behind a short fade
        // instead of sliding past every picture in between.
        track.classList.add('fade');
        setTimeout(function () {
          track.scrollTo({ left: index * track.clientWidth, behavior: 'auto' });
          track.classList.remove('fade');
        }, 250);
      } else {
        track.scrollTo({ left: index * track.clientWidth, behavior: reduce ? 'auto' : 'smooth' });
      }
      mark();
    }

    function tick() { if (!hovered && !document.hidden) go(index + 1); }
    function restart() {
      clearInterval(timer);
      timer = stopped ? null : setInterval(tick, delay);
    }
    function label() {
      toggle.textContent = stopped ? '\u25B6' : '\u275A\u275A';
      toggle.setAttribute('aria-label', stopped ? (box.dataset.play || 'Play') : (box.dataset.pause || 'Pause'));
    }

    var settle;
    track.addEventListener('scroll', function () {
      clearTimeout(settle);
      settle = setTimeout(function () {
        if (Date.now() < busyUntil) return; // our own move is still running
        var i = Math.round(track.scrollLeft / track.clientWidth);
        if (i !== index) { index = i; mark(); restart(); }
      }, 120);
    }, { passive: true });

    box.querySelector('.prev').addEventListener('click', function () { go(index - 1); restart(); });
    box.querySelector('.next').addEventListener('click', function () { go(index + 1); restart(); });
    toggle.addEventListener('click', function () { stopped = !stopped; label(); restart(); });
    box.addEventListener('mouseenter', function () { hovered = true; });
    box.addEventListener('mouseleave', function () { hovered = false; });
    box.addEventListener('focusin', function () { hovered = true; });
    box.addEventListener('focusout', function () { hovered = false; });
    track.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowRight') { e.preventDefault(); go(index + 1); restart(); }
      if (e.key === 'ArrowLeft') { e.preventDefault(); go(index - 1); restart(); }
    });
    window.addEventListener('resize', function () {
      track.scrollTo({ left: index * track.clientWidth, behavior: 'auto' });
    });

    mark(); label(); restart();
  });
})();

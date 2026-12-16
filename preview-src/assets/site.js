(function () {
  // Mobile navigation
  var toggle = document.querySelector('.nav-toggle');
  var nav = document.getElementById('nav');
  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }

  // YouTube: loads only after a click (privacy-friendly, nocookie domain)
  document.querySelectorAll('[data-yt]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var box = btn.closest('.video');
      var id = btn.getAttribute('data-yt');
      var f = document.createElement('iframe');
      f.src = 'https://www.youtube-nocookie.com/embed/' + encodeURIComponent(id) + '?autoplay=1&rel=0';
      f.title = btn.getAttribute('data-title') || 'Video';
      f.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen';
      f.allowFullscreen = true;
      box.innerHTML = '';
      box.appendChild(f);
    });
  });

  // Gallery lightbox
  var links = Array.prototype.slice.call(document.querySelectorAll('.gallery a[data-full]'));
  if (links.length) {
    var dlg = document.createElement('dialog');
    dlg.className = 'lightbox';
    dlg.setAttribute('aria-label', 'Bildansicht');
    dlg.innerHTML = '<img alt=""><div class="lightbox__bar"><span class="lb-cap"></span>' +
      '<div class="lightbox__nav"><button type="button" class="lb-prev" aria-label="Vorheriges Bild">&larr;</button>' +
      '<button type="button" class="lb-next" aria-label="Nächstes Bild">&rarr;</button>' +
      '<button type="button" class="lb-close" aria-label="Schließen">&times;</button></div></div>';
    document.body.appendChild(dlg);
    var img = dlg.querySelector('img'), cap = dlg.querySelector('.lb-cap'), cur = 0;
    function show(i) {
      cur = (i + links.length) % links.length;
      var a = links[cur], t = a.querySelector('img');
      img.src = a.getAttribute('data-full');
      img.alt = t ? t.alt : '';
      cap.textContent = (a.getAttribute('data-caption') || (t ? t.alt : '')) + '  ·  ' + (cur + 1) + ' / ' + links.length;
    }
    links.forEach(function (a, i) {
      a.addEventListener('click', function (e) { e.preventDefault(); show(i); dlg.showModal(); });
    });
    dlg.querySelector('.lb-prev').addEventListener('click', function () { show(cur - 1); });
    dlg.querySelector('.lb-next').addEventListener('click', function () { show(cur + 1); });
    dlg.querySelector('.lb-close').addEventListener('click', function () { dlg.close(); });
    dlg.addEventListener('click', function (e) { if (e.target === dlg) dlg.close(); });
    dlg.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowLeft') show(cur - 1);
      if (e.key === 'ArrowRight') show(cur + 1);
    });
  }

  // Contact form: preview only, nothing is sent yet
  var form = document.querySelector('form[data-preview]');
  if (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var msg = document.getElementById('form-msg');
      msg.hidden = false;
      msg.focus();
    });
  }
})();

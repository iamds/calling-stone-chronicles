// Opens .zoom image links in an on-page viewer instead of navigating to the raw image.
// Click the image (or press +) to see it at full size and pan around; Esc, x or the backdrop closes it.
(function () {
  var box, img, cap;
  function build() {
    box = document.createElement('div');
    box.className = 'lightbox';
    box.setAttribute('role', 'dialog');
    box.setAttribute('aria-modal', 'true');
    box.innerHTML = '<button class="lightbox-close" aria-label="Close">&times;</button>' +
      '<div class="lightbox-stage"><img alt=""></div><p class="lightbox-caption"></p>';
    img = box.querySelector('img');
    cap = box.querySelector('.lightbox-caption');
    box.addEventListener('click', function (e) {
      if (e.target === img) { toggleZoom(e); return; }
      close();
    });
    document.body.appendChild(box);
  }
  function canZoom() { return img.naturalWidth > img.clientWidth + 20 || img.naturalHeight > img.clientHeight + 20; }
  function toggleZoom(e) {
    if (!box.classList.contains('zoomed') && !canZoom()) return;
    var stage = box.querySelector('.lightbox-stage');
    var r = img.getBoundingClientRect();
    var fx = e && e.clientX ? (e.clientX - r.left) / r.width : 0.5;
    var fy = e && e.clientY ? (e.clientY - r.top) / r.height : 0.5;
    box.classList.toggle('zoomed');
    if (box.classList.contains('zoomed')) {
      stage.scrollLeft = img.offsetWidth * fx - stage.clientWidth / 2;
      stage.scrollTop = img.offsetHeight * fy - stage.clientHeight / 2;
    }
    updateCursor();
  }
  function updateCursor() {
    img.style.cursor = box.classList.contains('zoomed') ? 'zoom-out' : (canZoom() ? 'zoom-in' : 'default');
  }
  function open(href, alt) {
    if (!box) build();
    box.classList.remove('zoomed');
    img.onload = updateCursor;
    img.src = href;
    img.alt = alt || '';
    cap.textContent = alt || '';
    box.classList.add('open');
    document.documentElement.classList.add('lightbox-lock');
    box.querySelector('.lightbox-close').focus();
  }
  function close() {
    if (!box) return;
    box.classList.remove('open', 'zoomed');
    document.documentElement.classList.remove('lightbox-lock');
  }
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a.zoom');
    if (!a || e.metaKey || e.ctrlKey || e.shiftKey) return;
    e.preventDefault();
    var i = a.querySelector('img');
    open(a.getAttribute('href'), i ? i.alt : a.title);
  });
  document.addEventListener('keydown', function (e) {
    if (!box || !box.classList.contains('open')) return;
    if (e.key === 'Escape') close();
    if (e.key === '+' || e.key === '=') toggleZoom();
  });
})();

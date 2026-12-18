# Events & Fairs example page:
# 1. Make small .jpg copies of the 6 event photos (max 1200 px wide, JPEG quality 82).
# 2. Show each photo at its own shape (no crop, no stretch).
# 3. Add a pop-up gallery: click a photo to open it big, with prev/next, Esc, arrow keys.

import os
from PIL import Image

PAGE = "events-example.html"
MAX_W = 1200
QUALITY = 82

PHOTOS = [
    ("Rental.png", "Rental.jpg",
     "S&amp;K Venture Signs mobile digital sign trailer for events",
     "S&amp;K mobile digital sign trailer"),
    ("Candy-Canes-on-Main-Casey-IL.png", "Candy-Canes-on-Main-Casey-IL.jpg",
     "Candy Canes on Main event sign trailer in Casey, Illinois",
     "Candy Canes on Main, Casey, IL"),
    ("Altorfer-CaseyPopcornFestival-Casey-IL.png", "Altorfer-CaseyPopcornFestival-Casey-IL.jpg",
     "Altorfer trailer at the Casey Popcorn Festival in Casey, Illinois",
     "Altorfer at the Casey Popcorn Festival, Casey, IL"),
    ("HomeTownChristmas-Effingham-IL.png", "HomeTownChristmas-Effingham-IL.jpg",
     "Home Town Christmas ad in Effingham, Illinois",
     "Home Town Christmas, Effingham, IL"),
    ("Olney-IL.png", "Olney-IL.jpg",
     "Event sign trailer at an event in Olney, Illinois",
     "Event in Olney, IL"),
    ("Montrose2.JPEG", "Montrose2.jpg",
     "10 ft x 20 ft digital sign at the rodeo in Montrose, Illinois",
     "10 ft x 20 ft sign at the rodeo, Montrose, IL"),
]


def make_small(src, out):
    im = Image.open(src)
    if im.mode != "RGB":
        im = im.convert("RGB")
    w, h = im.size
    if w > MAX_W:
        nh = round(h * MAX_W / w)
        im = im.resize((MAX_W, nh), Image.LANCZOS)
    im.save(out, "JPEG", quality=QUALITY, optimize=True, progressive=True)
    print("image", os.path.basename(out), Image.open(out).size, os.path.getsize(out), "bytes")
    return Image.open(out).size


sizes = {}
for src, out, alt, cap in PHOTOS:
    sizes[out] = make_small(os.path.join("images", src), os.path.join("images", out))

s = open(PAGE, encoding="utf-8").read()


def rep(old, new, count=1):
    global s
    assert s.count(old) == count, (s.count(old), old[:80])
    s = s.replace(old, new)


# ---------- 1. CSS: gallery cards + lightbox ----------
GALLERY_CSS = r'''        /* ===== Event photo gallery ===== */
        .ex-gallery { align-items: start; }
        .ex-gallery-item { margin: 0; border: 2px solid var(--sk-gold); border-radius: 18px; overflow: hidden; background: #000; }
        .ex-gallery-open { display: block; width: 100%; padding: 0; border: 0; background: #000; cursor: zoom-in; }
        .ex-gallery-open:focus-visible { outline: 3px solid #fff; outline-offset: -3px; }
        .ex-gallery-open img { display: block; width: 100%; height: auto; }
        .ex-gallery-item figcaption { background: rgba(62, 1, 0, 0.95); color: #fff; font-size: 13.5px; padding: 10px 14px; line-height: 1.4; border-top: 2px solid var(--sk-gold); }
        .ex-lightbox[hidden] { display: none; }
        .ex-lightbox { position: fixed; inset: 0; z-index: 3000; background: rgba(20, 0, 0, 0.94); display: flex; align-items: center; justify-content: center; padding: 60px 16px 24px; }
        .ex-lightbox-figure { margin: 0; max-width: 94vw; display: flex; flex-direction: column; align-items: center; }
        .ex-lightbox-img { display: block; max-width: 90vw; max-height: 72vh; width: auto; height: auto; border: 3px solid var(--sk-gold); border-radius: 14px; background: #000; }
        .ex-lightbox-cap { color: #fff; font-size: 16px; line-height: 1.5; text-align: center; margin-top: 12px; padding: 0 10px; }
        .ex-lightbox-count { color: var(--sk-gold); font-size: 13px; font-weight: 700; letter-spacing: 0.08em; margin: 6px 0 0; text-align: center; }
        .ex-lightbox-close { position: absolute; top: 12px; right: 12px; width: 44px; height: 44px; border-radius: 50%; border: 2px solid var(--sk-gold); background: var(--sk-maroon); color: var(--sk-gold); font-size: 26px; line-height: 1; cursor: pointer; display: flex; align-items: center; justify-content: center; padding: 0; }
        .ex-lightbox-nav { position: absolute; top: 50%; transform: translateY(-50%); width: 46px; height: 46px; border-radius: 50%; border: 2px solid var(--sk-gold); background: rgba(62, 1, 0, 0.85); color: var(--sk-gold); font-size: 30px; line-height: 1; cursor: pointer; display: flex; align-items: center; justify-content: center; padding: 0; }
        .ex-lightbox-prev { left: 10px; }
        .ex-lightbox-next { right: 10px; }
        .ex-lightbox-close:hover, .ex-lightbox-nav:hover { background: var(--sk-gold); color: var(--sk-maroon); }
        .ex-lightbox-close:focus-visible, .ex-lightbox-nav:focus-visible { outline: 3px solid #fff; outline-offset: 2px; }
        @media (max-width: 560px) {
            .ex-lightbox-nav { width: 40px; height: 40px; font-size: 24px; }
            .ex-lightbox-prev { left: 4px; }
            .ex-lightbox-next { right: 4px; }
            .ex-lightbox-img { max-height: 64vh; }
        }
'''
rep("    </style>", GALLERY_CSS + "    </style>")

# ---------- 2. Gallery markup: new .jpg files, own shape, clickable ----------
old_grid = '''                <div class="ex-grid ex-grid-3" aria-label="Event photo gallery">
                    <figure class="ex-photo-img">
                        <img src="./images/Rental.png" alt="S&amp;K Venture Signs mobile digital sign trailer for events" loading="lazy">
                        <figcaption>S&amp;K mobile digital sign trailer</figcaption>
                    </figure>
                    <figure class="ex-photo-img">
                        <img src="./images/Candy-Canes-on-Main-Casey-IL.png" alt="Candy Canes on Main event sign trailer in Casey, Illinois" loading="lazy">
                        <figcaption>Candy Canes on Main, Casey, IL</figcaption>
                    </figure>
                    <figure class="ex-photo-img">
                        <img src="./images/Altorfer-CaseyPopcornFestival-Casey-IL.png" alt="Altorfer trailer at the Casey Popcorn Festival in Casey, Illinois" loading="lazy">
                        <figcaption>Altorfer at the Casey Popcorn Festival, Casey, IL</figcaption>
                    </figure>
                    <figure class="ex-photo-img">
                        <img src="./images/HomeTownChristmas-Effingham-IL.png" alt="Home Town Christmas ad in Effingham, Illinois" loading="lazy">
                        <figcaption>Home Town Christmas, Effingham, IL</figcaption>
                    </figure>
                    <figure class="ex-photo-img">
                        <img src="./images/Olney-IL.png" alt="Event sign trailer at an event in Olney, Illinois" loading="lazy">
                        <figcaption>Event in Olney, IL</figcaption>
                    </figure>
                    <figure class="ex-photo-img">
                        <img src="./images/Montrose2.JPEG" alt="10 ft x 20 ft digital sign at the rodeo in Montrose, Illinois" loading="lazy">
                        <figcaption>10 ft x 20 ft sign at the rodeo, Montrose, IL</figcaption>
                    </figure>
                </div>'''

rows = []
for src, out, alt, cap in PHOTOS:
    w, h = sizes[out]
    rows.append(
        '                    <figure class="ex-gallery-item">\n'
        '                        <button type="button" class="ex-gallery-open" aria-label="Open larger photo: ' + cap + '">\n'
        '                            <img src="./images/' + out + '" alt="' + alt + '" width="' + str(w) + '" height="' + str(h) + '" loading="lazy">\n'
        '                        </button>\n'
        '                        <figcaption>' + cap + '</figcaption>\n'
        '                    </figure>'
    )
new_grid = '                <div class="ex-grid ex-grid-3 ex-gallery" aria-label="Event photo gallery">\n' + "\n".join(rows) + "\n                </div>"
rep(old_grid, new_grid)

# ---------- 3. Lightbox pop-up ----------
LIGHTBOX = '''    <div class="ex-lightbox" id="event-gallery-lightbox" role="dialog" aria-modal="true" aria-label="Event photo gallery" hidden>
        <button type="button" class="ex-lightbox-close" aria-label="Close gallery">&times;</button>
        <button type="button" class="ex-lightbox-nav ex-lightbox-prev" aria-label="Previous photo">&#8249;</button>
        <figure class="ex-lightbox-figure">
            <img class="ex-lightbox-img" src="" alt="">
            <figcaption class="ex-lightbox-cap"></figcaption>
            <p class="ex-lightbox-count"></p>
        </figure>
        <button type="button" class="ex-lightbox-nav ex-lightbox-next" aria-label="Next photo">&#8250;</button>
    </div>
    <script>
    (function () {
        var box = document.getElementById('event-gallery-lightbox');
        if (!box) return;
        var buttons = Array.prototype.slice.call(document.querySelectorAll('.ex-gallery-open'));
        var img = box.querySelector('.ex-lightbox-img');
        var cap = box.querySelector('.ex-lightbox-cap');
        var count = box.querySelector('.ex-lightbox-count');
        var last = 0, lastFocus = null;
        function show(i) {
            last = (i + buttons.length) % buttons.length;
            var b = buttons[last];
            var pic = b.querySelector('img');
            img.src = pic.getAttribute('src');
            img.alt = pic.getAttribute('alt');
            cap.textContent = b.parentNode.querySelector('figcaption').textContent;
            count.textContent = (last + 1) + ' of ' + buttons.length;
        }
        function open(i) {
            lastFocus = document.activeElement;
            show(i);
            box.hidden = false;
            document.body.style.overflow = 'hidden';
            box.querySelector('.ex-lightbox-close').focus();
        }
        function close() {
            box.hidden = true;
            img.src = '';
            document.body.style.overflow = '';
            if (lastFocus && lastFocus.focus) lastFocus.focus();
        }
        buttons.forEach(function (b, i) { b.addEventListener('click', function () { open(i); }); });
        box.querySelector('.ex-lightbox-close').addEventListener('click', close);
        box.querySelector('.ex-lightbox-prev').addEventListener('click', function () { show(last - 1); });
        box.querySelector('.ex-lightbox-next').addEventListener('click', function () { show(last + 1); });
        box.addEventListener('click', function (e) { if (e.target === box) close(); });
        document.addEventListener('keydown', function (e) {
            if (box.hidden) return;
            if (e.key === 'Escape') close();
            else if (e.key === 'ArrowLeft') show(last - 1);
            else if (e.key === 'ArrowRight') show(last + 1);
        });
    })();
    </script>
</body>'''
rep("</body>", LIGHTBOX)

assert s.count('class="ex-gallery-open"') == 6
assert "Rental.png" not in s and "Montrose2.JPEG" not in s
assert s.count('id="event-gallery-lightbox"') == 1
open(PAGE, "w", encoding="utf-8").write(s)
print("updated", PAGE, len(s), "bytes")

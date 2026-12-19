# Events & Fairs example page:
# The owner fixed images/Rental.png and images/Montrose2.JPEG (now 800x400).
# Make new small .jpg copies from them and fix the size on the page.

import os
from PIL import Image

PAGE = "events-example.html"
MAX_W = 1200
QUALITY = 82

PHOTOS = [
    ("Rental.png", "Rental.jpg", "./images/Rental.jpg", "1200", "900"),
    ("Montrose2.JPEG", "Montrose2.jpg", "./images/Montrose2.jpg", "1200", "900"),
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
    size = Image.open(out).size
    print("image", os.path.basename(out), size, os.path.getsize(out), "bytes")
    return size


s = open(PAGE, encoding="utf-8").read()

for src, out, url, old_w, old_h in PHOTOS:
    w, h = make_small(os.path.join("images", src), os.path.join("images", out))
    old = '<img src="' + url + '" alt="'
    i = s.index(old)
    end = s.index(">", i)
    tag = s[i:end + 1]
    assert 'width="' + old_w + '" height="' + old_h + '"' in tag, tag
    new_tag = (
        tag.replace('src="' + url + '"', 'src="' + url + '?v=2"', 1)
           .replace('width="' + old_w + '" height="' + old_h + '"',
                    'width="' + str(w) + '" height="' + str(h) + '"', 1)
    )
    s = s.replace(tag, new_tag, 1)
    print("tag", new_tag)

assert s.count('./images/Rental.jpg?v=2') == 1
assert s.count('./images/Montrose2.jpg?v=2') == 1
assert s.count('width="800" height="400"') == 6

open(PAGE, "w", encoding="utf-8").write(s)
print("done")

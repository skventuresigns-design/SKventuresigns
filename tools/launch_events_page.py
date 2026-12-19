# Launch the Events & Fairs page:
# 1. Make events-and-fairs.html from events-example.html (remove preview badge and noindex, new URL).
# 2. Add a link to the new page inside the Digital Sign Rental card on Services.html.
# 3. Add the new page to sitemap.xml.

NEW_URL = "https://skventuresigns.com/events-and-fairs.html"

# ---------- 1. events-and-fairs.html ----------
s = open("events-example.html", encoding="utf-8").read()


def rep(old, new, count=1):
    global s
    assert s.count(old) == count, (s.count(old), old[:90])
    s = s.replace(old, new)


# Remove the noindex robots tag
rep('    <meta name="robots" content="noindex, nofollow">\n', "")

# Remove the fixed example badge (markup and CSS)
rep(
    '<body class="light-mode">\n    <div class="example-badge">EXAMPLE PREVIEW &mdash; Events &amp; Fairs page</div>\n\n',
    '<body class="light-mode">\n\n',
)
rep(
    "        /* ===== Example preview additions ===== */\n"
    "        .example-badge {\n"
    "            position: fixed;\n"
    "            right: 14px;\n"
    "            bottom: 14px;\n"
    "            z-index: 2000;\n"
    "            background: #FFC627;\n"
    "            color: #3E0100;\n"
    "            font-weight: 800;\n"
    "            font-size: 12px;\n"
    "            padding: 9px 16px;\n"
    "            border-radius: 999px;\n"
    "            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);\n"
    "        }\n",
    "        /* ===== Events page additions ===== */\n",
)

# New live URL in canonical, OG and schema code
old_url = "https://skventuresigns.com/events-example.html"
assert s.count(old_url) == 6, s.count(old_url)
s = s.replace(old_url, NEW_URL)

assert "noindex" not in s
assert "example-badge" not in s
assert "events-example" not in s
open("events-and-fairs.html", "w", encoding="utf-8").write(s)
print("wrote events-and-fairs.html", len(s), "chars")

# ---------- 2. Services.html link ----------
v = open("Services.html", encoding="utf-8").read()

CSS_ANCHOR = (
    "        .innovative-card-desc {\n"
    "            font-family: 'Poppins', sans-serif;\n"
    "            font-size: 15px;\n"
    "            color: #fff;\n"
    "            line-height: 1.6;\n"
    "        }\n"
)
CSS_NEW = CSS_ANCHOR + '''        .innovative-card-link {
            display: inline-block;
            margin-top: 16px;
            align-self: flex-start;
            background-color: var(--sk-gold);
            color: var(--sk-maroon);
            font-family: "Open Sans", Arial, sans-serif;
            font-weight: 800;
            font-size: 13px;
            letter-spacing: 0.5px;
            text-transform: uppercase;
            text-decoration: none;
            padding: 12px 22px;
            border-radius: 999px;
            transition: transform 0.2s, opacity 0.2s;
        }
        .innovative-card-link:hover { transform: translateY(-2px); opacity: 0.92; }
'''
assert v.count(CSS_ANCHOR) == 1
v = v.replace(CSS_ANCHOR, CSS_NEW)

CARD_OLD = (
    '                            <h3 class="innovative-card-title">Digital Sign Rental</h3>\n'
    '                            <p class="innovative-card-desc">We offer flexible rental options for high-quality digital displays, ensuring businesses can reach their target audience effectively without long-term commitments.</p>\n'
)
CARD_NEW = CARD_OLD + (
    '                            <p class="innovative-card-desc" style="margin-top: 12px;">Planning a festival, fair, party, or other event? We rent mobile digital sign trailers with prices by the day.</p>\n'
    '                            <a class="innovative-card-link" href="./events-and-fairs.html">Events &amp; Fairs Rentals</a>\n'
)
assert v.count(CARD_OLD) == 1
v = v.replace(CARD_OLD, CARD_NEW)

assert v.count("events-and-fairs.html") == 1
open("Services.html", "w", encoding="utf-8").write(v)
print("updated Services.html")

# ---------- 3. sitemap.xml ----------
m = open("sitemap.xml", encoding="utf-8").read()
OLD = '  <url><loc>https://skventuresigns.com/Services.html</loc><lastmod>2026-12-18</lastmod></url>\n'
NEW = OLD + '  <url><loc>' + NEW_URL + '</loc><lastmod>2026-12-19</lastmod></url>\n'
assert m.count(OLD) == 1
m = m.replace(OLD, NEW)
assert m.count("events-and-fairs.html") == 1
open("sitemap.xml", "w", encoding="utf-8").write(m)
print("updated sitemap.xml")

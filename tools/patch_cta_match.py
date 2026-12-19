# Match the CTA section above the footer on both pages.
#
# Home page (index.html):
#  - Light mode background stays rgb(69, 123, 157).
#  - Dark mode background becomes rgb(0, 0, 255), the same as the Events page dark mode.
#  - Button gets the Events page button look: gold background with red (maroon) letters.
#    Hover: red (maroon) background with white letters, same as the Events page light mode.
#    In dark mode hover: black with white letters, same as the Events page dark mode.
#
# Events page (events-and-fairs.html):
#  - Light mode background changes from rgb(33, 158, 188) to rgb(69, 123, 157),
#    the same as the home page light mode.
#  - Dark mode background stays rgb(0, 0, 255).

# ---------- 1. index.html ----------
s = open("index.html", encoding="utf-8").read()

# CSS for the CTA section and its button, added after the .btn-outline rules.
OLD_CSS = (
    "        .dark-mode .btn-outline { color: var(--sk-gold); border-color: var(--sk-gold); }\n"
)
NEW_CSS = (
    "        .dark-mode .btn-outline { color: var(--sk-gold); border-color: var(--sk-gold); }\n"
    "\n"
    "        /* CTA section above the footer (matched to the Events page) */\n"
    "        .home-cta { background-color: rgb(69, 123, 157); transition: background-color 0.3s ease; }\n"
    "        .dark-mode .home-cta { background-color: rgb(0, 0, 255); }\n"
    "        .home-cta-btn { display: inline-flex; align-items: center; justify-content: center; gap: 8px; font-family: 'Open Sans', Arial, sans-serif; font-weight: 700; text-transform: uppercase; letter-spacing: 0.5px; font-size: 14px; padding: 15px 30px; border-radius: 999px; text-decoration: none; background: var(--sk-gold); color: var(--sk-maroon); border: 2px solid var(--sk-gold); transition: background-color 0.2s, color 0.2s, border-color 0.2s, transform 0.2s; }\n"
    "        .home-cta-btn:hover { background: var(--sk-maroon); border-color: var(--sk-maroon); color: #ffffff; transform: translateY(-2px); }\n"
    "        .dark-mode .home-cta-btn:hover { background: #000000; border-color: #000000; color: #ffffff; }\n"
)
assert s.count(OLD_CSS) == 1
s = s.replace(OLD_CSS, NEW_CSS)

# Section markup: use the class instead of the fixed inline color.
OLD_SEC = '    <section class="py-20 text-center text-white" style="background-color: rgb(69,123,157);">\n'
NEW_SEC = '    <section class="py-20 text-center text-white home-cta">\n'
assert s.count(OLD_SEC) == 1
s = s.replace(OLD_SEC, NEW_SEC)

# Button markup: use the Events page button style.
OLD_BTN = '            <a href="mailto:Scott.Robinson@skventuresigns.com" class="inline-block bg-white text-blue-900 px-14 py-4 rounded-full font-black uppercase tracking-widest shadow-2xl border-4 border-blue-900">Request A Quote</a>\n'
NEW_BTN = '            <a href="mailto:Scott.Robinson@skventuresigns.com" class="home-cta-btn">Request A Quote</a>\n'
assert s.count(OLD_BTN) == 1
s = s.replace(OLD_BTN, NEW_BTN)

open("index.html", "w", encoding="utf-8").write(s)
print("updated index.html")

# ---------- 2. events-and-fairs.html ----------
e = open("events-and-fairs.html", encoding="utf-8").read()
OLD_BG = "            background-color: rgb(33, 158, 188); /* Mapped explicitly to bright mode request */\n"
NEW_BG = "            background-color: rgb(69, 123, 157); /* Same as the home page light mode */\n"
assert e.count(OLD_BG) == 1
e = e.replace(OLD_BG, NEW_BG)
assert "background-color: rgb(0, 0, 255);" in e
open("events-and-fairs.html", "w", encoding="utf-8").write(e)
print("updated events-and-fairs.html")

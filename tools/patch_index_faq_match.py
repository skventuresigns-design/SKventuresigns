# 1. index.html: make the FAQ boxes match the Events & Fairs page style.
#    Light mode: black box, thin gold border all around, white letters, gold triangle marker on the left.
#    Dark mode: maroon box, thin gold border, white letters, gold triangle marker on the left.
#    Remove the thick left bar, the glow shadow and the plus/minus sign.
# 2. events-and-fairs.html: close the first question so all questions start closed.

# ---------- 1. index.html ----------
s = open("index.html", encoding="utf-8").read()

OLD_CSS = (
    "        .faq-item { background: #000000; border: 2px solid var(--sk-maroon); border-left: 8px solid var(--sk-maroon); border-radius: 16px; margin-bottom: 14px; box-shadow: 0 4px 16px rgba(62, 1, 0, 0.5); }\n"
    "        .faq-item summary { cursor: pointer; padding: 18px 56px 18px 22px; font-weight: 600; font-size: 17px; list-style: none; position: relative; color: var(--sk-gold); }\n"
    "        .dark-mode .faq-item summary { color: var(--sk-maroon); }\n"
    "        .faq-item summary::-webkit-details-marker { display: none; }\n"
    '        .faq-item summary::after { content: "+"; position: absolute; right: 22px; top: 50%; transform: translateY(-50%); font-size: 26px; font-weight: 700; color: var(--sk-gold); }\n'
    '        .faq-item[open] summary::after { content: "\\2212"; }\n'
    "        .faq-item p { padding: 0 22px 20px; margin: 0; font-size: 15px; line-height: 1.7; color: var(--sk-gold); }\n"
    "        .dark-mode .faq-item { background: #ffffff; border: 2px solid var(--sk-gold); border-left: 8px solid var(--sk-gold); box-shadow: 0 4px 16px rgba(255, 198, 39, 0.55); }\n"
    "        .dark-mode .faq-item summary::after { color: var(--sk-maroon); }\n"
    "        .dark-mode .faq-item p { color: var(--sk-maroon); }\n"
)
NEW_CSS = (
    "        .faq-item { background: #000000; border: 2px solid var(--sk-gold); border-radius: 16px; margin-bottom: 12px; overflow: hidden; }\n"
    "        .faq-item summary { cursor: pointer; padding: 16px 22px; font-weight: 700; font-size: 16.5px; line-height: 1.45; color: #ffffff; }\n"
    "        .faq-item summary::marker { color: var(--sk-gold); }\n"
    "        .faq-item p { padding: 0 22px 18px; margin: 0; font-size: 15.5px; line-height: 1.7; color: #ffffff; }\n"
    "        .dark-mode .faq-item { background: var(--sk-maroon); border-color: rgba(255, 198, 39, 0.4); }\n"
    "        .dark-mode .faq-item p { color: rgba(255, 255, 255, 0.92); }\n"
)
assert s.count(OLD_CSS) == 1
s = s.replace(OLD_CSS, NEW_CSS)

# Remove the gold line under the FAQ heading (the Events page has no line).
OLD_H2 = (
    '            <h2 class="intro-title text-center mb-3" style="font-size: 38px;">Frequently Asked Questions</h2>\n'
    '            <div class="gold-rule" style="margin: 0 auto 36px;"></div>\n'
)
NEW_H2 = '            <h2 class="intro-title text-center mb-3" style="font-size: 38px; margin-bottom: 36px;">Frequently Asked Questions</h2>\n'
assert s.count(OLD_H2) == 1
s = s.replace(OLD_H2, NEW_H2)

# All 13 questions must start closed.
assert s.count('<details class="faq-item">') == 13
assert '<details class="faq-item" open' not in s

open("index.html", "w", encoding="utf-8").write(s)
print("updated index.html")

# ---------- 2. events-and-fairs.html ----------
e = open("events-and-fairs.html", encoding="utf-8").read()
OLD = "                    <details open>\n"
assert e.count(OLD) == 1
e = e.replace(OLD, "                    <details>\n")
assert "<details open" not in e
assert e.count("<details>") == 8
open("events-and-fairs.html", "w", encoding="utf-8").write(e)
print("updated events-and-fairs.html")

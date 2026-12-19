# index.html:
# Frequently Asked Questions boxes.
# Light mode: white page stays; boxes gold background, black letters, black border, red left shadow kept.
# Dark mode: dark page stays; boxes white background, yellow border and shadow kept,
#            question letters gold, answer letters black.

PAGE = "index.html"
s = open(PAGE, encoding="utf-8").read()


def rep(old, new, count=1):
    global s
    assert s.count(old) == count, (s.count(old), old[:90])
    s = s.replace(old, new)


# Light mode box colors
rep(
    "        .faq-item { background: var(--card-bg); border: 2px solid var(--sk-gold); border-left: 8px solid var(--sk-maroon); border-radius: 16px; margin-bottom: 14px; box-shadow: 0 4px 14px rgba(0,0,0,.08); }\n",
    "        .faq-item { background: var(--sk-gold); border: 2px solid #000000; border-left: 8px solid var(--sk-maroon); border-radius: 16px; margin-bottom: 14px; box-shadow: 0 4px 14px rgba(0,0,0,.08); }\n",
)
rep(
    "        .faq-item summary { cursor: pointer; padding: 18px 56px 18px 22px; font-weight: 600; font-size: 17px; list-style: none; position: relative; color: var(--sk-maroon); }\n",
    "        .faq-item summary { cursor: pointer; padding: 18px 56px 18px 22px; font-weight: 600; font-size: 17px; list-style: none; position: relative; color: #000000; }\n",
)
rep(
    '        .faq-item summary::after { content: "+"; position: absolute; right: 22px; top: 50%; transform: translateY(-50%); font-size: 26px; font-weight: 700; color: var(--sk-nav-gold); }\n',
    '        .faq-item summary::after { content: "+"; position: absolute; right: 22px; top: 50%; transform: translateY(-50%); font-size: 26px; font-weight: 700; color: #000000; }\n',
)

# Answer letters black in both modes; dark mode box white, question letters and plus sign gold.
rep(
    "        .faq-item p { padding: 0 22px 20px; margin: 0; font-size: 15px; line-height: 1.7; }\n",
    "        .faq-item p { padding: 0 22px 20px; margin: 0; font-size: 15px; line-height: 1.7; color: #000000; }\n"
    "        .dark-mode .faq-item { background: #ffffff; }\n"
    "        .dark-mode .faq-item summary::after { color: var(--sk-gold); }\n"
    "        .dark-mode .faq-item p { color: #000000; }\n",
)

assert s.count(".faq-item { background: var(--sk-gold); border: 2px solid #000000;") == 1
assert s.count(".dark-mode .faq-item { background: #ffffff; }") == 1
assert s.count(".dark-mode .faq-item p { color: #000000; }") == 1

open(PAGE, "w", encoding="utf-8").write(s)
print("done")

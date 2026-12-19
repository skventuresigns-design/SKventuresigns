# index.html:
# Dark mode FAQ boxes: keep the yellow border (and red left bar). Only the background is white.

PAGE = "index.html"
s = open(PAGE, encoding="utf-8").read()

OLD = "        .dark-mode .faq-item { background: #ffffff; }\n"
NEW = (
    "        .dark-mode .faq-item { background: #ffffff; border: 2px solid var(--sk-gold);"
    " border-left: 8px solid var(--sk-maroon); }\n"
)
assert s.count(OLD) == 1
s = s.replace(OLD, NEW)

assert s.count("border-left: 8px solid var(--sk-maroon); }\n        .dark-mode .faq-item summary::after") == 1

open(PAGE, "w", encoding="utf-8").write(s)
print("done")

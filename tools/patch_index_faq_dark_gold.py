# index.html:
# Dark mode FAQ boxes only.
# Box border and shadow: gold. Letters inside the boxes (question, answer, plus/minus): red.
# Light mode is not changed.

PAGE = "index.html"
s = open(PAGE, encoding="utf-8").read()


def rep(old, new, count=1):
    global s
    assert s.count(old) == count, (s.count(old), old[:90])
    s = s.replace(old, new)


rep(
    "        .dark-mode .faq-item summary { color: var(--sk-gold); }\n",
    "        .dark-mode .faq-item summary { color: var(--sk-maroon); }\n",
)
rep(
    "        .dark-mode .faq-item { background: #ffffff; border: 2px solid var(--sk-gold); border-left: 8px solid var(--sk-maroon); }\n",
    "        .dark-mode .faq-item { background: #ffffff; border: 2px solid var(--sk-gold); border-left: 8px solid var(--sk-gold); box-shadow: 0 4px 16px rgba(255, 198, 39, 0.55); }\n",
)
rep(
    "        .dark-mode .faq-item summary::after { color: var(--sk-gold); }\n",
    "        .dark-mode .faq-item summary::after { color: var(--sk-maroon); }\n",
)
rep(
    "        .dark-mode .faq-item p { color: #000000; }\n",
    "        .dark-mode .faq-item p { color: var(--sk-maroon); }\n",
)

assert s.count(".dark-mode .faq-item { background: #ffffff; border: 2px solid var(--sk-gold); border-left: 8px solid var(--sk-gold); box-shadow: 0 4px 16px rgba(255, 198, 39, 0.55); }") == 1
assert s.count(".dark-mode .faq-item p { color: var(--sk-maroon); }") == 1

open(PAGE, "w", encoding="utf-8").write(s)
print("done")

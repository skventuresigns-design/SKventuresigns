# index.html:
# Light mode FAQ boxes only.
# Box border and shadow: red. Box background: black. Letters inside the boxes (question, answer, plus/minus): gold.
# Dark mode is not changed.

PAGE = "index.html"
s = open(PAGE, encoding="utf-8").read()


def rep(old, new, count=1):
    global s
    assert s.count(old) == count, (s.count(old), old[:90])
    s = s.replace(old, new)


rep(
    "        .faq-item { background: var(--sk-gold); border: 2px solid #000000; border-left: 8px solid var(--sk-maroon); border-radius: 16px; margin-bottom: 14px; box-shadow: 0 4px 14px rgba(0,0,0,.08); }\n",
    "        .faq-item { background: #000000; border: 2px solid var(--sk-maroon); border-left: 8px solid var(--sk-maroon); border-radius: 16px; margin-bottom: 14px; box-shadow: 0 4px 16px rgba(62, 1, 0, 0.5); }\n",
)
rep(
    "        .faq-item summary { cursor: pointer; padding: 18px 56px 18px 22px; font-weight: 600; font-size: 17px; list-style: none; position: relative; color: #000000; }\n",
    "        .faq-item summary { cursor: pointer; padding: 18px 56px 18px 22px; font-weight: 600; font-size: 17px; list-style: none; position: relative; color: var(--sk-gold); }\n",
)
rep(
    '        .faq-item summary::after { content: "+"; position: absolute; right: 22px; top: 50%; transform: translateY(-50%); font-size: 26px; font-weight: 700; color: #000000; }\n',
    '        .faq-item summary::after { content: "+"; position: absolute; right: 22px; top: 50%; transform: translateY(-50%); font-size: 26px; font-weight: 700; color: var(--sk-gold); }\n',
)
rep(
    "        .faq-item p { padding: 0 22px 20px; margin: 0; font-size: 15px; line-height: 1.7; color: #000000; }\n",
    "        .faq-item p { padding: 0 22px 20px; margin: 0; font-size: 15px; line-height: 1.7; color: var(--sk-gold); }\n",
)

assert s.count(".faq-item { background: #000000; border: 2px solid var(--sk-maroon);") == 1
assert s.count(".dark-mode .faq-item { background: #ffffff; border: 2px solid var(--sk-gold);") == 1

open(PAGE, "w", encoding="utf-8").write(s)
print("done")

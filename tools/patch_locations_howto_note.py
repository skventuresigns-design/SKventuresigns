# Locations.html:
# Fix the format note inside the How to Book card in dark mode: white text on the black card.

PAGE = "Locations.html"
s = open(PAGE, encoding="utf-8").read()


def rep(old, new, count=1):
    global s
    assert s.count(old) == count, (s.count(old), old[:80])
    s = s.replace(old, new)


rep(
    "        .dark-mode .howto-card .howto-note { color: #111111; background-color: rgba(0, 0, 0, 0.07); }\n",
    "        .dark-mode .howto-card .howto-note { color: #ffffff; background-color: rgba(255, 255, 255, 0.09); }\n",
)
rep(
    "        .dark-mode .howto-card .howto-note strong { color: #8a5a00; }\n",
    "        .dark-mode .howto-card .howto-note strong { color: var(--sk-gold); }\n",
)

assert s.count("background-color: rgba(255, 255, 255, 0.09)") == 1
assert s.count(".dark-mode .howto-card .howto-note strong { color: var(--sk-gold); }") == 1

open(PAGE, "w", encoding="utf-8").write(s)
print("done")

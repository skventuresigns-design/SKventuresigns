# events-example.html:
# Light mode only: Events & Fairs Questions band = white background.
# The question boxes = black background with white letters.
# Dark mode stays as it is.

PAGE = "events-example.html"
s = open(PAGE, encoding="utf-8").read()

OLD = "        body:not(.dark-mode) .ex-band-maroon.ex-black-band { background-color: #000000; }\n"
NEW = (
    "        body:not(.dark-mode) .ex-band-maroon.ex-black-band { background-color: #ffffff; }\n"
    "        body:not(.dark-mode) .ex-band-maroon.ex-black-band .ex-h2 { color: var(--sk-maroon); }\n"
    "        body:not(.dark-mode) .ex-band-maroon.ex-black-band .ex-faq details { background-color: #000000; border-color: var(--sk-gold); }\n"
    "        body:not(.dark-mode) .ex-band-maroon.ex-black-band .ex-faq summary { color: #ffffff; }\n"
    "        body:not(.dark-mode) .ex-band-maroon.ex-black-band .ex-faq .ex-answer { color: #ffffff; }\n"
)
assert s.count(OLD) == 1
s = s.replace(OLD, NEW)

assert s.count("ex-black-band .ex-faq details { background-color: #000000;") == 1
assert s.count("ex-black-band .ex-faq summary { color: #ffffff; }") == 1

open(PAGE, "w", encoding="utf-8").write(s)
print("done")

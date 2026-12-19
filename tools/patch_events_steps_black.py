# events-example.html:
# Light mode only: make the "How Event Sign Rentals Work" band background black.
# Everything else in that band stays the same.

PAGE = "events-example.html"
s = open(PAGE, encoding="utf-8").read()

OLD = "        body:not(.dark-mode) .ex-band-blue { background-color: var(--sk-maroon); }\n"
NEW = "        body:not(.dark-mode) .ex-band-blue { background-color: #000000; }\n"
assert s.count(OLD) == 1
s = s.replace(OLD, NEW)

assert s.count("body:not(.dark-mode) .ex-band-blue { background-color: #000000; }") == 1

open(PAGE, "w", encoding="utf-8").write(s)
print("done")

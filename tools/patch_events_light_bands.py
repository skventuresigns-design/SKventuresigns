# events-example.html:
# Light mode only color changes. Dark mode stays as it is.
# 1. Sizes and Prices: the 3 boxes are white with black and gold letters.
# 2. How Event Sign Rentals Work: blue band becomes red, heading letters gold. 4 boxes stay the same.
# 3. What to Know Before You Book: white band becomes red, heading letters gold.
# 4. Events & Fairs Questions: red band becomes black.

PAGE = "events-example.html"
s = open(PAGE, encoding="utf-8").read()


def rep(old, new, count=1):
    global s
    assert s.count(old) == count, (s.count(old), old[:90])
    s = s.replace(old, new)


# Markup: add a marker class to the What to Know band and the FAQ band.
rep(
    '    <div class="ex-band ex-band-light">\n'
    '        <div class="ex-inner">\n'
    '            <section class="ex-section" id="what-to-know">',
    '    <div class="ex-band ex-band-light ex-red-band">\n'
    '        <div class="ex-inner">\n'
    '            <section class="ex-section" id="what-to-know">',
)
rep(
    '    <div class="ex-band ex-band-maroon">\n'
    '        <div class="ex-inner">\n'
    '            <section class="ex-section" id="faq">',
    '    <div class="ex-band ex-band-maroon ex-black-band">\n'
    '        <div class="ex-inner">\n'
    '            <section class="ex-section" id="faq">',
)

# CSS: light mode only rules, added after the existing band rules.
CSS_ANCHOR = "        .ex-band-blue .ex-steps p { color: #222; }\n"
CSS_NEW = CSS_ANCHOR + '''        /* Light mode only: Prices, Steps, What to Know and FAQ band colors */
        body:not(.dark-mode) .ex-band-maroon .ex-card {
            background-color: #ffffff;
            border-color: var(--sk-gold);
            box-shadow: 0 8px 22px rgba(0, 0, 0, 0.18);
        }
        body:not(.dark-mode) .ex-band-maroon .ex-card h3 { color: #b8860b; }
        body:not(.dark-mode) .ex-band-maroon .ex-card .ex-price { color: #111111; }
        body:not(.dark-mode) .ex-band-maroon .ex-card .ex-price small { color: #333333; }
        body:not(.dark-mode) .ex-band-maroon .ex-card p { color: #222222; }
        body:not(.dark-mode) .ex-band-maroon .ex-card a { color: #8a5a00; }
        body:not(.dark-mode) .ex-band-blue { background-color: var(--sk-maroon); }
        body:not(.dark-mode) .ex-band-blue .ex-h2 { color: var(--sk-gold); }
        body:not(.dark-mode) .ex-band-light.ex-red-band { background-color: var(--sk-maroon); color: #ffffff; }
        body:not(.dark-mode) .ex-band-light.ex-red-band .ex-h2 { color: var(--sk-gold); }
        body:not(.dark-mode) .ex-band-light.ex-red-band .ex-lead { color: #ffffff; }
        body:not(.dark-mode) .ex-band-maroon.ex-black-band { background-color: #000000; }
'''
rep(CSS_ANCHOR, CSS_NEW)

assert s.count("ex-red-band") == 4
assert s.count("ex-black-band") == 2
assert s.count("body:not(.dark-mode) .ex-band-blue { background-color") == 1

open(PAGE, "w", encoding="utf-8").write(s)
print("done")

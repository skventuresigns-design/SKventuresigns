# events-example.html:
# Dark mode only. Light mode stays as it is.
# 1. Sign Sizes and Prices: only the box background becomes black.
# 2. How Event Sign Rentals Work: blue band background becomes black.
# 3. What to Know Before You Book: band background becomes red, the boxes background becomes black.
# 4. Events & Fairs Questions: band background becomes black, the boxes background becomes red.
# 5. Ready to Book Your Event Sign?: all 3 buttons gold with red letters; hover black with white letters.

PAGE = "events-example.html"
s = open(PAGE, encoding="utf-8").read()


def rep(old, new, count=1):
    global s
    assert s.count(old) == count, (s.count(old), old[:90])
    s = s.replace(old, new)


ANCHOR = "        @media (max-width: 768px) {\n            .ex-band { padding: 48px 0; }\n        }\n"
DARK_CSS = '''        /* Dark mode: band, box and CTA button colors */
        .dark-mode .ex-band-maroon .ex-card { background-color: #000000; }
        .dark-mode .ex-band-blue { background-color: #000000; }
        .dark-mode .ex-band-light.ex-red-band { background-color: var(--sk-maroon); }
        .dark-mode .ex-band-light.ex-red-band .ex-card { background-color: #000000; }
        .dark-mode .ex-band-maroon.ex-black-band { background-color: #000000; }
        .dark-mode .ex-band-maroon.ex-black-band .ex-faq details { background-color: var(--sk-maroon); }
        .dark-mode .services-cta-section .ex-btn-primary,
        .dark-mode .services-cta-section .ex-btn-outline {
            background-color: var(--sk-gold);
            border-color: var(--sk-gold);
            color: var(--sk-maroon);
        }
        .dark-mode .services-cta-section .ex-btn-primary:hover,
        .dark-mode .services-cta-section .ex-btn-outline:hover {
            background-color: #000000;
            border-color: #000000;
            color: #ffffff;
            opacity: 1;
        }
'''
rep(ANCHOR, DARK_CSS + ANCHOR)

assert s.count(".dark-mode .ex-band-maroon .ex-card { background-color: #000000; }") == 1
assert s.count(".dark-mode .ex-band-blue { background-color: #000000; }") == 1
assert s.count(".dark-mode .ex-band-light.ex-red-band .ex-card { background-color: #000000; }") == 1
assert s.count(".dark-mode .ex-band-maroon.ex-black-band .ex-faq details { background-color: var(--sk-maroon); }") == 1
assert s.count(".dark-mode .services-cta-section .ex-btn-primary:hover,") == 1

open(PAGE, "w", encoding="utf-8").write(s)
print("done")

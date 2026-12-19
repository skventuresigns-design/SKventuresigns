# events-example.html:
# Light mode only. Dark mode stays as it is.
# 1. "How Event Sign Rentals Work": band background white, the 4 boxes black with white letters.
# 2. "Ready to Book Your Event Sign?": all 3 buttons yellow background (like the first button).
#    On hover each button is red with white letters.

PAGE = "events-example.html"
s = open(PAGE, encoding="utf-8").read()


def rep(old, new, count=1):
    global s
    assert s.count(old) == count, (s.count(old), old[:90])
    s = s.replace(old, new)


# 1. Steps band
OLD_STEPS = (
    "        body:not(.dark-mode) .ex-band-blue { background-color: #000000; }\n"
    "        body:not(.dark-mode) .ex-band-blue .ex-h2 { color: var(--sk-gold); }\n"
)
NEW_STEPS = (
    "        body:not(.dark-mode) .ex-band-blue { background-color: #ffffff; }\n"
    "        body:not(.dark-mode) .ex-band-blue .ex-h2 { color: var(--sk-maroon); }\n"
    "        body:not(.dark-mode) .ex-band-blue .ex-steps li { background-color: #000000; border-color: var(--sk-gold); }\n"
    "        body:not(.dark-mode) .ex-band-blue .ex-steps h3 { color: #ffffff; }\n"
    "        body:not(.dark-mode) .ex-band-blue .ex-steps p { color: #ffffff; }\n"
)
rep(OLD_STEPS, NEW_STEPS)

# 2. CTA buttons: add light mode rules after the existing band rules.
ANCHOR = "        body:not(.dark-mode) .ex-band-maroon.ex-black-band .ex-faq .ex-answer { color: #ffffff; }\n"
NEW_BTNS = ANCHOR + '''        body:not(.dark-mode) .services-cta-section .ex-btn-primary {
            background-color: var(--sk-gold);
            border-color: var(--sk-gold);
            color: var(--sk-maroon);
        }
        body:not(.dark-mode) .services-cta-section .ex-btn-outline {
            background-color: var(--sk-gold);
            border-color: var(--sk-gold);
            color: var(--sk-maroon);
        }
        body:not(.dark-mode) .services-cta-section .ex-btn-primary:hover,
        body:not(.dark-mode) .services-cta-section .ex-btn-outline:hover {
            background-color: var(--sk-maroon);
            border-color: var(--sk-maroon);
            color: #ffffff;
            transform: translateY(-2px);
            opacity: 1;
        }
'''
rep(ANCHOR, NEW_BTNS)

assert s.count("body:not(.dark-mode) .ex-band-blue { background-color: #ffffff; }") == 1
assert s.count("body:not(.dark-mode) .ex-band-blue .ex-steps li { background-color: #000000;") == 1
assert s.count("body:not(.dark-mode) .services-cta-section .ex-btn-primary:hover,") == 1

open(PAGE, "w", encoding="utf-8").write(s)
print("done")

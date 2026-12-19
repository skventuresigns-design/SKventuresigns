# Locations.html:
# How to Book card: black and white contrast in light and dark mode.
# Light mode: white card, gold border, black step boxes with white letters.
# Dark mode: black card, gold border, white step boxes with black letters.

PAGE = "Locations.html"
s = open(PAGE, encoding="utf-8").read()


def rep(old, new, count=1):
    global s
    assert s.count(old) == count, (s.count(old), old[:80])
    s = s.replace(old, new)


CSS_ANCHOR = '    </style>\n<script type="application/ld+json">'
CSS_NEW = '''        /* How to Book card: black and white swap for light and dark mode */
        .howto-card {
            background-color: #ffffff;
            color: #111111;
            border: 2px solid var(--sk-gold);
            box-shadow: 0 12px 30px rgba(0, 0, 0, 0.18);
            transition: background-color 0.3s ease, color 0.3s ease, border-color 0.3s ease;
        }
        .howto-card .howto-kicker { color: var(--sk-maroon); }
        .howto-card .howto-h2 { color: var(--sk-maroon); }
        .howto-card .howto-lead { color: #222222; }
        .howto-card .howto-lead a { color: #8a5a00 !important; }
        .howto-card .howto-steps li {
            background-color: #000000;
            border-color: rgba(255, 198, 39, 0.55);
        }
        .howto-card .howto-steps h3 { color: #ffffff; }
        .howto-card .howto-steps p { color: rgba(255, 255, 255, 0.88); }
        .howto-card .howto-num { background-color: var(--sk-gold); color: var(--sk-maroon); }
        .howto-card .howto-note { color: #222222; background-color: rgba(0, 0, 0, 0.06); }
        .howto-card .howto-note strong { color: #8a5a00; }
        .howto-card .howto-btn-primary { background-color: var(--sk-gold); color: var(--sk-maroon); }
        .howto-card .howto-btn-outline { border-color: var(--sk-maroon); color: var(--sk-maroon); }
        .howto-card .howto-btn-outline:hover { background-color: var(--sk-maroon); color: #ffffff; }

        .dark-mode .howto-card {
            background-color: #000000;
            color: #ffffff;
            border-color: var(--sk-gold);
            box-shadow: 0 12px 30px rgba(0, 0, 0, 0.45);
        }
        .dark-mode .howto-card .howto-kicker { color: var(--sk-gold); }
        .dark-mode .howto-card .howto-h2 { color: #ffffff; }
        .dark-mode .howto-card .howto-lead { color: rgba(255, 255, 255, 0.9); }
        .dark-mode .howto-card .howto-lead a { color: var(--sk-gold) !important; }
        .dark-mode .howto-card .howto-steps li {
            background-color: #ffffff;
            border-color: rgba(255, 198, 39, 0.85);
        }
        .dark-mode .howto-card .howto-steps h3 { color: #111111; }
        .dark-mode .howto-card .howto-steps p { color: rgba(0, 0, 0, 0.85); }
        .dark-mode .howto-card .howto-num { background-color: var(--sk-gold); color: var(--sk-maroon); }
        .dark-mode .howto-card .howto-note { color: #111111; background-color: rgba(0, 0, 0, 0.07); }
        .dark-mode .howto-card .howto-note strong { color: #8a5a00; }
        .dark-mode .howto-card .howto-btn-outline { border-color: var(--sk-gold); color: var(--sk-gold); }
        .dark-mode .howto-card .howto-btn-outline:hover { background-color: var(--sk-gold); color: var(--sk-maroon); }
''' + CSS_ANCHOR
rep(CSS_ANCHOR, CSS_NEW)

assert s.count("black and white swap for light and dark mode") == 1
assert s.count('class="howto-card"') == 1

open(PAGE, "w", encoding="utf-8").write(s)
print("done")

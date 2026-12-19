# Locations.html:
# Light mode only: How to Book card = maroon background, gold border, white and gold letters.
# The 4 step boxes inside = white background with black letters.
# Dark mode rules are not changed.

PAGE = "Locations.html"
s = open(PAGE, encoding="utf-8").read()

START = "        /* How to Book card: black and white swap for light and dark mode */\n"
END = "        .dark-mode .howto-card {\n"
i = s.index(START)
j = s.index(END)
assert i < j

NEW_LIGHT = '''        /* How to Book card: light mode (maroon card, white step boxes) and dark mode */
        .howto-card {
            background-color: var(--sk-maroon);
            color: #ffffff;
            border: 2px solid var(--sk-gold);
            box-shadow: 0 12px 30px rgba(0, 0, 0, 0.25);
            transition: background-color 0.3s ease, color 0.3s ease, border-color 0.3s ease;
        }
        .howto-card .howto-kicker { color: var(--sk-gold); }
        .howto-card .howto-h2 { color: #ffffff; }
        .howto-card .howto-lead { color: rgba(255, 255, 255, 0.9); }
        .howto-card .howto-lead a { color: var(--sk-gold) !important; }
        .howto-card .howto-steps li {
            background-color: #ffffff;
            border-color: rgba(255, 198, 39, 0.85);
        }
        .howto-card .howto-steps h3 { color: #111111; }
        .howto-card .howto-steps p { color: rgba(0, 0, 0, 0.85); }
        .howto-card .howto-num { background-color: var(--sk-gold); color: var(--sk-maroon); }
        .howto-card .howto-note { color: #ffffff; background-color: rgba(0, 0, 0, 0.2); }
        .howto-card .howto-note strong { color: var(--sk-gold); }
        .howto-card .howto-btn-primary { background-color: var(--sk-gold); color: var(--sk-maroon); }
        .howto-card .howto-btn-outline { border-color: var(--sk-gold); color: var(--sk-gold); }
        .howto-card .howto-btn-outline:hover { background-color: var(--sk-gold); color: var(--sk-maroon); }

'''
s = s[:i] + NEW_LIGHT + s[j:]

# Dark mode block must still be there and unchanged.
assert s.count(".dark-mode .howto-card {\n            background-color: #000000;") == 1
assert s.count("black and white swap for light and dark mode") == 0
assert s.count("\n        .howto-card .howto-steps li {\n            background-color: #ffffff;") == 1

open(PAGE, "w", encoding="utf-8").write(s)
print("done")

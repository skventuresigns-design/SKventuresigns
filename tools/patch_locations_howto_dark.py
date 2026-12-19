# Locations.html:
# Dark mode only: How to Book card = maroon background, gold border, white and gold letters.
# The 4 step boxes inside = black background with white letters.
# Light mode rules are not changed.

PAGE = "Locations.html"
s = open(PAGE, encoding="utf-8").read()

START = "        .dark-mode .howto-card {\n"
END = "    </style>\n<script type=\"application/ld+json\">"
i = s.index(START)
j = s.index(END)
assert i < j

NEW_DARK = '''        .dark-mode .howto-card {
            background-color: var(--sk-maroon);
            color: #ffffff;
            border-color: var(--sk-gold);
            box-shadow: 0 12px 30px rgba(0, 0, 0, 0.45);
        }
        .dark-mode .howto-card .howto-kicker { color: var(--sk-gold); }
        .dark-mode .howto-card .howto-h2 { color: #ffffff; }
        .dark-mode .howto-card .howto-lead { color: rgba(255, 255, 255, 0.9); }
        .dark-mode .howto-card .howto-lead a { color: var(--sk-gold) !important; }
        .dark-mode .howto-card .howto-steps li {
            background-color: #000000;
            border-color: rgba(255, 198, 39, 0.55);
        }
        .dark-mode .howto-card .howto-steps h3 { color: #ffffff; }
        .dark-mode .howto-card .howto-steps p { color: rgba(255, 255, 255, 0.88); }
        .dark-mode .howto-card .howto-num { background-color: var(--sk-gold); color: var(--sk-maroon); }
        .dark-mode .howto-card .howto-note { color: #ffffff; background-color: rgba(0, 0, 0, 0.2); }
        .dark-mode .howto-card .howto-note strong { color: var(--sk-gold); }
        .dark-mode .howto-card .howto-btn-primary { background-color: var(--sk-gold); color: var(--sk-maroon); }
        .dark-mode .howto-card .howto-btn-outline { border-color: var(--sk-gold); color: var(--sk-gold); }
        .dark-mode .howto-card .howto-btn-outline:hover { background-color: var(--sk-gold); color: var(--sk-maroon); }
'''
s = s[:i] + NEW_DARK + s[j:]

# Light mode block must still be there and unchanged.
assert s.count(".howto-card {\n            background-color: var(--sk-maroon);") == 3
assert s.count(".dark-mode .howto-card {\n            background-color: var(--sk-maroon);") == 1
assert s.count(".dark-mode .howto-card .howto-steps li {\n            background-color: #000000;") == 1

open(PAGE, "w", encoding="utf-8").write(s)
print("done")

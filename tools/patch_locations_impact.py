# Locations.html:
# Give the Regional High-Traffic Impact box strong contrast in both themes.
# Light mode: black box, white letters (page stays light).
# Dark mode: white box, black letters (page stays dark).

PAGE = "Locations.html"
s = open(PAGE, encoding="utf-8").read()


def rep(old, new, count=1):
    global s
    assert s.count(old) == count, (s.count(old), old[:80])
    s = s.replace(old, new)


CSS_ANCHOR = "        .impact-section { background-color: var(--bg-primary); padding: 50px 20px; transition: background-color 0.3s; }\n"
CSS_NEW = CSS_ANCHOR + '''        /* Regional Impact box: strong contrast in light and dark mode */
        .impact-section .impact-box {
            background-color: #000000;
            border: 2px dashed rgba(255, 255, 255, 0.4);
            color: #ffffff;
            transition: background-color 0.3s ease, border-color 0.3s ease, color 0.3s ease;
        }
        .impact-section .impact-box h2,
        .impact-section .impact-box p {
            color: #ffffff;
            opacity: 1;
        }
        .dark-mode .impact-section .impact-box {
            background-color: #ffffff;
            border-color: rgba(0, 0, 0, 0.3);
            color: #000000;
        }
        .dark-mode .impact-section .impact-box h2,
        .dark-mode .impact-section .impact-box p {
            color: #000000;
        }
'''
rep(CSS_ANCHOR, CSS_NEW)

OLD_DIV = '<div class="p-8 md:p-14 adaptive-dashed-box rounded-[40px] text-center flex flex-col justify-center">'
NEW_DIV = '<div class="p-8 md:p-14 adaptive-dashed-box impact-box rounded-[40px] text-center flex flex-col justify-center">'
rep(OLD_DIV, NEW_DIV)

assert s.count("impact-box") == 1 + 6
assert s.count(">Regional High-Traffic Impact</h2>") == 1

open(PAGE, "w", encoding="utf-8").write(s)
print("done")

# Locations page: the CTA section above the footer.
# Match its button to the home page CTA button.
#  - Light mode: gold button with dark red (maroon) letters.
#    Hover: dark red (maroon) background with white letters.
#  - Dark mode: same gold button with dark red (maroon) letters.
#    Hover: black background with white letters.

s = open("Locations.html", encoding="utf-8").read()

OLD = (
    "        .elevation-btn { background-color: white; color: var(--sk-scott-blue); "
    "padding: 15px 40px; border-radius: 100px; font-weight: 700; font-size: 14px; "
    "text-transform: uppercase; display: inline-flex; align-items: center; "
    "justify-content: center; gap: 8px; transition: 0.3s; margin: 0 auto; }"
)
NEW = (
    "        .elevation-btn { background-color: var(--sk-gold); color: var(--sk-maroon); "
    "border: 2px solid var(--sk-gold); padding: 15px 30px; border-radius: 999px; "
    "font-family: 'Open Sans', Arial, sans-serif; font-weight: 700; font-size: 14px; "
    "text-transform: uppercase; letter-spacing: 0.5px; display: inline-flex; "
    "align-items: center; justify-content: center; gap: 8px; "
    "transition: background-color 0.2s, color 0.2s, border-color 0.2s, transform 0.2s; "
    "margin: 0 auto; text-decoration: none; }\n"
    "        .elevation-btn:hover { background: var(--sk-maroon); "
    "border-color: var(--sk-maroon); color: #ffffff; transform: translateY(-2px); }\n"
    "        .dark-mode .elevation-btn:hover { background: #000000; "
    "border-color: #000000; color: #ffffff; }"
)
assert s.count(OLD) == 1, "old elevation-btn rule not found"
s = s.replace(OLD, NEW)

open("Locations.html", "w", encoding="utf-8").write(s)
print("updated Locations.html")

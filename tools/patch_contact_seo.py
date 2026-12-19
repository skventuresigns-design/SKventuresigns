# Contact page: SEO and AEO clean-up.
#  - Title and description use "digital sign" wording (not "digital billboard").
#  - Phone numbers and email in the page text are clickable links.

s = open("Contact.html", encoding="utf-8").read()

OLD_T = "Contact S&K Venture Signs | Digital Billboard & Sign Rentals"
NEW_T = "Contact S&K Venture Signs | Digital Sign Rentals & Repair in Effingham, IL"
assert s.count(OLD_T) == 4, f"title count {s.count(OLD_T)}"
s = s.replace(OLD_T, NEW_T)

OLD_D = ("Get a custom quote on digital billboards, mobile sign trailers, and event displays. "
         "Contact S&K Venture Signs today to boost your business visibility in Effingham and Clay County.")
NEW_D = ("Call 844-907-4450 or send a message to rent a mobile digital sign trailer, buy an LED sign, "
         "or get sign repair in Effingham, IL and nearby counties.")
assert s.count(OLD_D) == 4, f"description count {s.count(OLD_D)}"
s = s.replace(OLD_D, NEW_D)

OLD_P = ("feel free to reach out directly at 618-708-4450 / 844-907-4450 or email me at "
         "Scott.Robinson@skventuresigns.com")
NEW_P = ('feel free to reach out directly at <a href="tel:+16187084450">618-708-4450</a> / '
         '<a href="tel:+18449074450">844-907-4450</a> or email me at '
         '<a href="mailto:Scott.Robinson@skventuresigns.com">Scott.Robinson@skventuresigns.com</a>')
assert s.count(OLD_P) == 1, f"paragraph count {s.count(OLD_P)}"
s = s.replace(OLD_P, NEW_P)

# Link style inside the page text: gold, underlined.
OLD_CSS = (
    "            text-align: center;\n"
    "            margin: 0 auto;\n"
    "            -webkit-font-smoothing: antialiased;\n"
    "        }\n"
    "\n"
    "        /* Update 10.19: Panels integrated directly inside Narrative Column for true centering */"
)
NEW_CSS = (
    "            text-align: center;\n"
    "            margin: 0 auto;\n"
    "            -webkit-font-smoothing: antialiased;\n"
    "        }\n"
    "\n"
    "        .scott-body-text a {\n"
    "            color: var(--sk-gold, #FFC627);\n"
    "            text-decoration: underline;\n"
    "            font-weight: 700;\n"
    "        }\n"
    "\n"
    "        /* Update 10.19: Panels integrated directly inside Narrative Column for true centering */"
)
assert s.count(OLD_CSS) == 1, f"css anchor count {s.count(OLD_CSS)}"
s = s.replace(OLD_CSS, NEW_CSS)

open("Contact.html", "w", encoding="utf-8").write(s)
print("Contact.html patched")

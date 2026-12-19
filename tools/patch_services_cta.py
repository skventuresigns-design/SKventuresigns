# Services page: the CTA section above the footer.
#  - Light mode background: same blue as the index page CTA section.
#  - Both buttons: gold with dark red (maroon) letters.
#    Hover light: dark red (maroon) background with white letters.
#    Hover dark: black background with white letters.

s = open("Services.html", encoding="utf-8").read()

# 1. Light mode section background matches the index page.
OLD_BG = "background-color: rgb(33, 158, 188); /* Mapped explicitly to bright mode request */"
NEW_BG = "background-color: rgb(69, 123, 157); /* Matched to index page CTA in light mode */"
assert s.count(OLD_BG) == 1, "old CTA section background not found"
s = s.replace(OLD_BG, NEW_BG)

# 2. Button base and hover rules (same as the index page .home-cta-btn).
OLD_BTN = (
    "        .cta-button {\n"
    "            display: inline-flex;\n"
    "            align-items: center;\n"
    "            justify-content: center;\n"
    "            gap: 8px;\n"
    "            background-color: #ffffff;\n"
    "            color: rgb(2, 48, 71);\n"
    "            font-family: \"Open Sans\", sans-serif;\n"
    "            font-size: 16px;\n"
    "            font-weight: 700;\n"
    "            text-transform: none; /* Matched screenshot casing */\n"
    "            padding: 12px 30px;\n"
    "            border-radius: 50px;\n"
    "            text-decoration: none;\n"
    "            transition: all 0.3s ease;\n"
    "            box-shadow: 0 4px 15px rgba(0,0,0,0.15);\n"
    "            border: none;\n"
    "            cursor: pointer;\n"
    "        }\n"
    "\n"
    "        .cta-button:hover {\n"
    "            background-color: var(--sk-gold);\n"
    "            color: var(--sk-maroon);\n"
    "            transform: scale(1.05);\n"
    "        }\n"
)
NEW_BTN = (
    "        .cta-button {\n"
    "            display: inline-flex;\n"
    "            align-items: center;\n"
    "            justify-content: center;\n"
    "            gap: 8px;\n"
    "            font-family: 'Open Sans', Arial, sans-serif;\n"
    "            font-weight: 700;\n"
    "            text-transform: uppercase;\n"
    "            letter-spacing: 0.5px;\n"
    "            font-size: 14px;\n"
    "            padding: 15px 30px;\n"
    "            border-radius: 999px;\n"
    "            text-decoration: none;\n"
    "            background: var(--sk-gold);\n"
    "            color: var(--sk-maroon);\n"
    "            border: 2px solid var(--sk-gold);\n"
    "            cursor: pointer;\n"
    "            transition: background-color 0.2s, color 0.2s, border-color 0.2s, transform 0.2s;\n"
    "        }\n"
    "\n"
    "        .cta-button:hover {\n"
    "            background: var(--sk-maroon);\n"
    "            border-color: var(--sk-maroon);\n"
    "            color: #ffffff;\n"
    "            transform: translateY(-2px);\n"
    "        }\n"
    "\n"
    "        .dark-mode .cta-button:hover {\n"
    "            background: #000000;\n"
    "            border-color: #000000;\n"
    "            color: #ffffff;\n"
    "        }\n"
)
assert s.count(OLD_BTN) == 1, "old cta-button rules not found"
s = s.replace(OLD_BTN, NEW_BTN)

# 3. Markup: use the shared button class on both buttons.
OLD_BTN1 = (
    "<a href=\"tel:8449074450\" class=\"bg-[#FFC627] text-[#3E0100] font-bold uppercase text-sm "
    "py-4 px-8 rounded-full inline-flex items-center justify-center shadow-lg transition-transform "
    "hover:-translate-y-1 border-2 border-[#3E0100]\">"
)
NEW_BTN1 = "<a href=\"tel:8449074450\" class=\"cta-button\">"
assert s.count(OLD_BTN1) == 1, "first CTA button not found"
s = s.replace(OLD_BTN1, NEW_BTN1)

OLD_BTN2 = (
    "<a href=\"mailto:Scott.Robinson@skventuresigns.com?subject=Maintenance%20Service%20Inquiry\" "
    "class=\"bg-[#3E0100] text-[#FFC627] font-bold uppercase text-sm py-4 px-8 rounded-full "
    "inline-flex items-center justify-center shadow-lg transition-transform hover:-translate-y-1 "
    "border-2 border-[#FFC627]\">"
)
NEW_BTN2 = "<a href=\"mailto:Scott.Robinson@skventuresigns.com?subject=Maintenance%20Service%20Inquiry\" class=\"cta-button\">"
assert s.count(OLD_BTN2) == 1, "second CTA button not found"
s = s.replace(OLD_BTN2, NEW_BTN2)

# 4. Keep the buttons centered on small screens.
OLD_ROW = "<div class=\"mt-8 flex flex-col sm:flex-row justify-center gap-4\">"
NEW_ROW = "<div class=\"mt-8 flex flex-col sm:flex-row items-center justify-center gap-4\">"
assert s.count(OLD_ROW) == 1, "CTA button row not found"
s = s.replace(OLD_ROW, NEW_ROW)

open("Services.html", "w", encoding="utf-8").write(s)
print("updated Services.html")

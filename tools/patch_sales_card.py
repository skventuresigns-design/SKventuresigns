# Home page: change the "Digital Sign Sales w/ RTO Options" card title to "Sales & Rent to Own".
#  - Desktop and tablet: keep the title on one line.
#    The 4-column cards get narrow between 1024px and about 1364px, so the title
#    font shrinks a little there to stay on one line.
#  - Phones (under 640px): break the title on purpose into two lines:
#    "Sales &" / "Rent to Own".

s = open("index.html", encoding="utf-8").read()

# 1. CSS, added after the card heading rule.
OLD_CSS = "        .svc h3 { font-size: 24px; margin-bottom: 8px; }\n"
NEW_CSS = (
    "        .svc h3 { font-size: 24px; margin-bottom: 8px; }\n"
    "        .svc h3 .sales-break { display: none; }\n"
    "        @media (max-width: 639px) { .svc h3 .sales-break { display: inline; } }\n"
    "        @media (min-width: 1024px) { .svc h3.sales-title { white-space: nowrap; font-size: min(24px, calc(2.42vw - 9px)); } }\n"
)
assert s.count(OLD_CSS) == 1
s = s.replace(OLD_CSS, NEW_CSS)

# 2. Card title.
OLD_H3 = "                    <h3>Digital Sign Sales w/ RTO Options</h3>\n"
NEW_H3 = '                    <h3 class="sales-title">Sales &amp;<br class="sales-break"> Rent to Own</h3>\n'
assert s.count(OLD_H3) == 1
s = s.replace(OLD_H3, NEW_H3)

open("index.html", "w", encoding="utf-8").write(s)
print("updated index.html")

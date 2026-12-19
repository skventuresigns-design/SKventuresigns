# SEO / AEO update for live pages: Services, Clients, Contact, Locations, Events.
# 1. Services: the six gold-label lines under the 3 cards become a closed FAQ
#    (same style and colors as the home and events pages) + FAQPage data.
# 2. Clients: static client list in the HTML, new title/description, new H1,
#    new intro paragraph, ItemList data, and a ?check=1 sheet reminder banner.
# 3. Contact: FAQ section + FAQPage data.
# 4. Geo + opening hours added to the LocalBusiness data on pages that lack them.

import json
import re

GEO = '''      "geo": {
        "@type": "GeoCoordinates",
        "latitude": "39.11457835095375",
        "longitude": "-88.54972547144253"
      },
      "openingHours": "Mo-Fr 10:00-19:00",
'''

GEO2 = '''  "geo": {
    "@type": "GeoCoordinates",
    "latitude": "39.11457835095375",
    "longitude": "-88.54972547144253"
  },
  "openingHours": "Mo-Fr 10:00-19:00",
'''

FAQ_CSS = '''        /* FAQ (same style and colors as the home and events pages) */
        .faq-item { background: #000000; border: 2px solid var(--sk-gold); border-radius: 16px; margin-bottom: 12px; overflow: hidden; }
        .faq-item summary { cursor: pointer; padding: 16px 22px; font-weight: 700; font-size: 16.5px; line-height: 1.45; color: #ffffff; }
        .faq-item summary::marker { color: var(--sk-gold); }
        .faq-item p { padding: 0 22px 18px; margin: 0; font-size: 15.5px; line-height: 1.7; color: #ffffff; }
        .dark-mode .faq-item { background: var(--sk-maroon); border-color: rgba(255, 198, 39, 0.4); }
        .dark-mode .faq-item p { color: rgba(255, 255, 255, 0.92); }
'''


def faq_node(faqs, indent="    "):
    lines = [f'{indent}{{', f'{indent}  "@type": "FAQPage",', f'{indent}  "mainEntity": [']
    for i, (q, a) in enumerate(faqs):
        lines += [
            f'{indent}    {{',
            f'{indent}      "@type": "Question",',
            f'{indent}      "name": {json.dumps(q)},',
            f'{indent}      "acceptedAnswer": {{',
            f'{indent}        "@type": "Answer",',
            f'{indent}        "text": {json.dumps(a)}',
            f'{indent}      }}',
            f'{indent}    }}' + (',' if i < len(faqs) - 1 else ''),
        ]
    lines += [f'{indent}  ]', f'{indent}}}']
    return "\n".join(lines)


def add_faq_schema(s, item_url, faqs):
    old = (f'          "item": "{item_url}"\n'
           '        }\n'
           '      ]\n'
           '    }\n'
           '  ]\n'
           '}\n'
           '</script>')
    new = (f'          "item": "{item_url}"\n'
           '        }\n'
           '      ]\n'
           '    },\n' + faq_node(faqs) + '\n'
           '  ]\n'
           '}\n'
           '</script>')
    assert s.count(old) == 1, f"faq schema anchor count {s.count(old)} in {item_url}"
    return s.replace(old, new)


def faq_html(items):
    out = []
    for q, a in items:
        out.append('                <details class="faq-item">\n'
                   f'                    <summary>{q}</summary>\n'
                   f'                    <p>{a}</p>\n'
                   '                </details>')
    return "\n".join(out)


# =====================================================================
# 1. Services.html
# =====================================================================
s = open("Services.html", encoding="utf-8").read()

SERVICES_FAQS = [
    ("What is included when I buy an LED sign?",
     "Every sign we sell is a complete indoor or outdoor LED sign with NovaStar controls. "
     "The sign will be fully working before your project is called complete. Your purchase includes "
     "operator training, in person or remotely by computer and phone. We will help with uploading your "
     "designs, and we have professional designers we can recommend to assist with your designs."),
    ("Is sign installation included?",
     "Installation is optional and quoted separately. We coordinate installation with experienced local "
     "contractors, so your signs are set up and placed for the best advertising impact."),
    ("What warranty comes with a sign?",
     "Signs are backed by a 5-year labor warranty alongside the manufacturer's 5-year parts warranty."),
    ("Who can rent a trailer?",
     "Trailers can be rented by anyone, subject to availability, with a trip charge for travel beyond our home area."),
    ("Do you repair all digital signs?",
     "We repair all digital signs as long as parts are available."),
    ("What are your hours?",
     "Monday through Friday, 10 to 7, or Saturday by appointment."),
]

# 1a. Replace the plain lines block with the FAQ block.
m = re.search(r'                                <div class="innovative-desc" style="grid-column: 1 / -1; max-width: 1100px;[^\n]*\n.*?                    <br>\n                </div>\n',
              s, re.S)
assert m, "services lines block not found"
services_faq_block = (
    '                <!-- FAQ: the same questions and answers are repeated in the FAQPage code in the head. Edit both together. -->\n'
    '                <div class="services-faq">\n'
    + faq_html([(q.replace('&', '&amp;'), a.replace('&', '&amp;')) for q, a in SERVICES_FAQS]) + '\n'
    '                </div>\n'
)
s = s[:m.start()] + services_faq_block + s[m.end():]
assert s.count('class="services-faq"') == 1

# 1b. FAQ CSS before the style block that sits above the JSON-LD.
css_anchor = ('        @media (max-width: 768px) {\n'
              '            .services-features-grid { grid-template-columns: 1fr; }\n'
              '        }\n'
              '    </style>\n')
assert s.count(css_anchor) == 1, "services css anchor"
SERVICES_FAQ_WRAP = ('        .services-faq { grid-column: 1 / -1; max-width: 1100px; width: 100%; '
                     'margin: 20px auto 0 auto; text-align: left; }\n')
s = s.replace(css_anchor, css_anchor[:-len('    </style>\n')] + SERVICES_FAQ_WRAP + FAQ_CSS + '    </style>\n')

# 1c. FAQPage data in the second JSON-LD graph (WebPage + BreadcrumbList).
s = add_faq_schema(s, "https://skventuresigns.com/Services.html", SERVICES_FAQS)

# 1d. Geo before openingHours in the LocalBusiness data.
old_oh = '  "openingHours": "Mo-Fr 10:00-19:00",\n'
assert s.count(old_oh) == 1, f"services openingHours count {s.count(old_oh)}"
s = s.replace(old_oh, GEO2)

open("Services.html", "w", encoding="utf-8").write(s)
print("Services.html patched")


# =====================================================================
# 2. Clients.html
# =====================================================================
s = open("Clients.html", encoding="utf-8").read()

OLD_TITLE = "Our Local Clients & Projects | S&K Venture Signs"
NEW_TITLE = "Our Clients | S&K Venture Signs in Effingham, IL"
OLD_DESC = ("View our portfolio of premium mobile digital billboards, custom commercial signs, "
            "and event rental displays across Effingham and Clay County.")
NEW_DESC = ("See the local businesses and organizations in and around Effingham, IL that work with "
            "S&K Venture Signs for digital signs, rentals and repair.")
assert s.count(OLD_TITLE) == 4, f"clients title count {s.count(OLD_TITLE)}"
assert s.count(OLD_DESC) == 4, f"clients desc count {s.count(OLD_DESC)}"
s = s.replace(OLD_TITLE, NEW_TITLE).replace(OLD_DESC, NEW_DESC)

# 2a. Client list from the Google Sheet (names, websites, images) in sheet order.
CLIENTS = [
    ("Budds Contracting", "https://www.buddsconstruction.com", "./images/Budds-Contracting.png"),
    ("Equity Realty Group", "https://www.equity55.com", "./images/Equity-Realty.png"),
    ("Maurer Storage", "", "./images/Maurer-Storage.jpg"),
    ("Rumpke Recycling", "https://www.rumpke.com/", "./images/Rumpke.png"),
    ("Autumn Disability", "https://www.gmdisabilityservices.com", "./images/AutumnDisability.png"),
    ("Keller Williams Real Estate", "https://blakemcwilliams.kw.com", "./images/McWilliams.jpg"),
    ("Rusty Rooster", "", "./images/Rusty-Rooster.png"),
    ("Bike - n - Hike", "https://bikeandhikeeffingham.com", "./images/Bike-n-Hike.png"),
    ("R & B Auctions", "", "./images/RandB-Ad.png"),
    ("Wesselman Roofing", "https://www.centralilconstruction.com", "./images/Wesselman-Roofing.png"),
    ("JMS Trucking & Exacvating", "", "./images/Jms-Trucking-and-Excavating.png"),
    ("Harper Tire", "", "./images/Harper-Tire.png"),
    ("Wabash Communiations", "https://www.wabash.net/", "./images/wabash.png"),
    ("Clay Brook Excavating", "https://www.ClaybrookExcavating.com", "./images/Claybrook-Excavating.jpg"),
    ("Stephy's Bar and Grill", "https://www.facebook.com/stephysbarandgrill", "./images/Stephy-Breakfast.jpg"),
    ("Pat Burt", "https://www.patburt.com/", "./images/Pat-Burt.png"),
    ("Paula Clawson", "", "./images/Paula-Clawson.png"),
    ("Effingham County Chamber", "https://www.effinghamcountychamber.com/", "./images/Effingham-County-Chamber.png"),
    ("CJ Accounting", "", "./images/CJ-Accounting.png"),
    ("Christopher Rural Health", "", "./images/Christopher-Rural-Health.jpg"),
]


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def esc_attr(t):
    return esc(t).replace('"', "&quot;")


items_html = []
for i, (name, url, img) in enumerate(CLIENTS):
    if url:
        link = (f'<a href="{esc_attr(url)}" target="_blank" rel="noopener" '
                f'id="client-link-{i}" class="client-link">{esc(name)}</a>')
    else:
        link = f'<a id="client-link-{i}" class="client-link">{esc(name)}</a>'
    items_html.append(
        '                    <div class="gallery-item">\n'
        f'                        <img src="{esc_attr(img)}" alt="{esc_attr(name)} logo" onclick="openLightbox({i})" onerror="this.src=\'https://via.placeholder.com/400x320?text=Logo+Coming+Soon\'">\n'
        f'                        <h3>{link}</h3>\n'
        '                    </div>'
    )

OLD_GRID = ('                <!-- DYNAMIC CLIENT INJECTION AREA -->\n'
            '                <div id="loading" class="loading-indicator">Loading business partners...</div>\n'
            '                <div id="customer-grid" class="gallery-grid">\n'
            '                    <!-- Items loaded dynamically via fetchCustomers() -->\n'
            '                </div>\n')
NEW_GRID = ('                <!-- Client list: copied from the Google Sheet. Open Clients.html?check=1 to check for changes. -->\n'
            '                <div id="customer-grid" class="gallery-grid">\n'
            + "\n".join(items_html) + '\n'
            '                </div>\n')
assert s.count(OLD_GRID) == 1, "clients grid anchor"
s = s.replace(OLD_GRID, NEW_GRID)

# 2b. H1 and intro paragraph.
OLD_HEAD = ('                <h1 class="et_pb_module_heading">Our Customers</h1>\n'
            '                <div class="et_pb_text_inner">\n'
            '                    <p>We are very grateful to the Businesses who trust us with promoting their Business !!</p>\n'
            '                </div>\n')
NEW_HEAD = ('                <h1 class="et_pb_module_heading">Our Clients</h1>\n'
            '                <div class="et_pb_text_inner">\n'
            '                    <p>S&amp;K Venture Signs is proud to work with local businesses and organizations across Effingham and surrounding counties. Click a logo to visit the business website. Thank you for supporting local.</p>\n'
            '                </div>\n')
assert s.count(OLD_HEAD) == 1, "clients head anchor"
s = s.replace(OLD_HEAD, NEW_HEAD)

# 2c. Reminder banner markup.
OLD_SECTION = '        <div class="customers-section" id="section-customers">\n'
NEW_SECTION = (OLD_SECTION +
               '            <!-- Sheet check reminder: shows only when the page is opened with ?check=1 -->\n'
               '            <div id="sheet-check-banner" class="sheet-check-banner" role="status">\n'
               '                <span id="sheet-check-text"></span>\n'
               '                <button type="button" onclick="document.getElementById(\'sheet-check-banner\').style.display=\'none\'">Close</button>\n'
               '            </div>\n')
assert s.count(OLD_SECTION) == 1, "clients section anchor"
s = s.replace(OLD_SECTION, NEW_SECTION)

# 2d. Banner CSS.
OLD_CSS_ANCHOR = '        .loading-indicator {\n'
NEW_CSS_ANCHOR = (
    '        .sheet-check-banner { display: none; align-items: center; justify-content: center; flex-wrap: wrap; gap: 12px; '
    'width: calc(100% - 40px); max-width: 900px; margin: 0 auto 28px auto; padding: 14px 20px; border-radius: 12px; '
    'font-family: "Open Sans", Arial, sans-serif; font-size: 15px; font-weight: 600; color: #ffffff; '
    'background: #8a1c1c; border: 2px solid var(--sk-gold); text-align: center; }\n'
    '        .sheet-check-banner.ok { background: #1d5c35; }\n'
    '        .sheet-check-banner button { background: var(--sk-gold); color: var(--sk-maroon); border: none; border-radius: 999px; '
    'padding: 8px 18px; font-family: "Open Sans", Arial, sans-serif; font-weight: 700; font-size: 13px; text-transform: uppercase; cursor: pointer; }\n'
    '\n' + OLD_CSS_ANCHOR)
assert s.count(OLD_CSS_ANCHOR) == 1, "clients css anchor"
s = s.replace(OLD_CSS_ANCHOR, NEW_CSS_ANCHOR)

# 2e. Script: static state + sheet check instead of fetching and rebuilding the grid.
OLD_VARS = ('        // Local state variables for dynamic content\n'
            '        let currentClientsData = [];\n'
            '        let lightboxGallery = [];\n')
page_clients_js = ",\n".join(
    f'            [{json.dumps(n)}, {json.dumps(u)}]' for n, u, _ in CLIENTS)
gallery_js = ",\n".join(f'            {json.dumps(img)}' for _, _, img in CLIENTS)
NEW_VARS = (
    '        // Client list as shown in the HTML above (same order). Used to check the sheet when ?check=1.\n'
    '        const PAGE_CLIENTS = [\n' + page_clients_js + '\n        ];\n'
    '        let lightboxGallery = [\n' + gallery_js + '\n        ];\n')
assert s.count(OLD_VARS) == 1, "clients vars anchor"
s = s.replace(OLD_VARS, NEW_VARS)

NEW_CHECK_FN = '''        /* =========================================================
            CLIENT SHEET CHECK  (?check=1)
            The list above is part of the HTML. Open this page with
            ?check=1 to compare it with the Google Sheet.
        ========================================================= */
        async function checkClientSheet() {
            if (!new URLSearchParams(window.location.search).has('check')) return;
            const banner = document.getElementById('sheet-check-banner');
            const text = document.getElementById('sheet-check-text');
            if (!banner || !text) return;
            try {
                const response = await fetch(`${CLIENTS_CSV_URL}&t=${Date.now()}`);
                if (!response.ok) throw new Error('Network failure during data fetch');
                const csvText = await response.text();
                const rows = csvText.split('\\n').map(row => {
                    return row.split(/,(?=(?:(?:[^"]*"){2})*[^"]*$)/).map(cell => cell.replace(/^"|"$/g, '').trim());
                });
                const data = rows.slice(1).filter(row => row.length >= 2 && row[0]).map(row => [row[0], row[1] || '']);
                const same = JSON.stringify(data) === JSON.stringify(PAGE_CLIENTS);
                banner.style.display = 'flex';
                if (same) {
                    banner.classList.add('ok');
                    text.textContent = `Client sheet matches this page (${data.length} clients). No update needed.`;
                } else {
                    banner.classList.remove('ok');
                    text.textContent = `This page and the client sheet do not match. The sheet has ${data.length} clients and this page has ${PAGE_CLIENTS.length}. Ask your web helper to update Clients.html.`;
                }
            } catch (error) {
                console.error('Client sheet check error:', error);
                banner.style.display = 'flex';
                banner.classList.remove('ok');
                text.textContent = 'Could not load the client sheet to check it. Try again later.';
            }
        }

'''
s, n = re.subn(r'        async function fetchCustomers\(isAutoRefresh = false\) \{.*?\n        const trackSectionView = ',
               lambda m: NEW_CHECK_FN + '        const trackSectionView = ', s, count=1, flags=re.S)
assert n == 1, "clients fetchCustomers not replaced"

s, n = re.subn(r'            fetchCustomers\(\);\n            setInterval\(\(\) => fetchCustomers\(true\), 60000\); *\n',
               '            checkClientSheet();\n', s, count=1)
assert n == 1, "clients onload calls not replaced"

# 2f. ItemList data in the Clients @graph.
item_list = ['    {',
             '      "@type": "ItemList",',
             '      "@id": "https://skventuresigns.com/Clients.html#client-list",',
             '      "name": "S&K Venture Signs clients",',
             f'      "numberOfItems": {len(CLIENTS)},',
             '      "itemListElement": [']
for i, (name, url, _) in enumerate(CLIENTS, 1):
    part = f'        {{ "@type": "ListItem", "position": {i}, "name": {json.dumps(name)}'
    if url:
        part += f', "url": {json.dumps(url)}'
    part += ' }' + (',' if i < len(CLIENTS) else '')
    item_list.append(part)
item_list += ['      ]', '    }']
clients_tail = ('          "item": "https://skventuresigns.com/Clients.html"\n'
                '        }\n'
                '      ]\n'
                '    }\n'
                '  ]\n'
                '}\n'
                '</script>')
assert s.count(clients_tail) == 1, "clients schema tail"
s = s.replace(clients_tail, clients_tail[:-len('  ]\n}\n</script>')] + ",\n" + "\n".join(item_list) + "\n  ]\n}\n</script>")

# 2g. Geo + hours in the LocalBusiness data.
ADDR6 = ('      "address": {\n'
         '        "@type": "PostalAddress",\n'
         '        "streetAddress": "607 W Clark Ave.",\n'
         '        "addressLocality": "Effingham",\n'
         '        "addressRegion": "IL",\n'
         '        "postalCode": "62401",\n'
         '        "addressCountry": "US"\n'
         '      },\n')
assert s.count(ADDR6) == 1, f"clients address count {s.count(ADDR6)}"
s = s.replace(ADDR6, ADDR6 + GEO)

open("Clients.html", "w", encoding="utf-8").write(s)
print("Clients.html patched")


# =====================================================================
# 3. Contact.html + 4. Locations.html + 5. events-and-fairs.html
# =====================================================================
CONTACT_FAQS_HTML = [
    ("How do I get a quote?",
     'Call <a href="tel:8449074450">844-907-4450</a>, email <a href="mailto:Scott.Robinson@skventuresigns.com">Scott.Robinson@skventuresigns.com</a>, or send the form on this page. Tell us the service you need and, if you have one, your event date and city.'),
    ("What areas do you serve?",
     "We are based in Effingham, Illinois, and serve Effingham County and nearby counties in Illinois."),
    ("What are your hours?",
     "Monday through Friday, 10 to 7, or Saturday by appointment."),
    ("Do you repair signs from other companies?",
     "Yes. We repair all digital signs as long as parts are available."),
    ("Can I visit your office?",
     "Yes. Our office is at 607 W Clark Ave., Effingham, IL 62401. The map on this page shows the location."),
]
CONTACT_FAQS = [
    ("How do I get a quote?",
     "Call 844-907-4450, email Scott.Robinson@skventuresigns.com, or send the form on this page. Tell us the service you need and, if you have one, your event date and city."),
    ("What areas do you serve?",
     "We are based in Effingham, Illinois, and serve Effingham County and nearby counties in Illinois."),
    ("What are your hours?",
     "Monday through Friday, 10 to 7, or Saturday by appointment."),
    ("Do you repair signs from other companies?",
     "Yes. We repair all digital signs as long as parts are available."),
    ("Can I visit your office?",
     "Yes. Our office is at 607 W Clark Ave., Effingham, IL 62401. The map on this page shows the location."),
]

s = open("Contact.html", encoding="utf-8").read()

# 3a. FAQ CSS.
booking_css_anchor = ('        .booking-cta {\n'
                      '            max-width: 860px;\n')
assert s.count(booking_css_anchor) == 1, "contact css anchor"
contact_css = (
    '        /* FAQ (same style and colors as the home and events pages) */\n'
    '        .contact-faq { max-width: 920px; margin: 0 auto 50px auto; padding: 0 24px; }\n'
    '        .contact-faq-title { color: #ffffff; font-size: 38px; line-height: 1.2; text-align: center; margin: 0 0 30px 0; }\n'
    + FAQ_CSS +
    '        .faq-item p a { color: var(--sk-gold); text-decoration: underline; }\n'
    '\n')
s = s.replace(booking_css_anchor, contact_css + booking_css_anchor)

# 3b. FAQ section before </main>.
faq_section = ('        <!-- FAQ: the same questions and answers are repeated in the FAQPage code in the head. Edit both together. -->\n'
               '        <section class="contact-faq" aria-label="Frequently Asked Questions">\n'
               '            <h2 class="contact-faq-title">Frequently Asked Questions</h2>\n'
               '            <div class="contact-faq-list">\n'
               + "\n".join(
                   '                <details class="faq-item">\n'
                   f'                    <summary>{q}</summary>\n'
                   f'                    <p>{a}</p>\n'
                   '                </details>' for q, a in CONTACT_FAQS_HTML) + '\n'
               '            </div>\n'
               '        </section>\n'
               '\n')
assert s.count('    </main>\n') == 1, "contact main end"
s = s.replace('    </main>\n', faq_section + '    </main>\n')

# 3c. FAQPage data in the @graph.
s = add_faq_schema(s, "https://skventuresigns.com/Contact.html", CONTACT_FAQS)

# 3d. Geo + hours in the LocalBusiness data.
assert s.count(ADDR6) == 1, f"contact address count {s.count(ADDR6)}"
s = s.replace(ADDR6, ADDR6 + GEO)

open("Contact.html", "w", encoding="utf-8").write(s)
print("Contact.html patched")


# Locations.html and events-and-fairs.html: geo + hours only.
s = open("Locations.html", encoding="utf-8").read()
assert s.count(ADDR6) == 1, f"locations address count {s.count(ADDR6)}"
s = s.replace(ADDR6, ADDR6 + GEO)
open("Locations.html", "w", encoding="utf-8").write(s)
print("Locations.html patched")

s = open("events-and-fairs.html", encoding="utf-8").read()
assert s.count(old_oh) == 1, f"events openingHours count {s.count(old_oh)}"
s = s.replace(old_oh, GEO2)
open("events-and-fairs.html", "w", encoding="utf-8").write(s)
print("events-and-fairs.html patched")

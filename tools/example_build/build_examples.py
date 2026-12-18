# Build 4 example preview pages for review.
# They use Services.html as the base (same header, footer, menu and scripts).
# Each example page is marked noindex, nofollow, has no sitemap entry, and has an EXAMPLE PREVIEW badge.
# The live Services.html and the live menu are not changed.

import html
import json
import re

BASE = "https://skventuresigns.com/"
OLD_TITLE = "Digital Sign Rentals, Sales & Repair | S&K Venture Signs"
OLD_DESC = "S&K Venture Signs in Effingham, IL rents mobile digital sign trailers, sells indoor and outdoor LED signs, and repairs digital signs. Call 844-907-4450."
OLD_URL = "https://skventuresigns.com/Services.html"
TODAY = "2026-12-18"


def faq(items):
    return {
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": q,
                "acceptedAnswer": {"@type": "Answer", "text": a},
            }
            for q, a in items
        ],
    }


def make_graph(url, title, desc, crumb, extra):
    return {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebPage",
                "@id": url + "#webpage",
                "url": url,
                "name": title,
                "description": desc,
                "isPartOf": {"@id": BASE + "#website"},
                "about": {"@id": BASE + "#business"},
            },
            *extra,
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE},
                    {"@type": "ListItem", "position": 2, "name": crumb, "item": url},
                ],
            },
        ],
    }


def service_offer(name, desc, price=None, unit=None):
    offer = {
        "@type": "Offer",
        "name": name,
        "description": desc,
        "itemOffered": {"@type": "Service", "name": name, "description": desc},
    }
    if price is not None:
        offer["priceCurrency"] = "USD"
        offer["price"] = price
        offer["priceSpecification"] = {
            "@type": "UnitPriceSpecification",
            "price": price,
            "priceCurrency": "USD",
            "unitText": unit,
        }
    return offer


CSS = r'''        /* ===== Example preview additions ===== */
        .example-badge {
            position: fixed;
            right: 14px;
            bottom: 14px;
            z-index: 2000;
            background: #FFC627;
            color: #3E0100;
            font-weight: 800;
            font-size: 12px;
            padding: 9px 16px;
            border-radius: 999px;
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
        }
        .services-hero-title { height: auto; min-height: 70px; }
        .ex-inner { max-width: 1200px; margin: 0 auto; padding: 0 20px; }
        .ex-section { margin-top: 64px; }
        .ex-inner > .ex-section:first-child { margin-top: 0; }
        .ex-kicker { color: var(--sk-gold); font-weight: 700; text-transform: uppercase; letter-spacing: 0.2em; font-size: 12px; text-align: center; margin: 0 0 10px; }
        .ex-h2 { color: var(--sk-gold); font-family: 'Abril Fatface', cursive; font-size: clamp(26px, 3.4vw, 40px); line-height: 1.2; text-align: center; margin: 0 0 14px; }
        .ex-lead { color: #fff; font-family: 'Open Sans', Arial, sans-serif; font-size: 18px; line-height: 1.7; max-width: 920px; margin: 0 auto 34px; text-align: center; }
        .ex-lead a, .ex-card a, .ex-note a, .ex-faq a, .ex-callout-draft a { color: var(--sk-gold); font-weight: 700; text-decoration: underline; }
        .ex-grid { display: grid; gap: 24px; align-items: stretch; }
        .ex-grid-2 { grid-template-columns: repeat(2, 1fr); }
        .ex-grid-3 { grid-template-columns: repeat(3, 1fr); }
        .ex-grid-4 { grid-template-columns: repeat(4, 1fr); }
        .ex-card { background: rgba(255, 255, 255, 0.06); border: 2px solid rgba(255, 198, 39, 0.5); border-radius: 20px; padding: 26px 22px; text-align: left; }
        .ex-card h3 { font-family: 'Open Sans', Arial, sans-serif; font-size: 20px; font-weight: 700; color: var(--sk-gold); margin: 0 0 8px; line-height: 1.35; }
        .ex-card p { font-size: 15.5px; line-height: 1.65; color: #fff; margin: 0 0 10px; }
        .ex-card p:last-child { margin-bottom: 0; }
        .ex-card ul { margin: 0; padding-left: 20px; font-size: 15.5px; line-height: 1.7; color: #fff; }
        .ex-tag { display: inline-block; background: var(--sk-gold); color: var(--sk-maroon); font-weight: 800; font-size: 11px; letter-spacing: 0.08em; text-transform: uppercase; padding: 5px 12px; border-radius: 999px; margin-bottom: 12px; }
        .ex-price { font-family: 'Abril Fatface', cursive; font-size: 32px; line-height: 1.15; color: #fff; margin: 0 0 4px; }
        .ex-price small { font-family: 'Poppins', sans-serif; font-size: 14px; font-weight: 600; color: rgba(255, 255, 255, 0.85); }
        .ex-photo { border: 2px dashed rgba(255, 198, 39, 0.75); border-radius: 18px; background: rgba(0, 0, 0, 0.22); min-height: 230px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 8px; padding: 20px; color: rgba(255, 255, 255, 0.9); font-size: 14.5px; line-height: 1.5; text-align: center; }
        .ex-photo strong { color: var(--sk-gold); font-size: 11.5px; letter-spacing: 0.14em; text-transform: uppercase; }
        .ex-photo-img { border: 2px solid var(--sk-gold); border-radius: 18px; overflow: hidden; background: #000; min-height: 230px; position: relative; margin: 0; }
        .ex-photo-img img { width: 100%; height: 100%; min-height: 230px; object-fit: cover; display: block; }
        .ex-photo-img figcaption { position: absolute; left: 0; right: 0; bottom: 0; background: rgba(62, 1, 0, 0.9); color: #fff; font-size: 13px; padding: 10px 14px; line-height: 1.4; }
        .ex-figure { margin: 0 auto; border: 2px solid var(--sk-gold); border-radius: 20px; overflow: hidden; background: #000; max-width: 360px; }
        .ex-figure img { width: 100%; height: auto; display: block; }
        .ex-figure figcaption { background: rgba(62, 1, 0, 0.9); color: #fff; font-size: 13px; padding: 10px 14px; line-height: 1.4; }
        .ex-note { background: rgba(0, 0, 0, 0.24); border-radius: 16px; padding: 18px 22px; color: #fff; font-size: 15.5px; line-height: 1.7; max-width: 920px; margin: 26px auto 0; text-align: left; }
        .ex-note strong { color: var(--sk-gold); }
        .ex-note.center { text-align: center; }
        .ex-steps { list-style: none; padding: 0; margin: 0; display: grid; grid-template-columns: repeat(4, 1fr); gap: 22px; }
        .ex-steps li { background: rgba(255, 255, 255, 0.06); border: 2px solid rgba(255, 198, 39, 0.5); border-radius: 20px; padding: 26px 18px 22px; text-align: center; }
        .ex-steps h3 { font-family: 'Open Sans', Arial, sans-serif; font-size: 18px; font-weight: 700; color: var(--sk-gold); margin: 0 0 8px; line-height: 1.35; }
        .ex-steps p { font-size: 15px; line-height: 1.6; color: #fff; margin: 0; }
        .ex-step-num { display: inline-flex; align-items: center; justify-content: center; width: 42px; height: 42px; border-radius: 50%; background: var(--sk-gold); color: var(--sk-maroon); font-weight: 800; font-size: 19px; margin-bottom: 12px; }
        .ex-faq { max-width: 920px; margin: 0 auto; text-align: left; }
        .ex-faq details { background: rgba(255, 255, 255, 0.06); border: 2px solid rgba(255, 198, 39, 0.4); border-radius: 16px; margin-bottom: 12px; overflow: hidden; }
        .ex-faq summary { cursor: pointer; padding: 16px 22px; font-weight: 700; font-size: 16.5px; color: #fff; line-height: 1.45; }
        .ex-faq summary::marker { color: var(--sk-gold); }
        .ex-faq .ex-answer { padding: 0 22px 18px; font-size: 15.5px; line-height: 1.7; color: rgba(255, 255, 255, 0.92); }
        .ex-faq .ex-answer p { margin: 0 0 8px; }
        .ex-faq .ex-answer p:last-child { margin: 0; }
        .ex-quote { border-left: 5px solid var(--sk-gold); background: rgba(0, 0, 0, 0.25); border-radius: 0 16px 16px 0; padding: 18px 22px; margin: 26px 0 0; font-family: 'Abril Fatface', cursive; font-size: clamp(22px, 2.6vw, 30px); line-height: 1.3; color: #fff; }
        .ex-quote cite { display: block; font-family: 'Poppins', sans-serif; font-style: normal; font-size: 14px; font-weight: 600; color: rgba(255, 255, 255, 0.85); margin-top: 8px; }
        .ex-actions { display: flex; flex-wrap: wrap; gap: 14px; justify-content: center; margin-top: 26px; }
        .ex-btn-primary, .ex-btn-outline { display: inline-flex; align-items: center; justify-content: center; gap: 8px; font-family: 'Open Sans', Arial, sans-serif; font-weight: 700; text-transform: uppercase; letter-spacing: 0.5px; font-size: 14px; padding: 15px 30px; border-radius: 999px; text-decoration: none; transition: transform 0.2s, opacity 0.2s; }
        .ex-btn-primary { background: var(--sk-gold); color: var(--sk-maroon); border: 2px solid var(--sk-gold); }
        .ex-btn-primary:hover { transform: translateY(-2px); opacity: 0.92; }
        .ex-btn-outline { border: 2px solid var(--sk-gold); color: var(--sk-gold); background: transparent; }
        .ex-btn-outline:hover { background: var(--sk-gold); color: var(--sk-maroon); }
        .services-cta-section .ex-btn-outline { border-color: #fff; color: #fff; }
        .services-cta-section .ex-btn-outline:hover { background: #fff; color: rgb(2, 48, 71); }
        .ex-split { display: grid; grid-template-columns: 1.05fr 0.95fr; gap: 36px; align-items: center; text-align: left; }
        .ex-split h2 { text-align: left; }
        .ex-split p { color: #fff; font-family: 'Open Sans', Arial, sans-serif; font-size: 17px; line-height: 1.75; margin: 0 0 14px; }
        .ex-split p a { color: var(--sk-gold); font-weight: 700; text-decoration: underline; }
        .ex-table-wrap { overflow-x: auto; border-radius: 18px; border: 2px solid rgba(255, 198, 39, 0.5); }
        .ex-table { width: 100%; border-collapse: collapse; min-width: 680px; background: rgba(0, 0, 0, 0.2); color: #fff; font-size: 15px; line-height: 1.55; }
        .ex-table th { background: var(--sk-gold); color: var(--sk-maroon); font-family: 'Open Sans', Arial, sans-serif; font-weight: 800; text-align: left; padding: 14px 16px; font-size: 14px; }
        .ex-table td { padding: 14px 16px; border-top: 1px solid rgba(255, 198, 39, 0.25); vertical-align: top; }
        .ex-table td:first-child { font-weight: 700; color: var(--sk-gold); white-space: nowrap; }
        .ex-callout-draft { background: rgba(255, 198, 39, 0.14); border: 2px solid var(--sk-gold); border-radius: 16px; padding: 16px 22px; color: #fff; font-size: 15.5px; line-height: 1.7; max-width: 920px; margin: 0 auto 30px; text-align: left; }
        .ex-callout-draft strong { color: var(--sk-gold); }
        @media (max-width: 1024px) {
            .ex-grid-4, .ex-steps { grid-template-columns: repeat(2, 1fr); }
            .ex-split { grid-template-columns: 1fr; }
            .ex-split h2 { text-align: center; }
        }
        @media (max-width: 900px) { .ex-grid-3 { grid-template-columns: 1fr; max-width: 620px; margin-left: auto; margin-right: auto; } }
        @media (max-width: 768px) { .ex-grid-2 { grid-template-columns: 1fr; } }
        @media (max-width: 560px) {
            .ex-grid-4, .ex-steps { grid-template-columns: 1fr; }
            .ex-lead { font-size: 16px; }
        }
'''

EVENTS_FAQ = [
    ("How much does it cost to rent a digital sign trailer?",
     "A 3 ft x 4 ft P6 digital sign on a trailer is $100 a day. A 5 ft x 10 ft P3.91 sign is $250 a day single-sided or $500 a day double-sided. A 10 ft x 20 ft P3.91 sign starts at $2,500 for the first day, then $500 for each extra day. Multiple days may get a discount. Mileage over 50 miles and sign availability can change the price."),
    ("What sign is best for a birthday, anniversary, or graduation party?",
     "The 3 ft x 4 ft double-sided P6 digital sign on a trailer is made for personal rentals and residential events. It costs $100 a day."),
    ("Do you tow, set up, and program the sign?",
     "Yes. Scott tows the trailer, sets up the sign at your event, and programs your message. You provide the media and the power."),
    ("Do I need to provide power for the sign?",
     "Yes. Your event must provide power for the sign. We do not have generators yet. Ask us about power needs before you book."),
    ("Can other businesses put ads on my rental sign?",
     "No. You rent the sign for your event. We do not sell ad slots or run ad loops on rental signs. Ad slots and loops are only part of our billboard advertising."),
    ("What content can I put on the sign?",
     "You provide the media, such as photos, words, or a design. The only rule is that the content must be appropriate."),
    ("Can I rent a sign for more than one day?",
     "Yes. Multiple days may get a discount. Ask us for a quote for your dates."),
    ("How far do you travel for event sign rentals?",
     "We are based in Effingham, Illinois. Prices can change for mileage over 50 miles. Call 844-907-4450 to check travel to your event."),
]

LED_FAQ = [
    ("What LED signs do you sell?",
     "We sell P6.35 and P9.35 C-Series LED signs for businesses. Our P3.91 signs are kept for our rental fleet."),
    ("Do you offer lease or rent-to-own on LED signs?",
     "Yes. We work with finance companies and offer in-house financing. Both give you many choices and down payment options. Tell us your budget and we will work with you."),
    ("What is included when I buy a sign?",
     "Every sign is complete and fully working with NovaStar controls. You get operator training in person or by computer and phone. We help you upload your designs. Every sign has a 5-year labor warranty and the manufacturer's 5-year parts warranty."),
    ("Do you install the sign?",
     "Installation is optional. We work with experienced local contractors and quote installation separately."),
    ("Can you help me with the design?",
     "Yes. We help you upload your designs, and we can recommend professional designers who can make an Ad or Creative Design for you."),
    ("Do you give onsite estimates?",
     "Yes. We give free onsite estimates for sign quotes. Call us to set up a time to look at your location."),
    ("What is the difference between P6.35 and P9.35?",
     "P6.35 has 6.35 mm between pixels, so the pixels are closer together and the picture looks sharper when people are closer. P9.35 has 9.35 mm between pixels, so the pixels are farther apart. It is a good choice for signs that people read from farther away. See our pixel guide for more."),
]

REPAIR_FAQ = [
    ("Do you repair all digital sign brands?",
     "Yes. We diagnose and replace parts on all brands as long as parts are available."),
    ("Do you repair the parts themselves?",
     "No. We diagnose the problem and replace parts. We do not repair parts at the board level."),
    ("What does a sign repair call cost?",
     "The first hour of diagnosis and call-out is free. You cover the cost of rental equipment, such as a lift, to reach a sign in the air. The labor charge starts when parts are actually replaced. We travel up to 100 miles."),
    ("My sign is not working and I do not know why. Can you help?",
     "Yes. Tell us what the sign does, or send a photo. We will diagnose the problem and tell you what part you need."),
    ("Do you travel to my sign?",
     "We travel up to 100 miles. Ask us about your location when you call."),
    ("Do you rent or sell signs too?",
     "Yes. We rent event sign trailers, sell P6.35 and P9.35 C-Series LED signs, and offer billboard locations. We also give free onsite estimates for sign quotes."),
]

PIXEL_FAQ = [
    ("What is a pixel on an LED sign?",
     "A pixel is the smallest point of light on a digital screen. Each pixel is made of tiny red, green, and blue LEDs. The whole screen is a grid of pixels."),
    ("Why is it called a pixel?",
     "Pixel is a short word for picture element. Each pixel is one element of the picture."),
    ("What does P6.35 mean?",
     "P6.35 is the pixel pitch. It means the distance from the center of one pixel to the center of the next pixel is 6.35 millimeters."),
    ("What is the difference between P3.91, P6.35, and P9.35?",
     "P3.91 has 3.91 mm between pixels, P6.35 has 6.35 mm, and P9.35 has 9.35 mm. P3.91 has the closest pixels and P9.35 has the farthest apart pixels. Closer pixels give more detail when people are close to the sign. Farther apart pixels work well for signs that people read from farther away."),
    ("Is a lower pixel pitch better?",
     "Not always. A lower pitch gives more detail up close. A higher pitch works well for signs people see from far away. Tell us where your sign will go and how far away people will see it, and we will help you choose."),
]


def build_pages():
    pages = []

    # ---------- Events & Fairs ----------
    events_url = BASE + "events-example.html"
    pages.append(dict(
        src="events.html",
        out="events-example.html",
        url=events_url,
        title="Mobile Digital Sign Rentals for Events & Fairs | S&K Venture Signs",
        desc="Rent a mobile digital sign trailer for your event or fair in Illinois. 3 ft x 4 ft signs are $100 a day, 5 ft x 10 ft signs start at $250 a day, and 10 ft x 20 ft signs start at $2,500. We tow, set up, and program the sign.",
        crumb="Events & Fairs",
        badge="EXAMPLE PREVIEW &mdash; Events &amp; Fairs page",
        graph=make_graph(events_url, "Mobile Digital Sign Rentals for Events & Fairs | S&K Venture Signs", "Rent a mobile digital sign trailer for your event or fair in Illinois. We tow, set up, and program the sign.", "Events & Fairs", [
            {
                "@type": "Service",
                "name": "Mobile Digital Sign Rental for Events and Fairs",
                "serviceType": "Mobile digital sign trailer rental",
                "url": events_url,
                "provider": {"@id": BASE + "#business"},
                "areaServed": {"@type": "AdministrativeArea", "name": "Illinois"},
                "hasOfferCatalog": {
                    "@type": "OfferCatalog",
                    "name": "Event and Fair Digital Sign Rentals",
                    "itemListElement": [
                        service_offer("3 ft x 4 ft P6 digital sign on a trailer", "Double-sided P6 digital sign on a trailer for personal rentals and residential events such as birthdays, anniversaries, and graduation parties.", "100", "per day"),
                        service_offer("5 ft x 10 ft P3.91 digital sign, single-sided", "Single-sided 5 ft x 10 ft digital sign. We have four of these signs.", "250", "per day"),
                        service_offer("5 ft x 10 ft P3.91 digital sign, double-sided", "Two 5 ft x 10 ft signs put back-to-back to make one double-sided sign.", "500", "per day"),
                        service_offer("10 ft x 20 ft P3.91 digital sign", "Single-sided 10 ft x 20 ft digital sign. Starts at $2,500 for the first day, then $500 for each extra day. Call for a quote.", "2500", "first day"),
                    ],
                },
            },
            faq(EVENTS_FAQ),
        ]),
    ))

    # ---------- LED Signs for Sale ----------
    led_url = BASE + "led-signs-example.html"
    pages.append(dict(
        src="led.html",
        out="led-signs-example.html",
        url=led_url,
        title="LED Signs for Sale in Effingham, IL | P6.35 & P9.35 C-Series | S&K Venture Signs",
        desc="Buy a complete LED sign from S&K Venture Signs in Effingham, IL. We sell P6.35 and P9.35 C-Series signs with NovaStar controls, training, a 5-year labor warranty, and lease or rent-to-own options.",
        crumb="LED Signs for Sale",
        badge="EXAMPLE PREVIEW &mdash; LED Signs for Sale page",
        graph=make_graph(led_url, "LED Signs for Sale in Effingham, IL | P6.35 & P9.35 C-Series | S&K Venture Signs", "Buy a complete P6.35 or P9.35 C-Series LED sign with NovaStar controls, training, and lease or rent-to-own options.", "LED Signs for Sale", [
            {
                "@type": "Service",
                "name": "LED Signs for Sale",
                "serviceType": "Indoor and outdoor LED sign sales",
                "url": led_url,
                "provider": {"@id": BASE + "#business"},
                "areaServed": {"@type": "AdministrativeArea", "name": "Illinois"},
                "hasOfferCatalog": {
                    "@type": "OfferCatalog",
                    "name": "LED Signs for Sale",
                    "itemListElement": [
                        service_offer("P6.35 C-Series LED sign", "P6.35 C-Series LED sign with 6.35 mm pixel pitch and NovaStar controls. Complete, working sign with training, design help, a 5-year labor warranty, and the manufacturer's 5-year parts warranty."),
                        service_offer("P9.35 C-Series LED sign", "P9.35 C-Series LED sign with 9.35 mm pixel pitch and NovaStar controls. Complete, working sign with training, design help, a 5-year labor warranty, and the manufacturer's 5-year parts warranty."),
                    ],
                },
            },
            faq(LED_FAQ),
        ]),
    ))

    # ---------- Sign Repair ----------
    repair_url = BASE + "sign-repair-example.html"
    pages.append(dict(
        src="repair.html",
        out="sign-repair-example.html",
        url=repair_url,
        title="Digital Sign Repair & Maintenance in Effingham, IL | S&K Venture Signs",
        desc="Digital sign repair in Effingham, IL. We diagnose and replace parts on all brands while parts are available. The first hour of diagnosis is free. Call 844-907-4450.",
        crumb="Sign Repair & Maintenance",
        badge="EXAMPLE PREVIEW &mdash; Sign Repair &amp; Maintenance page",
        graph=make_graph(repair_url, "Digital Sign Repair & Maintenance in Effingham, IL | S&K Venture Signs", "We diagnose and replace parts on all brands of digital signs while parts are available. The first hour of diagnosis is free.", "Sign Repair & Maintenance", [
            {
                "@type": "Service",
                "name": "Digital Sign Repair and Maintenance",
                "serviceType": "Digital sign diagnosis and part replacement",
                "url": repair_url,
                "provider": {"@id": BASE + "#business"},
                "areaServed": {"@type": "AdministrativeArea", "name": "Illinois"},
                "description": "We diagnose digital signs and replace parts on all brands while parts are available. The first hour of diagnosis is free. The customer covers rental equipment such as a lift. We travel up to 100 miles. The labor charge starts when parts are actually replaced.",
            },
            faq(REPAIR_FAQ),
        ]),
    ))

    # ---------- Pixel Help ----------
    pixel_url = BASE + "pixel-guide-example.html"
    pages.append(dict(
        src="pixel.html",
        out="pixel-guide-example.html",
        url=pixel_url,
        title="What Is a Pixel? LED Sign Resolution and Pixel Pitch Explained | S&K Venture Signs",
        desc="Learn what a pixel is, why it is called a pixel, and what P3.91, P6.35, and P9.35 mean on an LED sign. Simple answers from S&K Venture Signs in Effingham, IL.",
        crumb="Pixel Help",
        badge="EXAMPLE PREVIEW &mdash; Pixel Help page (draft facts)",
        graph=make_graph(pixel_url, "What Is a Pixel? LED Sign Resolution and Pixel Pitch Explained | S&K Venture Signs", "Learn what a pixel is, why it is called a pixel, and what P3.91, P6.35, and P9.35 mean on an LED sign.", "Pixel Help", [
            {
                "@type": "Article",
                "headline": "What Is a Pixel? LED Sign Resolution Explained",
                "description": "Learn what a pixel is, why it is called a pixel, and what the P number (pixel pitch) means on an LED sign. Compare P3.91, P6.35, and P9.35.",
                "mainEntityOfPage": pixel_url + "#webpage",
                "inLanguage": "en-US",
                "datePublished": TODAY,
                "dateModified": TODAY,
                "author": {"@id": BASE + "#business"},
                "publisher": {"@id": BASE + "#business"},
            },
            faq(PIXEL_FAQ),
        ]),
    ))

    return pages


def main():
    base = open("Services.html", encoding="utf-8").read()
    assert base.count(OLD_TITLE) >= 4, base.count(OLD_TITLE)
    assert base.count(OLD_DESC) >= 4, base.count(OLD_DESC)
    assert base.count(OLD_URL) >= 1
    assert base.count("    </style>") == 1
    assert base.count('<body class="light-mode">') == 1
    assert base.count("<main ") == 1 and base.count("</main>") == 1

    for p in build_pages():
        s = base
        title_esc = html.escape(p["title"], quote=True)
        desc_esc = html.escape(p["desc"], quote=True)

        # Head text and URLs: keep the structure, point at the example page.
        s = s.replace(OLD_TITLE, title_esc)
        s = s.replace(OLD_DESC, desc_esc)
        s = s.replace(OLD_URL, p["url"])
        canon = '<link rel="canonical" href="' + p["url"] + '">'
        assert s.count(canon) == 1
        s = s.replace(canon, '<meta name="robots" content="noindex, nofollow">\n    ' + canon)

        # Replace the second JSON-LD block (page + breadcrumb) with the new graph.
        ld = json.dumps(p["graph"], indent=2, ensure_ascii=False)
        new_block = '<script type="application/ld+json">\n' + ld + '\n</script>\n</head>'
        s, n = re.subn(
            r'<script type="application/ld\+json">\s*\{\s*"@context": "https://schema\.org",\s*"@graph": \[.*?\]\s*\}\s*</script>\s*</head>',
            lambda m: new_block,
            s,
            count=1,
            flags=re.S,
        )
        assert n == 1, "second JSON-LD block not found"

        # Add example CSS.
        s = s.replace("    </style>", CSS + "    </style>", 1)

        # Swap the main content.
        frag = open("tools/example_build/" + p["src"], encoding="utf-8").read().strip()
        s, n = re.subn(r'<main class="services-global-wrapper" id="services-main">.*?</main>\n',
                       lambda m: frag + "\n", s, count=1, flags=re.S)
        assert n == 1, "main not found"

        # Add the preview badge.
        s = s.replace('<body class="light-mode">',
                      '<body class="light-mode">\n    <div class="example-badge">' + p["badge"] + '</div>', 1)

        assert p["url"] in s
        assert "noindex, nofollow" in s
        open(p["out"], "w", encoding="utf-8").write(s)
        print("wrote", p["out"], len(s), "bytes")


if __name__ == "__main__":
    main()

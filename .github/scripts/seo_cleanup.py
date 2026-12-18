import re, json, os

SITE = "https://skventuresigns.com"
LOGO = SITE + "/images/S%26K-Sign-White.png"
FB = "https://www.facebook.com/SKVenturesInc/"
NAP = {
    "@type": "PostalAddress",
    "streetAddress": "607 W Clark Ave.",
    "addressLocality": "Effingham",
    "addressRegion": "IL",
    "postalCode": "62401",
    "addressCountry": "US",
}
BUSINESS = {
    "@type": "LocalBusiness",
    "@id": SITE + "/#business",
    "name": "S&K Venture Signs",
    "url": SITE + "/",
    "logo": LOGO,
    "image": LOGO,
    "telephone": "+1-844-907-4450",
    "email": "Scott.Robinson@skventuresigns.com",
    "address": NAP,
    "areaServed": {"@type": "AdministrativeArea", "name": "Effingham County, Illinois and surrounding counties"},
    "sameAs": [FB],
}

def breadcrumb(path, name):
    return {
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": name, "item": f"{SITE}/{path}"},
        ],
    }

def og_block(title, desc, path):
    return (
        f'    <meta property="og:title" content="{title}">\n'
        f'    <meta property="og:description" content="{desc}">\n'
        f'    <meta property="og:image" content="{LOGO}">\n'
        f'    <meta property="og:url" content="{SITE}/{path}">\n'
        '    <meta property="og:type" content="website">\n'
        '    <meta property="og:site_name" content="S&K Venture Signs">\n'
        '    <meta name="twitter:card" content="summary_large_image">\n'
        f'    <meta name="twitter:title" content="{title}">\n'
        f'    <meta name="twitter:description" content="{desc}">\n'
    )

def ld(graph):
    data = {"@context": "https://schema.org", "@graph": graph}
    return '<script type="application/ld+json">\n' + json.dumps(data, indent=2, ensure_ascii=False) + "\n</script>\n"

def edit(name, reps, add_before_head=None):
    p = name
    s = open(p, encoding="utf-8").read()
    for old, new in reps:
        assert s.count(old) == 1, (name, old[:60], s.count(old))
        s = s.replace(old, new)
    if add_before_head:
        assert s.count("</head>") == 1, name
        s = s.replace("</head>", add_before_head + "</head>")
    open(p, "w", encoding="utf-8").write(s)
    print("updated", name)

BAD_VP = '<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">'
GOOD_VP = '<meta name="viewport" content="width=device-width, initial-scale=1.0">'

# ---------- index.html: add WebSite schema ----------
website = {
    "@type": "WebSite",
    "@id": SITE + "/#website",
    "url": SITE + "/",
    "name": "S&K Venture Signs",
    "publisher": {"@id": SITE + "/#business"},
}
edit("index.html", [], ld([website]))

# ---------- Services.html ----------
s = open("Services.html", encoding="utf-8").read()
old_lb = '"@type": "LocalBusiness",\n  "name": "S&K Venture Signs",\n  "url": "https://skventuresigns.com/",\n  "logo": "https://skventuresigns.com/images/S&K-Sign-Black.png",'
new_lb = '"@type": "LocalBusiness",\n  "@id": "https://skventuresigns.com/#business",\n  "name": "S&K Venture Signs",\n  "url": "https://skventuresigns.com/",\n  "logo": "https://skventuresigns.com/images/S%26K-Sign-White.png",\n  "sameAs": ["https://www.facebook.com/SKVenturesInc/"],'
svc_desc = "S&K Venture Signs in Effingham, IL rents mobile digital sign trailers, sells indoor and outdoor LED signs, and repairs digital signs. Call 844-907-4450."
svc_graph = [
    {
        "@type": "WebPage",
        "@id": SITE + "/Services.html#webpage",
        "url": SITE + "/Services.html",
        "name": "Digital Sign Rentals, Sales & Repair | S&K Venture Signs",
        "description": svc_desc,
        "isPartOf": {"@id": SITE + "/#website"},
        "about": {"@id": SITE + "/#business"},
    },
    breadcrumb("Services.html", "Services"),
]
edit(
    "Services.html",
    [
        (old_lb, new_lb),
        (
            f'    <link rel="canonical" href="https://skventuresigns.com/Services.html">\n',
            f'    <link rel="canonical" href="https://skventuresigns.com/Services.html">\n'
            + og_block("Digital Sign Rentals, Sales & Repair | S&K Venture Signs", svc_desc, "Services.html"),
        ),
    ],
    ld(svc_graph),
)

# ---------- Contact.html ----------
c_desc = "Get a custom quote on digital billboards, mobile sign trailers, and event displays. Contact S&K Venture Signs today to boost your business visibility in Effingham and Clay County."
edit(
    "Contact.html",
    [
        (BAD_VP, GOOD_VP),
        (
            '    <meta name="description" content="' + c_desc + '">\n    <link rel="icon" type="image/png" href="./favicon.png">\n',
            '    <meta name="description" content="' + c_desc + '">\n'
            '    <link rel="canonical" href="https://skventuresigns.com/Contact.html">\n'
            + og_block("Contact S&K Venture Signs | Digital Billboard & Sign Rentals", c_desc, "Contact.html")
            + '    <link rel="icon" type="image/png" href="./favicon.png">\n',
        ),
    ],
    ld([
        {
            "@type": "ContactPage",
            "@id": SITE + "/Contact.html#webpage",
            "url": SITE + "/Contact.html",
            "name": "Contact S&K Venture Signs | Digital Billboard & Sign Rentals",
            "description": c_desc,
            "isPartOf": {"@id": SITE + "/#website"},
            "about": {"@id": SITE + "/#business"},
        },
        BUSINESS,
        breadcrumb("Contact.html", "Contact Us"),
    ]),
)

# ---------- Locations.html ----------
l_desc = "S&K Venture Signs offers premium digital billboard advertising along major Illinois thoroughfares and mobile digital sign trailers for community events and festivals."
loc_b = dict(BUSINESS)
loc_b["areaServed"] = [
    {"@type": "AdministrativeArea", "name": "Effingham County, Illinois"},
    {"@type": "AdministrativeArea", "name": "Shelby County, Illinois"},
    {"@type": "AdministrativeArea", "name": "Fayette County, Illinois"},
    {"@type": "AdministrativeArea", "name": "Clay County, Illinois"},
    {"@type": "AdministrativeArea", "name": "Richland County, Illinois"},
    {"@type": "AdministrativeArea", "name": "Jasper County, Illinois"},
    {"@type": "AdministrativeArea", "name": "Clark County, Illinois"},
    {"@type": "AdministrativeArea", "name": "Wayne County, Illinois"},
]
edit(
    "Locations.html",
    [
        (BAD_VP, GOOD_VP),
        (
            '    <meta name="description" content="' + l_desc + '">\n',
            '    <meta name="description" content="' + l_desc + '">\n'
            '    <link rel="canonical" href="https://skventuresigns.com/Locations.html">\n'
            + og_block("Digital Billboard Locations | S&K Venture Signs", l_desc, "Locations.html"),
        ),
        ('`<img src="${b.img1}?v=10.15" class="modal-thumb" onclick="openLightbox(\'${b.img1}\')">`',
         '`<img src="${b.img1}?v=10.15" alt="Digital billboard location photo" class="modal-thumb" onclick="openLightbox(\'${b.img1}\')">`'),
        ('`<img src="${b.img2}?v=10.15" class="modal-thumb" onclick="openLightbox(\'${b.img2}\')">`',
         '`<img src="${b.img2}?v=10.15" alt="Digital billboard location photo" class="modal-thumb" onclick="openLightbox(\'${b.img2}\')">`'),
    ],
    ld([
        {
            "@type": "CollectionPage",
            "@id": SITE + "/Locations.html#webpage",
            "url": SITE + "/Locations.html",
            "name": "Digital Billboard Locations | S&K Venture Signs",
            "description": l_desc,
            "isPartOf": {"@id": SITE + "/#website"},
            "about": {"@id": SITE + "/#business"},
        },
        loc_b,
        breadcrumb("Locations.html", "Locations"),
    ]),
)

# ---------- Clients.html ----------
cl_desc = "View our portfolio of premium mobile digital billboards, custom commercial signs, and event rental displays across Effingham and Clay County."
edit(
    "Clients.html",
    [
        (BAD_VP, GOOD_VP),
        (
            '    <meta name="description" content="S&K Venture Signs offers premium digital billboard advertising along major Illinois thoroughfares and mobile digital sign trailers for community events and festivals.">\n'
            '    <meta name="description" content="View our portfolio of premium mobile digital billboards, custom commercial signs, and event rental displays across Effingham and Clay County.">   \n',
            '    <meta name="description" content="' + cl_desc + '">\n'
            '    <link rel="canonical" href="https://skventuresigns.com/Clients.html">\n'
            + og_block("Our Local Clients & Projects | S&K Venture Signs", cl_desc, "Clients.html"),
        ),
    ],
    ld([
        {
            "@type": "CollectionPage",
            "@id": SITE + "/Clients.html#webpage",
            "url": SITE + "/Clients.html",
            "name": "Our Local Clients & Projects | S&K Venture Signs",
            "description": cl_desc,
            "isPartOf": {"@id": SITE + "/#website"},
            "about": {"@id": SITE + "/#business"},
        },
        BUSINESS,
        breadcrumb("Clients.html", "Clients"),
    ]),
)

# ---------- computerservices.html ----------
cs_desc = "Professional on-site computer diagnostics, hardware repairs, small business IT networking, and kiosk display setups across Effingham, Clay, Fayette, Jasper, and Richland counties."
CS_URL = SITE + "/computerservices.html"
edit(
    "computerservices.html",
    [
        (BAD_VP, GOOD_VP),
        (
            '    <meta name="description" content="' + cs_desc + '">\n',
            '    <meta name="description" content="' + cs_desc + '">\n'
            '    <link rel="canonical" href="' + CS_URL + '">\n'
            + og_block("Computer &amp; IT Services | S&amp;K Venture Technology Division", cs_desc, "computerservices.html"),
        ),
    ],
    ld([
        {
            "@type": "Service",
            "@id": CS_URL + "#service",
            "name": "Computer & IT Services",
            "serviceType": "On-site computer repair and IT support",
            "description": cs_desc,
            "url": CS_URL,
            "provider": {"@id": SITE + "/#business"},
            "areaServed": [
                {"@type": "AdministrativeArea", "name": "Effingham County, Illinois"},
                {"@type": "AdministrativeArea", "name": "Clay County, Illinois"},
                {"@type": "AdministrativeArea", "name": "Fayette County, Illinois"},
                {"@type": "AdministrativeArea", "name": "Jasper County, Illinois"},
                {"@type": "AdministrativeArea", "name": "Richland County, Illinois"},
            ],
            "hasOfferCatalog": {
                "@type": "OfferCatalog",
                "name": "Computer & IT Services",
                "itemListElement": [
                    {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "On-Site Residential Support"}},
                    {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Commercial & Small Business IT"}},
                    {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Digital Signage & Kiosk Systems"}},
                    {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Web Presence & Domains"}},
                ],
            },
        },
        {
            "@type": "WebPage",
            "@id": CS_URL + "#webpage",
            "url": CS_URL,
            "name": "Computer & IT Services | S&K Venture Technology Division",
            "description": cs_desc,
            "isPartOf": {"@id": SITE + "/#website"},
            "about": {"@id": CS_URL + "#service"},
        },
        breadcrumb("computerservices.html", "Computer & IT Services"),
    ]),
)

# ---------- effinghamcountyfair.html ----------
f_desc = "S&K Venture Signs offers premium digital billboard and mobile trailer sign advertising spaces for the 2026 Effingham County Fairgrounds."
FAIR_URL = SITE + "/effinghamcountyfair.html"
edit(
    "effinghamcountyfair.html",
    [
        ('    <meta name="viewport" content="width=device-width, initial-scale=1.0">\n'
         '    <title>S&K Venture Signs | Effingham County Fair</title>\n'
         '    <meta name="description" content="' + f_desc + '">\n'
         '    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">\n',
         '    <meta name="viewport" content="width=device-width, initial-scale=1.0">\n'
         '    <title>Effingham County Fair Digital Sign Advertising | S&K Venture Signs</title>\n'
         '    <meta name="description" content="' + f_desc + '">\n'
         '    <link rel="canonical" href="' + FAIR_URL + '">\n'
         + og_block("Effingham County Fair Digital Sign Advertising | S&K Venture Signs", f_desc, "effinghamcountyfair.html")),
    ],
    ld([
        {
            "@type": "Service",
            "@id": FAIR_URL + "#service",
            "name": "Effingham County Fair Digital Sign Advertising",
            "serviceType": "Digital sign advertising at the Effingham County Fairgrounds",
            "description": f_desc,
            "url": FAIR_URL,
            "provider": {"@id": SITE + "/#business"},
            "areaServed": {"@type": "Place", "name": "Effingham County Fairgrounds, Illinois"},
        },
        {
            "@type": "WebPage",
            "@id": FAIR_URL + "#webpage",
            "url": FAIR_URL,
            "name": "Effingham County Fair Digital Sign Advertising | S&K Venture Signs",
            "description": f_desc,
            "isPartOf": {"@id": SITE + "/#website"},
            "about": {"@id": FAIR_URL + "#service"},
        },
        breadcrumb("effinghamcountyfair.html", "Effingham County Fair"),
    ]),
)

# ---------- 404.html ----------
d404 = "The page you requested was not found. Visit S&K Venture Signs for digital billboard advertising, mobile sign trailer rentals, LED sign sales, and sign repair in Effingham, Illinois."
edit(
    "404.html",
    [
        (BAD_VP, GOOD_VP),
        ('    <title>Digital Billboards & Mobile Sign Trailers | S&K Venture Signs</title>\n'
         '    <meta name="description" content="S&K Venture Signs offers premium digital billboard advertising along major Illinois thoroughfares and mobile digital sign trailers for community events and festivals.">\n',
         '    <title>Page Not Found | S&K Venture Signs</title>\n'
         '    <meta name="description" content="' + d404 + '">\n'
         '    <meta name="robots" content="noindex, follow">\n'),
        ('    <meta property="og:title" content="S&K Venture Signs | Digital Billboards & Custom Sign Displays">\n'
         '    <meta property="og:description" content="Boost your business visibility with premium mobile digital billboards and custom sign displays in Effingham and Clay County.">\n',
         '    <meta property="og:title" content="Page Not Found | S&K Venture Signs">\n'
         '    <meta property="og:description" content="' + d404 + '">\n'),
        ('    <meta property="og:url" content="https://skventuresigns.com/">\n',
         '    <meta property="og:url" content="https://skventuresigns.com/404.html">\n'),
        ('<img id="lightbox-img" src="" class="max-w-full max-h-full object-contain rounded-xl border-4 border-white shadow-2xl">',
         '<img id="lightbox-img" src="" alt="Enlarged view" class="max-w-full max-h-full object-contain rounded-xl border-4 border-white shadow-2xl">'),
    ],
)

# ---------- sitemap.xml ----------
sitemap = '''<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>https://skventuresigns.com/</loc><lastmod>2026-12-18</lastmod></url>
  <url><loc>https://skventuresigns.com/Locations.html</loc><lastmod>2026-12-18</lastmod></url>
  <url><loc>https://skventuresigns.com/Services.html</loc><lastmod>2026-12-18</lastmod></url>
  <url><loc>https://skventuresigns.com/Clients.html</loc><lastmod>2026-12-18</lastmod></url>
  <url><loc>https://skventuresigns.com/effinghamcountyfair.html</loc><lastmod>2026-12-18</lastmod></url>
  <url><loc>https://skventuresigns.com/computerservices.html</loc><lastmod>2026-12-18</lastmod></url>
  <url><loc>https://skventuresigns.com/Contact.html</loc><lastmod>2026-12-18</lastmod></url>
</urlset>
'''
open("sitemap.xml", "w", encoding="utf-8").write(sitemap)
print("updated sitemap.xml")

open("robots.txt", "w", encoding="utf-8").write("User-agent: *\nAllow: /\n\nSitemap: https://skventuresigns.com/sitemap.xml\n")
print("updated robots.txt")

# ---------- delete unused test pages ----------
for f in ["test.html", "test-home.html", "index_Effingham_Fair.html"]:
    if os.path.exists(f):
        os.remove(f)
        print("deleted", f)

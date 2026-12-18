# Build an example copy of Locations.html with the new "How to Book" section.
# The live Locations.html is not changed. Output: locations-example.html (noindex, not in sitemap).

src = "Locations.html"
out = "locations-example.html"
page_url = "https://skventuresigns.com/locations-example.html"
s = open(src, encoding="utf-8").read()

# 1. Head: mark as example preview (noindex) and point URLs at the example page
anchor = '<link rel="canonical" href="https://skventuresigns.com/Locations.html">'
assert s.count(anchor) == 1
s = s.replace(anchor, '<meta name="robots" content="noindex, nofollow">\n    ' + anchor)
s = s.replace("https://skventuresigns.com/Locations.html", page_url)
s = s.replace("<title>Digital Billboard Locations | S&K Venture Signs</title>",
              "<title>Example Preview: How to Book a Digital Billboard | S&K Venture Signs</title>")

# 1b. Structured data for the How to Book section (HowTo + FAQ, for AEO/SEO)
ld_anchor = '    {\n      "@type": "BreadcrumbList",'
assert s.count(ld_anchor) == 1
ld = '''    {
      "@type": "HowTo",
      "@id": "''' + page_url + '''#how-to-book",
      "name": "How to Book Your Ad on one of our Digital Sign Locations",
      "description": "Four steps to book your ad on one of the S&K Venture Signs digital sign locations in Illinois.",
      "step": [
        {
          "@type": "HowToStep",
          "position": 1,
          "name": "Pick your spots and dates",
          "text": "Tell us the locations you want, your start date, and how long your ad will run."
        },
        {
          "@type": "HowToStep",
          "position": 2,
          "name": "Send your Ad or Creative Design",
          "text": "Send your finished Ad or Creative Design, or ask us for a referral to a professional designer who can make one for you."
        },
        {
          "@type": "HowToStep",
          "position": 3,
          "name": "Approve your ad",
          "text": "We check your Ad or Creative Design and send it to you for approval before it goes on the signs."
        },
        {
          "@type": "HowToStep",
          "position": 4,
          "name": "Your ad goes live",
          "text": "Your ad starts on the date you chose and runs for the full time you booked."
        }
      ]
    },
    {
      "@type": "FAQPage",
      "@id": "''' + page_url + '''#how-to-book-faq",
      "mainEntity": [
        {
          "@type": "Question",
          "name": "What format does my Ad or Creative Design need to be in?",
          "acceptedAnswer": {
            "@type": "Answer",
            "text": "Send a PNG or JPG file. The file must be in a 2:1 ratio (width to height). For example, 1920 x 960 pixels."
          }
        },
        {
          "@type": "Question",
          "name": "How long does it take to book a digital billboard ad?",
          "acceptedAnswer": {
            "@type": "Answer",
            "text": "Booking takes four steps: pick your spots and dates, send your Ad or Creative Design, approve your ad, and your ad goes live."
          }
        }
      ]
    },
'''
s = s.replace(ld_anchor, ld + ld_anchor)

# 2. CSS for the How to Book section
css_anchor = '    </style>\n<script type="application/ld+json">'
assert s.count(css_anchor) == 1
css = '''        /* How to Book section */
        .howto-section { background-color: var(--bg-primary); padding: 10px 20px 70px; scroll-margin-top: calc(var(--header-height) + 20px); transition: background-color 0.3s; }
        .howto-card {
            background-color: var(--sk-maroon);
            border: 2px solid var(--sk-gold);
            border-radius: 32px;
            padding: 46px 32px;
            box-shadow: 0 12px 30px rgba(0, 0, 0, 0.25);
        }
        .howto-kicker {
            color: var(--sk-gold);
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.22em;
            font-size: 12px;
            text-align: center;
            margin: 0 0 10px 0;
        }
        .howto-h2 {
            color: #ffffff;
            font-family: 'Abril Fatface', cursive;
            font-size: clamp(28px, 4vw, 44px);
            line-height: 1.15;
            text-align: center;
            margin: 0 0 14px 0;
        }
        .howto-lead {
            color: rgba(255, 255, 255, 0.9);
            font-size: 17px;
            line-height: 1.6;
            text-align: center;
            max-width: 740px;
            margin: 0 auto 36px auto;
        }
        .howto-steps {
            list-style: none;
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 22px;
            margin: 0 0 28px 0;
            padding: 0;
        }
        .howto-steps li {
            background-color: rgba(255, 255, 255, 0.07);
            border: 1px solid rgba(255, 198, 39, 0.4);
            border-radius: 18px;
            padding: 24px 18px;
            text-align: center;
        }
        .howto-num {
            display: inline-flex;
            align-items: center;
            justify-content: center;
            width: 42px;
            height: 42px;
            border-radius: 50%;
            background-color: var(--sk-gold);
            color: var(--sk-maroon);
            font-weight: 800;
            font-size: 19px;
            margin-bottom: 12px;
        }
        .howto-steps h3 {
            color: #ffffff;
            font-size: 17px;
            font-weight: 700;
            margin: 0 0 8px 0;
        }
        .howto-steps p {
            color: rgba(255, 255, 255, 0.85);
            font-size: 14px;
            line-height: 1.55;
            margin: 0;
        }
        .howto-note {
            color: #ffffff;
            font-size: 15px;
            line-height: 1.6;
            text-align: center;
            max-width: 760px;
            margin: 0 auto 32px auto;
            padding: 14px 20px;
            background-color: rgba(0, 0, 0, 0.18);
            border-radius: 14px;
        }
        .howto-note strong { color: var(--sk-gold); }
        .howto-actions { display: flex; flex-wrap: wrap; gap: 14px; justify-content: center; }
        .howto-btn-primary {
            display: inline-block;
            background-color: var(--sk-gold);
            color: var(--sk-maroon);
            font-weight: 800;
            text-transform: uppercase;
            letter-spacing: 1px;
            font-size: 14px;
            padding: 15px 30px;
            border-radius: 999px;
            text-decoration: none;
            transition: transform 0.2s, opacity 0.2s;
        }
        .howto-btn-primary:hover { transform: translateY(-2px); opacity: 0.92; }
        .howto-btn-outline {
            display: inline-block;
            border: 2px solid var(--sk-gold);
            color: var(--sk-gold);
            font-weight: 800;
            text-transform: uppercase;
            letter-spacing: 1px;
            font-size: 14px;
            padding: 13px 28px;
            border-radius: 999px;
            text-decoration: none;
            transition: background-color 0.2s, color 0.2s;
        }
        .howto-btn-outline:hover { background-color: var(--sk-gold); color: var(--sk-maroon); }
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
        /* Hero: on desktop, the left picture fills the height of the right words and buttons */
        .hero-row { align-items: center; }
        @media (min-width: 1024px) {
            .hero-row { align-items: stretch; }
            .hero-image-col { position: relative; }
            .hero-image-col .featured-image {
                position: absolute;
                inset: 0;
                width: 100%;
                height: 100%;
                max-width: none;
                object-fit: cover;
                object-position: center;
            }
        }
        /* Match the space above the Regional High-Traffic Impact box to the space below it (60px each) */
        #billboard-container { padding-bottom: 0; }
        .impact-section { padding-top: 10px; }
        @media (max-width: 1023px) {
            .hero-image-col .featured-image { width: 100%; max-width: 100%; height: auto; }
        }
        @media (max-width: 900px) { .howto-steps { grid-template-columns: repeat(2, 1fr); } }
        @media (max-width: 560px) {
            .howto-steps { grid-template-columns: 1fr; }
            .howto-card { padding: 32px 18px; }
        }
'''
s = s.replace(css_anchor, css + css_anchor)

# 3. Hero: stretch the picture to the height of the right column and add the How to Book button under the box
hero_old = '''            <div class="flex flex-col lg:flex-row items-center gap-12 lg:gap-32">
                <div class="w-full lg:w-1/2 flex justify-center">'''
hero_new = '''            <div class="hero-row flex flex-col lg:flex-row gap-12 lg:gap-32">
                <div class="hero-image-col w-full lg:w-1/2 flex justify-center">'''
assert s.count(hero_old) == 1
s = s.replace(hero_old, hero_new)

btn_old = '''                                <span class="btn-text">Message Scott Robinson</span>
                            </a>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <!-- Live Inventory Section -->'''
btn_new = '''                                <span class="btn-text">Message Scott Robinson</span>
                            </a>
                        </div>
                    </div>
                    <div class="flex justify-center">
                        <a href="#how-to-book" class="bg-[#FFC627] text-[#3E0100] font-bold uppercase text-sm py-4 px-8 rounded-full inline-flex items-center justify-center text-center leading-snug max-w-2xl shadow-lg transition-transform hover:-translate-y-1">
                            <span class="btn-text flex items-center justify-center text-center">How to Book Your Ad on one of our Digital Sign Locations <i data-lucide="chevron-down" class="w-4 h-4 ml-2 shrink-0"></i></span>
                        </a>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <!-- Live Inventory Section -->'''
assert s.count(btn_old) == 1
s = s.replace(btn_old, btn_new)

# 4. The How to Book section, placed after the Regional Impact section and before the CTA
sec_anchor = '    <!-- Elevation CTA Section -->'
assert s.count(sec_anchor) == 1
section = '''    <!-- How to Book Section (EXAMPLE PREVIEW) -->
    <section class="howto-section" id="how-to-book" aria-labelledby="howto-heading">
        <div class="max-w-[1400px] mx-auto">
            <div class="howto-card">
                <p class="howto-kicker">Digital Billboard Advertising</p>
                <h2 class="howto-h2" id="howto-heading">How to Book Your Ad on one of our Digital Sign Locations</h2>
                <p class="howto-lead">Booking your ad takes four simple steps. Call <a href="tel:8449074450" style="color: var(--sk-gold); font-weight: 700; text-decoration: underline;">844-907-4450</a> or send the quote form, and Scott will help you pick the best spots for your business.</p>
                <ol class="howto-steps">
                    <li>
                        <span class="howto-num">1</span>
                        <h3>Pick your spots and dates</h3>
                        <p>Tell us the locations you want, your start date, and how long your ad will run.</p>
                    </li>
                    <li>
                        <span class="howto-num">2</span>
                        <h3>Send your Ad or Creative Design</h3>
                        <p>Send your finished Ad or Creative Design, or ask us for a referral to a professional designer who can make one for you.</p>
                    </li>
                    <li>
                        <span class="howto-num">3</span>
                        <h3>Approve your ad</h3>
                        <p>We check your Ad or Creative Design and send it to you for approval before it goes on the signs.</p>
                    </li>
                    <li>
                        <span class="howto-num">4</span>
                        <h3>Your ad goes live</h3>
                        <p>Your ad starts on the date you chose and runs for the full time you booked.</p>
                    </li>
                </ol>
                <p class="howto-note"><strong>Ad or Creative Design format:</strong> PNG or JPG &middot; 2:1 ratio (width to height) &middot; Example: 1920 x 960 pixels</p>
                <div class="howto-actions">
                    <a class="howto-btn-primary" href="./Contact.html#contact-scott-form">Request a Quote</a>
                    <a class="howto-btn-outline" href="https://calendar.app.google/F2wnBXPMsmxFUwXA8" target="_blank" rel="noopener">Book an Appointment</a>
                </div>
            </div>
        </div>
    </section>

'''
s = s.replace(sec_anchor, section + sec_anchor)

# 5. Preview badge
body_anchor = '<body class="light-mode">'
assert s.count(body_anchor) == 1
s = s.replace(body_anchor, body_anchor + '\n    <div class="example-badge">EXAMPLE PREVIEW &mdash; How to Book section</div>')

open(out, "w", encoding="utf-8").write(s)
print("wrote", out, len(s), "bytes")

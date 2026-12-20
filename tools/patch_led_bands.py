# LED signs example page: use the same rotating light/dark bands
# as the live Events page (white, maroon, white, maroon, white, blue CTA).

s = open("led-signs-example.html", encoding="utf-8").read()

# 1. CTA color: match the home page light mode (rgb(69, 123, 157)).
old_cta = "            background-color: rgb(33, 158, 188); /* Mapped explicitly to bright mode request */"
new_cta = "            background-color: rgb(69, 123, 157); /* Same as the home page light mode */"
assert s.count(old_cta) == 1, f"cta color count {s.count(old_cta)}"
s = s.replace(old_cta, new_cta)

# 2. Add the band CSS (same rules as the Events page, plus card colors for the LED cards).
anchor = """        @media (max-width: 1024px) {
            .ex-grid-4, .ex-steps { grid-template-columns: repeat(2, 1fr); }"""
band_css = """        /* ===== Light / dark bands (same as the Events page) ===== */
        .ex-band { padding: 64px 0; }
        .ex-band-light { background-color: #ffffff; color: #111; transition: background-color 0.3s ease, color 0.3s ease; }
        .ex-band-maroon { background-color: var(--sk-maroon); color: #fff; }
        .ex-band-blue { background-color: var(--sk-scott-blue); color: #fff; }
        .dark-mode .ex-band-light { background-color: #1a1a1a; color: #fff; }
        .ex-band-light .ex-h2 { color: var(--sk-maroon); }
        .dark-mode .ex-band-light .ex-h2 { color: var(--sk-gold); }
        .ex-band-light .ex-lead { color: #222; }
        .dark-mode .ex-band-light .ex-lead { color: #fff; }
        .ex-band-light .ex-kicker { color: #8a5a00; }
        .dark-mode .ex-band-light .ex-kicker { color: var(--sk-gold); }
        .ex-band-light .ex-card { background: #fff; border: 2px solid var(--sk-gold); box-shadow: 0 6px 18px rgba(0, 0, 0, 0.08); }
        .ex-band-light .ex-card h3 { color: var(--sk-maroon); }
        .ex-band-light .ex-card p { color: #222; }
        .ex-band-light .ex-card a { color: #8a5a00; }
        .dark-mode .ex-band-light .ex-card { background: rgba(255, 255, 255, 0.06); border-color: rgba(255, 198, 39, 0.5); box-shadow: none; }
        .dark-mode .ex-band-light .ex-card h3 { color: var(--sk-gold); }
        .dark-mode .ex-band-light .ex-card p { color: #fff; }
        .dark-mode .ex-band-light .ex-card a { color: var(--sk-gold); }
        .ex-band-light .ex-photo { background: #fafafa; border-color: var(--sk-gold); color: #333; }
        .ex-band-light .ex-photo strong { color: #8a5a00; }
        .dark-mode .ex-band-light .ex-photo { background: rgba(0, 0, 0, 0.22); border-color: rgba(255, 198, 39, 0.75); color: rgba(255, 255, 255, 0.9); }
        .dark-mode .ex-band-light .ex-photo strong { color: var(--sk-gold); }
        body:not(.dark-mode) .ex-band-light .ex-note { background: #f4f4f4; border: 2px solid var(--sk-gold); color: #222; }
        body:not(.dark-mode) .ex-band-light .ex-note strong { color: var(--sk-maroon); }
        body:not(.dark-mode) .ex-band-maroon .ex-card {
            background-color: #ffffff;
            border-color: var(--sk-gold);
            box-shadow: 0 8px 22px rgba(0, 0, 0, 0.18);
        }
        body:not(.dark-mode) .ex-band-maroon .ex-card h3 { color: #b8860b; }
        body:not(.dark-mode) .ex-band-maroon .ex-card p { color: #222222; }
        body:not(.dark-mode) .ex-band-maroon .ex-card a { color: #8a5a00; }
        body:not(.dark-mode) .ex-band-blue { background-color: #ffffff; }
        body:not(.dark-mode) .ex-band-blue .ex-h2 { color: var(--sk-maroon); }
        body:not(.dark-mode) .ex-band-blue .ex-card { background-color: #ffffff; border-color: var(--sk-gold); box-shadow: 0 6px 18px rgba(0, 0, 0, 0.08); }
        body:not(.dark-mode) .ex-band-blue .ex-card h3 { color: var(--sk-maroon); }
        body:not(.dark-mode) .ex-band-blue .ex-card p { color: #222222; }
        body:not(.dark-mode) .ex-band-blue .ex-card a { color: #8a5a00; }
        body:not(.dark-mode) .ex-band-light.ex-red-band { background-color: var(--sk-maroon); color: #ffffff; }
        body:not(.dark-mode) .ex-band-light.ex-red-band .ex-h2 { color: var(--sk-gold); }
        body:not(.dark-mode) .ex-band-light.ex-red-band .ex-lead { color: #ffffff; }
        body:not(.dark-mode) .ex-band-light.ex-red-band .ex-kicker { color: var(--sk-gold); }
        body:not(.dark-mode) .ex-band-maroon.ex-black-band { background-color: #ffffff; }
        body:not(.dark-mode) .ex-band-maroon.ex-black-band .ex-h2 { color: var(--sk-maroon); }
        body:not(.dark-mode) .ex-band-maroon.ex-black-band .ex-faq details { background-color: #000000; border-color: var(--sk-gold); }
        body:not(.dark-mode) .ex-band-maroon.ex-black-band .ex-faq summary { color: #ffffff; }
        body:not(.dark-mode) .ex-band-maroon.ex-black-band .ex-faq .ex-answer { color: #ffffff; }
        .dark-mode .ex-band-maroon .ex-card { background-color: #000000; }
        .dark-mode .ex-band-blue { background-color: #000000; }
        .dark-mode .ex-band-light.ex-red-band { background-color: var(--sk-maroon); }
        .dark-mode .ex-band-light.ex-red-band .ex-card { background-color: #000000; }
        .dark-mode .ex-band-maroon.ex-black-band { background-color: #000000; }
        .dark-mode .ex-band-maroon.ex-black-band .ex-faq details { background-color: var(--sk-maroon); }
        body:not(.dark-mode) .services-cta-section .ex-btn-primary {
            background-color: var(--sk-gold);
            border-color: var(--sk-gold);
            color: var(--sk-maroon);
        }
        body:not(.dark-mode) .services-cta-section .ex-btn-outline {
            background-color: var(--sk-gold);
            border-color: var(--sk-gold);
            color: var(--sk-maroon);
        }
        body:not(.dark-mode) .services-cta-section .ex-btn-primary:hover,
        body:not(.dark-mode) .services-cta-section .ex-btn-outline:hover {
            background-color: var(--sk-maroon);
            border-color: var(--sk-maroon);
            color: #ffffff;
            transform: translateY(-2px);
            opacity: 1;
        }
        .dark-mode .services-cta-section .ex-btn-primary,
        .dark-mode .services-cta-section .ex-btn-outline {
            background-color: var(--sk-gold);
            border-color: var(--sk-gold);
            color: var(--sk-maroon);
        }
        .dark-mode .services-cta-section .ex-btn-primary:hover,
        .dark-mode .services-cta-section .ex-btn-outline:hover {
            background-color: #000000;
            border-color: #000000;
            color: #ffffff;
            opacity: 1;
        }
        @media (max-width: 768px) {
            .ex-band { padding: 48px 0; }
        }
"""
assert s.count(anchor) == 1, f"band css anchor count {s.count(anchor)}"
s = s.replace(anchor, band_css + anchor)

# 3. Split the single maroon wrapper into rotating bands.
def swap(old, new, label):
    global s
    assert s.count(old) == 1, f"{label} count {s.count(old)}"
    s = s.replace(old, new)

swap(
    """    <div class="services-content-wrapper">
        <div class="ex-inner">

            <section class="ex-section" id="led-signs">""",
    """    <div class="ex-band ex-band-light">
        <div class="ex-inner">
            <section class="ex-section" id="led-signs">""",
    "band 1 open",
)

swap(
    """            </section>

            <section class="ex-section" id="models">""",
    """            </section>
        </div>
    </div>

    <div class="ex-band ex-band-maroon">
        <div class="ex-inner">
            <section class="ex-section" id="models">""",
    "band 2 open",
)

swap(
    """            </section>

            <section class="ex-section" id="included">""",
    """            </section>
        </div>
    </div>

    <div class="ex-band ex-band-blue">
        <div class="ex-inner">
            <section class="ex-section" id="included">""",
    "band 3 open",
)

swap(
    """            </section>

            <section class="ex-section" id="lease-or-rent-to-own">""",
    """            </section>
        </div>
    </div>

    <div class="ex-band ex-band-light ex-red-band">
        <div class="ex-inner">
            <section class="ex-section" id="lease-or-rent-to-own">""",
    "band 4 open",
)

swap(
    """            </section>

            <section class="ex-section" id="faq">""",
    """            </section>
        </div>
    </div>

    <div class="ex-band ex-band-maroon ex-black-band">
        <div class="ex-inner">
            <section class="ex-section" id="faq">""",
    "band 5 open",
)

swap(
    """            </section>

        </div>
    </div>

    <div class="services-cta-section">""",
    """            </section>
        </div>
    </div>

    <div class="services-cta-section">""",
    "band 5 close",
)

# Final checks.
assert s.count('class="ex-band ') == 5, f"band count {s.count('class=\"ex-band ')}"
assert 'class="services-content-wrapper"' not in s
assert s.count('<div class="ex-inner">') == 5
assert s.count('<meta name="robots" content="noindex, nofollow">') == 1
assert 'EXAMPLE PREVIEW' in s

open("led-signs-example.html", "w", encoding="utf-8").write(s)
print("LED signs example page: rotating bands added")

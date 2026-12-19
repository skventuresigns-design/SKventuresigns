# Events & Fairs example page:
# 1. Remove the "Events & Fairs" kicker so it does not compete with the heading.
# 2. Break the long red background into light / dark bands like the other pages:
#    maroon hero -> white intro + photos -> maroon prices -> blue how it works
#    -> white what to know -> maroon questions -> teal call to action -> maroon footer.

PAGE = "events-example.html"

s = open(PAGE, encoding="utf-8").read()


def rep(old, new, count=1):
    global s
    assert s.count(old) == count, (s.count(old), old[:90])
    s = s.replace(old, new)


# ---------- 1. CSS for the bands and light-section text ----------
BAND_CSS = r'''        /* ===== Light / dark bands ===== */
        .ex-band { padding: 64px 0; }
        .ex-band-light { background-color: #ffffff; color: #111; transition: background-color 0.3s ease, color 0.3s ease; }
        .ex-band-maroon { background-color: var(--sk-maroon); color: #fff; }
        .ex-band-blue { background-color: var(--sk-scott-blue); color: #fff; }
        .dark-mode .ex-band-light { background-color: #1a1a1a; color: #fff; }
        .ex-band-light .ex-h2 { color: var(--sk-maroon); }
        .dark-mode .ex-band-light .ex-h2 { color: var(--sk-gold); }
        .ex-band-light .ex-lead { color: #222; }
        .dark-mode .ex-band-light .ex-lead { color: #fff; }
        .ex-band-light .ex-card { background: #fff; border: 2px solid var(--sk-gold); box-shadow: 0 6px 18px rgba(0, 0, 0, 0.08); }
        .ex-band-light .ex-card h3 { color: var(--sk-maroon); }
        .ex-band-light .ex-card p { color: #222; }
        .ex-band-light .ex-card a { color: #8a5a00; }
        .dark-mode .ex-band-light .ex-card { background: rgba(255, 255, 255, 0.06); border-color: rgba(255, 198, 39, 0.5); box-shadow: none; }
        .dark-mode .ex-band-light .ex-card h3 { color: var(--sk-gold); }
        .dark-mode .ex-band-light .ex-card p { color: #fff; }
        .dark-mode .ex-band-light .ex-card a { color: var(--sk-gold); }
        .ex-band-blue .ex-h2 { color: #fff; }
        .ex-band-blue .ex-steps li { background: #ffffff; border-color: #ffffff; box-shadow: 0 8px 22px rgba(0, 0, 0, 0.18); }
        .ex-band-blue .ex-steps h3 { color: var(--sk-maroon); }
        .ex-band-blue .ex-steps p { color: #222; }
        @media (max-width: 768px) {
            .ex-band { padding: 48px 0; }
        }
'''
rep("        /* ===== Event photo gallery ===== */", BAND_CSS + "        /* ===== Event photo gallery ===== */")

# ---------- 2. Section 1: intro + photos on a white band, kicker removed ----------
rep(
    '''    <div class="services-content-wrapper">
        <div class="ex-inner">

            <section class="ex-section" id="event-sign-rentals">
                <p class="ex-kicker ex-kicker-lg">Events &amp; Fairs</p>
                <h2 class="ex-h2">Make Your Event Easy to Find</h2>''',
    '''    <div class="ex-band ex-band-light">
        <div class="ex-inner">

            <section class="ex-section" id="event-sign-rentals">
                <h2 class="ex-h2">Make Your Event Easy to Find</h2>'''
)

# ---------- 3. Band boundaries between the sections ----------
rep(
    '''            </section>

            <section class="ex-section" id="prices">''',
    '''            </section>
        </div>
    </div>

    <div class="ex-band ex-band-maroon">
        <div class="ex-inner">
            <section class="ex-section" id="prices">'''
)

rep(
    '''            </section>

            <section class="ex-section" id="how-it-works">''',
    '''            </section>
        </div>
    </div>

    <div class="ex-band ex-band-blue">
        <div class="ex-inner">
            <section class="ex-section" id="how-it-works">'''
)

rep(
    '''            </section>

            <section class="ex-section" id="what-to-know">''',
    '''            </section>
        </div>
    </div>

    <div class="ex-band ex-band-light">
        <div class="ex-inner">
            <section class="ex-section" id="what-to-know">'''
)

rep(
    '''            </section>

            <section class="ex-section" id="faq">''',
    '''            </section>
        </div>
    </div>

    <div class="ex-band ex-band-maroon">
        <div class="ex-inner">
            <section class="ex-section" id="faq">'''
)

# ---------- 4. Close the last band before the call to action ----------
rep(
    '''            </section>

        </div>
    </div>

    <div class="services-cta-section">''',
    '''            </section>
        </div>
    </div>

    <div class="services-cta-section">'''
)

assert 'ex-kicker' not in s.split('</style>')[1], "kicker markup still in page body"
assert s.count('class="ex-band ') == 5
open(PAGE, "w", encoding="utf-8").write(s)
print("updated", PAGE, len(s), "bytes")

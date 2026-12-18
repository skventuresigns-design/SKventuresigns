# Update events-example.html: same-size kicker and H2, real event photos, "we are willing to travel" text.

path = "events-example.html"
s = open(path, encoding="utf-8").read()


def rep(old, new, count=1):
    global s
    assert s.count(old) == count, (s.count(old), old[:80])
    s = s.replace(old, new)


# 1. CSS: big kicker that matches the H2 size.
rep(
    "        .ex-kicker { color: var(--sk-gold); font-weight: 700; text-transform: uppercase; letter-spacing: 0.2em; font-size: 12px; text-align: center; margin: 0 0 10px; }\n",
    "        .ex-kicker { color: var(--sk-gold); font-weight: 700; text-transform: uppercase; letter-spacing: 0.2em; font-size: 12px; text-align: center; margin: 0 0 10px; }\n"
    "        .ex-kicker-lg { font-family: 'Abril Fatface', cursive; font-weight: 400; font-size: clamp(26px, 3.4vw, 40px); line-height: 1.2; letter-spacing: 0; text-transform: none; margin: 0 0 14px; }\n",
)

# 2. Kicker same size as heading.
rep(
    '                <p class="ex-kicker">Events &amp; Fairs</p>\n',
    '                <p class="ex-kicker ex-kicker-lg">Events &amp; Fairs</p>\n',
)

# 3. Lead: add "We are willing to travel."
rep(
    "Use it for a birthday, anniversary, graduation party, festival, fair, or business event.</p>",
    "Use it for a birthday, anniversary, graduation party, festival, fair, or business event. We are willing to travel.</p>",
)

# 4. Photo gallery: real photos from the repo images folder.
old_grid = '''                <div class="ex-grid ex-grid-3" aria-label="Event photo gallery">
                    <figure class="ex-photo-img">
                        <img src="./images/trailer.png" alt="S&amp;K Venture Signs mobile digital sign trailer with an event ad on the screen" loading="lazy">
                        <figcaption>Current site photo: S&amp;K mobile sign trailer. Your event photos can go here too.</figcaption>
                    </figure>
                    <div class="ex-photo"><strong>Photo slot</strong>Spittler Excavating trailer at Casey Popcorn Festival</div>
                    <div class="ex-photo"><strong>Photo slot</strong>Altorfer Rents trailer at Casey Popcorn Festival</div>
                    <div class="ex-photo"><strong>Photo slot</strong>Bike &amp; Hike billboard ad</div>
                    <div class="ex-photo"><strong>Photo slot</strong>Sign trailer with blank screen (rear view)</div>
                    <div class="ex-photo"><strong>Photo slot</strong>Your new 10 ft x 20 ft sign</div>
                </div>
                <p class="ex-note"><strong>Example note:</strong> The dashed boxes are photo spots for your event photos. The trailer photo is from your current website. We will copy your chosen photos into the site <code>images</code> folder when you send them.</p>'''
new_grid = '''                <div class="ex-grid ex-grid-3" aria-label="Event photo gallery">
                    <figure class="ex-photo-img">
                        <img src="./images/Rental.png" alt="S&amp;K Venture Signs mobile digital sign trailer for events" loading="lazy">
                        <figcaption>S&amp;K mobile digital sign trailer</figcaption>
                    </figure>
                    <figure class="ex-photo-img">
                        <img src="./images/Candy-Canes-on-Main-Casey-IL.png" alt="Candy Canes on Main event sign trailer in Casey, Illinois" loading="lazy">
                        <figcaption>Candy Canes on Main, Casey, IL</figcaption>
                    </figure>
                    <figure class="ex-photo-img">
                        <img src="./images/Altorfer-CaseyPopcornFestival-Casey-IL.png" alt="Altorfer trailer at the Casey Popcorn Festival in Casey, Illinois" loading="lazy">
                        <figcaption>Altorfer at the Casey Popcorn Festival, Casey, IL</figcaption>
                    </figure>
                    <figure class="ex-photo-img">
                        <img src="./images/HomeTownChristmas-Effingham-IL.png" alt="Home Town Christmas ad in Effingham, Illinois" loading="lazy">
                        <figcaption>Home Town Christmas, Effingham, IL</figcaption>
                    </figure>
                    <figure class="ex-photo-img">
                        <img src="./images/Olney-IL.png" alt="Event sign trailer at an event in Olney, Illinois" loading="lazy">
                        <figcaption>Event in Olney, IL</figcaption>
                    </figure>
                    <figure class="ex-photo-img">
                        <img src="./images/Montrose2.JPEG" alt="10 ft x 20 ft digital sign at the rodeo in Montrose, Illinois" loading="lazy">
                        <figcaption>10 ft x 20 ft sign at the rodeo, Montrose, IL</figcaption>
                    </figure>
                </div>'''
rep(old_grid, new_grid)

# 5. "Good to know" note: add travel.
rep(
    "<strong>Good to know:</strong> Multiple days may get a discount. Prices can change",
    "<strong>Good to know:</strong> Multiple days may get a discount. We are willing to travel. Prices can change",
)

# 6. Travel card: add travel.
rep(
    "                        <p>Prices can change for mileage over 50 miles. We are based in Effingham, Illinois. Call <a href=\"tel:8449074450\">844-907-4450</a> to check travel to your event.</p>",
    "                        <p>We are willing to travel. Prices can change for mileage over 50 miles. We are based in Effingham, Illinois. Call <a href=\"tel:8449074450\">844-907-4450</a> to check travel to your event.</p>",
)

# 7. FAQ (visible and schema): add travel.
rep(
    "Multiple days may get a discount. Mileage over 50 miles and sign availability can change the price.",
    "Multiple days may get a discount. We are willing to travel. Mileage over 50 miles and sign availability can change the price.",
    count=2,
)
rep(
    "We are based in Effingham, Illinois. Prices can change for mileage over 50 miles. Call 844-907-4450 to check travel to your event.",
    "We are willing to travel. We are based in Effingham, Illinois. Prices can change for mileage over 50 miles. Call 844-907-4450 to check travel to your event.",
)
rep(
    "We are based in Effingham, Illinois. Prices can change for mileage over 50 miles. Call <a href=\"tel:8449074450\">844-907-4450</a> to check travel to your event.",
    "We are willing to travel. We are based in Effingham, Illinois. Prices can change for mileage over 50 miles. Call <a href=\"tel:8449074450\">844-907-4450</a> to check travel to your event.",
)

open(path, "w", encoding="utf-8").write(s)
print("updated", path, len(s), "bytes")

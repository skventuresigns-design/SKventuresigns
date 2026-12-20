# Contact page: add a visible Office Hours card under the map.
# Same hours as the FAQ and the LocalBusiness data: Mon-Fri 10-7, Sat by appointment.

s = open("Contact.html", encoding="utf-8").read()

# 1. CSS: add before the booking CTA margin rule.
css_anchor = "        .booking-cta { margin-top: 50px; }\n"
assert s.count(css_anchor) == 1, "css anchor"
css_new = css_anchor + """
        /* Office hours card under the map */
        .office-hours {
            width: var(--map-width);
            max-width: 100%;
            margin-top: 18px;
            background: rgba(62, 1, 0, 0.92);
            border: 2px solid var(--sk-gold);
            border-radius: 16px;
            padding: 16px 22px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.35);
            text-align: left;
        }
        .office-hours-title {
            color: var(--sk-gold);
            font-family: Georgia, "Times New Roman", serif;
            font-size: 20px;
            font-weight: 600;
            margin: 0 0 8px 0;
        }
        .office-hours p {
            color: #ffffff;
            font-size: 15.5px;
            line-height: 1.6;
            margin: 0;
        }
        @media (max-width: 1024px) {
            .office-hours { width: 100%; }
        }
"""
s = s.replace(css_anchor, css_new)

# 2. HTML: office hours card after the map iframe box in the right column.
html_anchor = """                <!-- RIGHT Anchor: Interactive Satellite Map -->
                <div class="map-right-box">
                    <iframe 
                        src="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3084.717180456184!2d-88.55246472343236!3d39.12431713333334!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x887396603a167095%3A0x6e9491a5477d9f78!2s607%20W%20Clark%20Ave%2C%20Effingham%2C%20IL%2062401!5e1!3m2!1sen!2sus!4v1711234567890!5m2!1sen!2sus" 
                        width="100%" height="100%" style="border:0;" allowfullscreen="" loading="lazy">
                    </iframe>
                </div>
"""
assert s.count(html_anchor) == 1, f"html anchor count {s.count(html_anchor)}"
html_new = html_anchor + """
                <div class="office-hours" aria-label="Office Hours">
                    <h3 class="office-hours-title">Office Hours</h3>
                    <p>Monday to Friday: 10 AM to 7 PM<br>Saturday: By appointment</p>
                </div>
"""
s = s.replace(html_anchor, html_new)

open("Contact.html", "w", encoding="utf-8").write(s)
print("Contact.html office hours added")

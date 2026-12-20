# LED signs example page: put the Altamont High School photo in box 1
# and move the current box 1 photo (sales.png) to box 4.

s = open("led-signs-example.html", encoding="utf-8").read()

old = """                <div class="ex-grid ex-grid-4" aria-label="LED sign photos">
                    <figure class="ex-photo-img">
                        <img src="./images/sales.png" alt="Outdoor LED sign for American Legion Post 932, a sign from S&amp;K Venture Signs" loading="lazy">
                        <figcaption>Current site photo: an outdoor LED sign. This is a real sign from your website.</figcaption>
                    </figure>
                    <div class="ex-photo"><strong>Photo slot</strong>P6.35 C-Series product photo (waiting on Lecede permission)</div>
                    <div class="ex-photo"><strong>Photo slot</strong>P9.35 C-Series product photo (waiting on Lecede permission)</div>
                    <div class="ex-photo"><strong>Photo slot</strong>Photo of a sign you sold and installed (optional)</div>
                </div>
                <p class="ex-note"><strong>Example note:</strong> The dashed boxes are photo spots. We will add Lecede product photos only after they give permission. The small sign photo is from your current website.</p>"""

new = """                <div class="ex-grid ex-grid-4" aria-label="LED sign photos">
                    <figure class="ex-photo-img">
                        <img src="./images/AltamontHighSchool.png" alt="Outdoor LED sign for Altamont CUSD #10 with a digital message board, a sign from S&amp;K Venture Signs">
                        <figcaption>Altamont CUSD #10: an outdoor LED sign with a digital message board.</figcaption>
                    </figure>
                    <div class="ex-photo"><strong>Photo slot</strong>P6.35 C-Series product photo (waiting on Lecede permission)</div>
                    <div class="ex-photo"><strong>Photo slot</strong>P9.35 C-Series product photo (waiting on Lecede permission)</div>
                    <figure class="ex-photo-img">
                        <img src="./images/sales.png" alt="Outdoor LED sign for American Legion Post 932, a sign from S&amp;K Venture Signs" loading="lazy">
                        <figcaption>American Legion Post 932: an outdoor LED sign.</figcaption>
                    </figure>
                </div>
                <p class="ex-note"><strong>Example note:</strong> The dashed boxes are photo spots. We will add Lecede product photos only after they give permission. The two photos shown are real signs from your website.</p>"""

assert s.count(old) == 1, f"led photo block count {s.count(old)}"
s = s.replace(old, new)

assert s.count('src="./images/AltamontHighSchool.png"') == 1
assert s.count('src="./images/sales.png"') == 1

open("led-signs-example.html", "w", encoding="utf-8").write(s)
print("LED signs example page photos updated")

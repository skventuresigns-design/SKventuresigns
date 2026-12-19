# Home page "What We Do" section:
# - Remove the 2 spacer breaks above the cards and the 2 spacer breaks below the cards.
# - Make the space above and below the heading+subtitle block even (80px).
# - Make the space above and below the tagline picture even (80px).

s = open("index.html", encoding="utf-8").read()

# 1. Heading: drop the extra top margin (the section already has 80px top padding),
#    and give the subtitle a matching 80px bottom margin.
OLD = (
    '            <!-- Tagline image now sits above the cards -->\n'
    '            <h2 class="text-4xl md:text-5xl text-center mt-16 mb-3" style="color:#FFC627;">What We Do</h2>\n'
    '            <div class="gold-rule" style="margin: 0 auto 16px;"></div>\n'
    '            <p class="text-center text-white text-lg lg:whitespace-nowrap">Four ways S&amp;K Venture Signs helps you reach customers. Choose one to see the details.</p>\n'
    '            <br>\n'
    '            <br>\n'
)
NEW = (
    '            <h2 class="text-4xl md:text-5xl text-center mb-3" style="color:#FFC627;">What We Do</h2>\n'
    '            <div class="gold-rule" style="margin: 0 auto 16px;"></div>\n'
    '            <p class="text-center text-white text-lg lg:whitespace-nowrap mb-20">Four ways S&amp;K Venture Signs helps you reach customers. Choose one to see the details.</p>\n'
)
assert s.count(OLD) == 1
s = s.replace(OLD, NEW)

# 2. Tagline picture below the cards: 80px above (mt-20), none below
#    (the section already has 80px bottom padding). Remove the 2 breaks.
OLD2 = (
    '             <br>\n'
    '            <br>\n'
    '            <img src="./images/SK-tagline.png" alt="Digital sign advertising, rentals, sales, and repair" class="w-full max-w-[950px] mx-auto mb-12">\n'
)
NEW2 = (
    '            <img src="./images/SK-tagline.png" alt="Digital sign advertising, rentals, sales, and repair" class="w-full max-w-[950px] mx-auto mt-20">\n'
)
assert s.count(OLD2) == 1
s = s.replace(OLD2, NEW2)

open("index.html", "w", encoding="utf-8").write(s)
print("updated index.html")

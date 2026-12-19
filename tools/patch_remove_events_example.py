# Before deleting the old events-example.html:
# Point the links in the two preview pages to the live page events-and-fairs.html.

for name, expected in (("sign-repair-example.html", 1), ("pixel-guide-example.html", 2)):
    s = open(name, encoding="utf-8").read()
    old = 'href="./events-example.html"'
    assert s.count(old) == expected, (name, s.count(old))
    s = s.replace(old, 'href="./events-and-fairs.html"')
    assert "events-example" not in s
    open(name, "w", encoding="utf-8").write(s)
    print("updated", name, expected, "link(s)")

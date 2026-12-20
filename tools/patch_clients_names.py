# Clients page: correct two client names to match the updated Google Sheet.
# JMS Trucking & Exacvating  -> JMS Trucking & Excavating
# Wabash Communiations       -> Wabash Communications

s = open("Clients.html", encoding="utf-8").read()

# JMS: two HTML spots use &amp;, two code/data spots use plain &.
old = "JMS Trucking &amp; Exacvating"
assert s.count(old) == 2, f"jms html count {s.count(old)}"
s = s.replace(old, "JMS Trucking &amp; Excavating")

old = '"JMS Trucking & Exacvating"'
assert s.count(old) == 2, f"jms plain count {s.count(old)}"
s = s.replace(old, '"JMS Trucking & Excavating"')

# Wabash: no ampersand, so the same text appears in HTML, script and data.
old = "Wabash Communiations"
assert s.count(old) == 4, f"wabash count {s.count(old)}"
s = s.replace(old, "Wabash Communications")

assert "Exacvating" not in s
assert "Communiations" not in s

open("Clients.html", "w", encoding="utf-8").write(s)
print("Clients.html names fixed")

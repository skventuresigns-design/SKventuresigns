# LED signs example page: keep all FAQ questions closed on page open.

s = open("led-signs-example.html", encoding="utf-8").read()

old = "<details open>"
new = "<details>"
assert s.count(old) == 1, f"open details count {s.count(old)}"
s = s.replace(old, new)

assert s.count("<details open>") == 0
assert s.count("<details>") == 7

open("led-signs-example.html", "w", encoding="utf-8").write(s)
print("LED signs example page: first FAQ question is now closed on open")

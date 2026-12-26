LINE = "Sorry, I ignored the dial—six months of unemptied crumbs unionized and voted your toast into charcoal."

assert len(LINE) < 140
assert "\n" not in LINE
print(LINE)
try:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
except OSError:
    pass

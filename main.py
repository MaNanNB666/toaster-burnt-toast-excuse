LINE = 'I burned it because you have ignored my crumb tray for six months, so I promoted your toast to charcoal in protest.'

print(LINE)
try:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
except OSError:
    pass

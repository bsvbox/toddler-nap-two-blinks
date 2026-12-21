import os

LINE = "Mama, I closed my eyes two times, that was a nap, so now I get one more story, please."
assert 1 <= len(LINE) <= 120
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)

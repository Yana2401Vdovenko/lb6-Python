# program3_read_json.py

import json

with open("data.json", "r", encoding="utf-8") as f:
    data = json.load(f)

print("Дані з файлу:")

for surname, info in data.items():
    name, patronymic, year = info
    print(f"{surname} {name} {patronymic}, {year}")
import json

try:
    with open("kontaktlar.json", "r") as f:
        kontaktlar = json.load(f)

except FileNotFoundError:
    kontaktlar = {}

ism = input("Ismingizni kiriting: ")
tel = input("Tel.raqmezni kiriting: ")   

kontaktlar[ism] = tel

with open("kontaktlar.json", "w") as f:
    json.dump(kontaktlar, f, indent = 2, ensure_ascii = False)

print("Jami kontaktlar soni: ", len(kontaktlar))    




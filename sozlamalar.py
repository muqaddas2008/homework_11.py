import json

try:
    with open("sozlamalar.json", "r") as f:
        sozlamalar = json.load(f)

except FileNotFoundError:
    sozlamalar = {"til": "English", "tema": "dark", "ovoz": "on"} 

with open("sozlamalar.json", "w") as f:
    json.dump(sozlamalar, f, indent = 2, ensure_ascii = False)

kalit = input("Qaysi birini ozgartirmoqchisiz: ")
qiymat = input("Yangi qiymat kiriting: ")

if kalit in sozlamalar:
    sozlamalar[kalit] = qiymat 

    with open("sozlamar.json", "w") as f:
        json.dump(sozlamalar, f, indent = 2)

    print("Yangi sozlamalar: ", sozlamalar)

else:
    print("Bunday sozlama mavjud emas!")        

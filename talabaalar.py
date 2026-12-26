import json

with open("talabaalar.json", "r") as f:
    talabalar = json.load(f)

eng_yuqori = max(talabalar, key=lambda x: x["ball"]) 
ortacha = sum(x["ball"] for x in talabalar) / len(talabalar)  

otganlar = []

for x in talabalar:
    if x["ball"] > 70:
        otganlar.append(x)

print("Eng yuqori ball egasi: ", eng_yuqori["ism"])     
print("Ortacha ball: ", ortacha)

with open("otganlaar.json", "w") as f:
    json.dump(otganlar, f, indent = 2, ensure_ascii = False)

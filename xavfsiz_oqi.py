import json

def xavfsiz_oqi(fayl_nomi):
    try:
        with open(fayl_nomi, "r") as f:
            data = json.load(f)

        return data

    except FileNotFoundError:
        print("Fayl topilmadi!")
        return None

    except json.JSONDecodeError:
        print("JSON xato!")
        return None

natija = xavfsiz_oqi("sozlamalar.json")     
print(natija)  

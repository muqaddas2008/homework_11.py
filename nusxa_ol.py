def nusxa_ol(manba, nishon):
    try: 
        with open(manba, "rb") as fayl:
            data = fayl.read()

        with open(nishon, "wb") as new_fayl:
            baytlar_soni = new_fayl.write(data)

        return baytlar_soni

    except FileNotFoundError:
        return 0

natija = nusxa_ol("rasm.jpg", "rasm_nusxa.jpg")  
print("Nusxalangan baytlar soni: ", natija)      

#KEY PER DICT DALAM 1 LIST
siswas = [
    {"nama": "andi","nilai": 80,}, #1 DICT ISI BANYA FIELD
    {"nama": "septian","nilai": 70}
    ] #1 LIST

def siswas2(siswas):
    for item in siswas: #LIST SATU PERSATU
        for key in item:
            print(key, item[key])

print(siswas2(siswas))

#LOOP

data = ["X", "Y", "Z"]

def loop(data):
    for i in range(len(data)): #HITUNG BERDASARKAN JUMLAH LIST, 0 1 2 / -3 -2 -1
     print(i, data[i])

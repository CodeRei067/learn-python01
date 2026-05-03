#FILTER KEDUA KONDISINYA LULUS / TIDAK LULUS AKAN DILIST
data = [
    {"nama":"Andi","nilai":80},
    {"nama":"Budi","nilai":65},
    {"nama":"Sokka","nilai":90},
    {"nama":"Ciko","nilai":70}
]

def filter_lulus2(data):
    hasil = [] #WADAH BIKIN LIST #Global Variable

    for item in data:
        # hasil = [] #Local Variable
        if item["nilai"] >= 75: #JIKA "NILAI" TIAP DATA MELEBIHI ATAU SAMA DENGAN 75:
            item["status"] = "Lulus" #BERI STATUS "LULUS" KE TIAP ITEM YANG BENAR
        else:
            item["status"] = "Tidak Lulus" #BERI STATUS "TIDAK LULUS" KE TIAP ITEM YANG SALAH
 
        hasil.append(item)

    return hasil

print(filter_lulus2(data))
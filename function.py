data = [
    {"nama":"Andi","nilai":80},
    {"nama":"Budi","nilai":65},
    {"nama":"Sokka","nilai":90},
    {"nama":"Ciko","nilai":70}
]

#MENGHITUNG RATA-RATA NILAI SISWA
def hitung_rata_nilai(data): #FUNGSI, NAMA, PANGGIL "DATA"
    total = 0 #WADAH, DIMULAI DARI NOL
    for item in data: #UNTUK SETIAP ITEM DI DALAM "DATA" / AMBIL TIAP ITEM DALAM "DATA"
        print(item) #MENUNJUKAN TIAP ITEM DALAM "DATA"
        total += item["nilai"] #TAMBAHKAN TOTAL (0) DENGAN "NILAI" DI DALAM "DATA"
    
    return total / len("data") #MENGELUARKAN HASIL FUNGSI (PENJUMLAHAN DARI TOTAL) LALU BAGIKAN DENGAN JUMLAH "DATA"

print(hitung_rata_nilai(data)) #JALANKAN FUNGSI

# -------------------------------------------------------------------------------------------------------------------

#FILTER DATA
def filter_lulus(data):
    hasil = [] #WADAH

    for item in data:
        if item["nilai"] >= 75: #JIKA "NILAI" TIAP DATA MELEBIHI ATAU SAMA DENGAN 75:
            print("Lulus")  #KELUARKAN "LULUS"
            hasil.append(item) #APPEND = MENAMBAHKAN ITEM DALAM LIST = JIKA LULUS TAMBAHKAN KE DALAM LIST
        else:
            print("Tidak Lulus") #JIKA KURANG ATAU TIDAK SAMA DENGAN 75 KELUARKAN "TIDAK LULUS"

    return hasil

print(filter_lulus(data))
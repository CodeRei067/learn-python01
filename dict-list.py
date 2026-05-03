#KEY
siswa = {
    "nama": "andi",
    "nilai": 80,
} #1 DICT

def siswas(siswa):
    for key in siswa:
        print(key, siswa[key]) #AKAN PRINT NAMA : ANDI, NILAI : 80

print(siswas(siswa))

#-------------------------------------------------------------------------------------------

#URUTAN DATA
data = ["A","B","C"] # 1 LIST
data.append("D") #MENAMBAHKAN DATA KE ARRAY

print(data[-1]) #MEMANNGIL DATA BERDASARKAN POSISI -4 -3 -2 -1 ATAU 0 1 2 3 SESUAI A B C D
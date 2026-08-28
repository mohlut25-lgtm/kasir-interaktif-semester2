#latihan percabangan (IF- ELIF-ELSE)
#studi kasus menentukan maksimal SKS (sistem kredit semester)
#yang bisa di ambil pada semester 2 berdasarkan IPK semester

print("="*60)
print("Sistem pengisian KRS(Kartu Rencana Studi) Semester 2")
print("="*60)

#minta inputan data mahsiswa
nama = input("Masukkan Nama Anda: ")
ipk_smt1 = float(input("Masukkan IPK semester 1 anda: "))

#tentukan maksimal SKS berdasarkan IPK
print("="*60)
print(f"Nama: {nama}")
print(f"IPK Semester 1: {ipk_smt1}")
print("-"*60)

if ipk_smt1 >= 3.75:
    max_sks = 24
    kategori = "Sangat Baik - Prioritas Tinggi"
elif ipk_smt1 >= 3.25:
    max_sks = 22
    kategori = "Baik - Prioritas Tinggi"
elif ipk_smt1 >= 2.75:
    max_sks = 20
    kategori = "Cukup Baik"
elif ipk_smt1 >= 2.25:
    max_sks = 18
    kategori = "Cukup"
elif ipk_smt1 >= 1.75:
    max_sks = 16
    kategori = "Kurang"
else:
    max_sks = 12
    kategori = "Kritis - Perlu Perbaikan"

#tampilkan hasil
print(f"Kategori: {kategori}")
print(f"Anda diperbolehkan mengambil maksimal {max_sks} SKS")
print("="*60)
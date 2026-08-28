nama = "Lutfi"
umur = 20
# cara yang salah (akan eror)
# pesan = "Nama saya " + nama + ", umur " + umur

# cara yang benar
pesan = "Nama saya " + nama + ", umur " + str(umur)
print(pesan)

# Definisikan variabel panjang_nama dan panjang_pesan
panjang_nama = len(nama)
panjang_pesan = len(pesan)

print("Panjang nama:", panjang_nama)
print("Panjang pesan:", panjang_pesan)

nama = "Lutfi"
print(nama[0]) # L (karakter pertama)
print(nama[1]) # u (karakter kedua)
print(nama[2]) # t (karakter ketiga)

print(nama[-1]) # i (karakter terakhir)
print(nama[-2]) # f (karakter kedua dari belakang)

nama = "Python"
print(nama[0:3]) #pyt (index 0, 1, 2)
print(nama[2:5]) #tho (index 2, 3, 4)
print(nama[1:4]) #yth (index 1, 2 3)

print(nama[:3]) #pyt (dari awal sampai index 2)
print(nama[2:]) #thon (dari index 2 sampai akhir)
print(nama[:]) #python (seluruh string)

nama = "Alice"
nama_upper = nama.upper()
print(nama_upper) #ALICE
nama_lower = nama.lower()
print(nama_lower) #alice

nama = "moh lutfi"
nama_title = nama.title()
print(nama.title()) #Moh Lutfi
nama_capitaleze = nama.capitalize()
print(nama.capitalize) #Moh lutfi

nama = " Alice "
nama_strip = nama.strip()
print(nama_strip) # 'Alice'

kalimat = "I love java"
kalimat_baru = kalimat.replace("java", "python")
print(kalimat_baru) # I love python

nama = "Moh Lutfi Masduki"
jumlah_u = nama.count("u")
print(jumlah_u) #2

kalimat = "python programming"
posisi = kalimat.find("programming")
print(posisi) #7

kalimat = "Baris pertama\nBaris kedua"
print(kalimat)

data = "Nama:\tLutfi\nUmur:\t19"
print(data)

kalimat1 = "Dia berkata \"Hello\" kepada saya"
print(kalimat1)

kalimat2 = 'I\'m learning python'
print(kalimat2)

lokasi = "C:\\Users\\Lutfi\\Dekstop"
print(lokasi)
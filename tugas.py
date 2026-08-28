#TUGAS PERCABANGAN KHUSUS SEMESTER 2
#kasus: Penyeleksiana Mahasiswa Program Pertukaran Pelajar

#Input dari pengguna
ipk = float(input("Masukkan Nilai IPK Mahasiswa: "))
toefl = int(input("Masukkan skor TOEFL: "))

#Percabangan
if ipk >= 3.5 and toefl >= 500:
    print("Selamat! Anda LULUS seleksi program pertukaran pelajar.")
elif ipk >= 3.5 or toefl >= 500:
    print("Anda masuk dalam daftar TUNNGU  program.")
else:
    print("Mohon maaf, Anda TIDAK LULUS seleksi kali ini.")
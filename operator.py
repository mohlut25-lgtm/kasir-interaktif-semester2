
mtk = int(input("Masukkan nilai Matematika: "))
fisika = int(input("Masukkan nilai Fisika: "))

if mtk > 90 or fisika > 80:
    print("Anda lulus semua mata pelajaran")
else:
    print("Anda tidak lulus")


total = int(input("Masukkan total belanja: "))
anggota = input ("Apakah anda anggota?(ya/tidak): ")


if total > 100000 and anggota.lower() == "ya":
    print("Selamat! anda mendapatkan diskon spesial")
else:
    print("anda tidak mendapatkan diskon")


usia = int(input("Masukkan usia: "))
sim = input("Apakah anda memiliki SIM? (ya/tidak): ")


if not (usia > 18 and sim.lower() == "ya"):
    print("mohon maaf, Anda tidak diizinkan masuk")
else:
    print("Silahkan masuk")
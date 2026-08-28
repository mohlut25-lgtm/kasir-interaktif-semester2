# ==========================
# APLIKASI SEDERHANA
#===========================

print("===========================================")
print(" KASIR LUTFI MOBILE DEVELOPER ")
print("============================================")

print("\nDAFTAR BARANG")
print("1. Buku python     Rp 50.000")
print("2. Flashdiskh 2tb  Rp 300.000")
print("3. Mouse           Rp 120.000")

pilihan = int(input("\nPilih Barang (1-3): "))
jumlah = int(input("Jumlah Beli: "))

# Menentukan barang dan harga
if pilihan == 1:
    nama_barang = "Buku Python"
    harga = 50000

elif pilihan == 2:
    nama_barang = "falasdiskh"
    harga = 300000

elif pilihan == 3:
    nama_barang = "Mouse"
    harga = 120000

else:
    print("Pilihan tidak tersedia!")
    exit()

#Hitung subtotal
subtotal = harga * jumlah

#Diskom 10% jika subtotal >= 200000
if subtotal >= 200000:
    diskon = subtotal * 0.10
else:
    diskon = 0

# Setelah diskon
setelah_diskon = subtotal - diskon

#ppn 11%
ppn = setelah_diskon * 0.11

#Total akhir
total_bayar = setelah_diskon + ppn

#pembayaran
bayar = int(input("Jumlah Bayar: Rp"))

#kembalian
kembalian = bayar - total_bayar

# ======================================
# STRUK BELANJA
# ======================================

print("\n")
print("=====================================")
print("     STRUK BELANJA")
print("======================================")
print("Barang           : ", nama_barang)
print("Harga            :", harga)
print("Jumlah           :", jumlah)
print("Subtotal         :", subtotal)
print("Diskon           :", diskon)
print("PPN 11%          :", ppn)
print("-----------------------------------------")
print("Total Bayar      :", total_bayar)
print("Uang Bayar       :", bayar)
print("------------------------------------------")

if bayar >= total_bayar:
    print("Kembalian        : Rp", kembalian)
    print("Terima Kasih telah berbelanja.")
else:
    print("Mohon maaf uang anda kurang: Rp", abs (kembalian))

print("============================================")
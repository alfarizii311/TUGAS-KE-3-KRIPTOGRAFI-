import hashlib
import os
import time

os.system("cls" if os.name == "nt" else "clear")

print("=" * 55)
print("      SISTEM CEK PERUBAHAN DATA USER - MD5")
print("=" * 55)

# Input data awal
print("\n[ INPUT DATA USER AWAL ]")

nama = input("Masukkan Nama         : ")
email = input("Masukkan Email        : ")
no_hp = input("Masukkan Nomor HP     : ")

# Gabungkan data
data_awal = nama + email + no_hp

# Membuat hash MD5
hash_awal = hashlib.md5(data_awal.encode()).hexdigest()

print("\nMemproses data awal...")
time.sleep(1)

print("\n" + "=" * 55)
print("               DATA AWAL USER")
print("=" * 55)

print(f"Nama              : {nama}")
print(f"Email             : {email}")
print(f"Nomor HP          : {no_hp}")
print(f"Hash MD5 Awal     : {hash_awal}")

# Input data baru
print("\n\n[ INPUT DATA USER BARU ]")

nama_baru = input("Masukkan Nama Baru     : ")
email_baru = input("Masukkan Email Baru    : ")
no_hp_baru = input("Masukkan Nomor HP Baru : ")

# Gabungkan data baru
data_baru = nama_baru + email_baru + no_hp_baru

# Membuat hash baru
hash_baru = hashlib.md5(data_baru.encode()).hexdigest()

print("\nMemproses data baru...")
time.sleep(1)

print("\n" + "=" * 55)
print("               DATA BARU USER")
print("=" * 55)

print(f"Nama              : {nama_baru}")
print(f"Email             : {email_baru}")
print(f"Nomor HP          : {no_hp_baru}")
print(f"Hash MD5 Baru     : {hash_baru}")

# Membandingkan hash
print("\n\n" + "=" * 55)
print("          HASIL PENGECEKAN PERUBAHAN DATA")
print("=" * 55)

print(f"Hash Lama : {hash_awal}")
print(f"Hash Baru : {hash_baru}")

print("\nStatus Data : ", end="")

if hash_awal == hash_baru:
    print("DATA TIDAK BERUBAH")
else:
    print("DATA TELAH BERUBAH / DIMODIFIKASI")

print("=" * 55)
print("         PROGRAM SELESAI DIJALANKAN")
print("=" * 55)
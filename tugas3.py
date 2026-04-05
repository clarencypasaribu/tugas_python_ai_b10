# 1. Deklarasi Variabel
nama = "Clarency"            # string
umur = 21                # integer
tinggi = 167.5             # float
mahasiswa = True         # boolean
hobi = ["membaca", "bermain game", "coding", "musik", "olahraga"]  # list

# 2. Manipulasi String
print("\n=== Manipulasi String ===")
kalimat = "Halo guys"
print("Kalimat asli:", kalimat)
print("Gabungan:", kalimat + "! Nama saya " + nama + ".")
print("Panjang string:", len(kalimat))
print("Huruf besar:", kalimat.upper())
print("Huruf kecil:", kalimat.lower())

# 3. Operasi Matematika
print("\n=== Operasi Matematika ===")
a = 7
b = 3

print("Penjumlahan:", a + b)
print("Pengurangan:", a - b)
print("Perkalian:", a * b)
print("Pembagian:", a / b)
print("Pembagian bulat:", a // b)
print("Modulus:", a % b)

# 4. List dan Akses Elemen
print("\n== List ==")
print("List awal:", hobi)

print("Elemen pertama:", hobi[0])
print("Elemen terakhir:", hobi[-1])

# Menambahkan item
hobi.append("traveling")
print("Setelah ditambah:", hobi)

# Menghapus item
hobi.remove("bermain game")
print("Setelah dihapus:", hobi)

# 5. Input User
print("\n== Input User ==")
input_nama = input("Masukkan nama Anda: ")
input_umur = input("Masukkan umur Anda: ")

print("Halo, nama saya", input_nama, "dan umur saya", input_umur, "tahun.")

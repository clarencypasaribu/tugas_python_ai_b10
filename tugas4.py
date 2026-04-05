# ===== LIST =====
print("\n-- bagian list --")
data = ["apel", 10, 3.14, "jeruk", 25, "mangga"]
print("awal:", data)

print("pertama:", data[0])
print("terakhir:", data[-1])
print("slice:", data[1:5:2])

# ubah-ubah dikit
data.append("pisang")
data.insert(2, "anggur")
data.extend([100, "melon"])
print("setelah nambah:", data)

keluar = data.pop()
print("yang ke-pop:", keluar)

if "jeruk" in data:
    data.remove("jeruk")

print("akhir list:", data)

# ===== TUPLE =====
print("\n-- tuple --")
t = ("A", 20, 4.5, "B", True, "C")
print("tuple:", t)
print("panjang:", len(t))
print("index 2:", t[2])

a, b, c, *sisa = t
print("unpack:", a, b, c)
print("sisa:", sisa)

# ===== SET =====
print("\n-- set --")
a = {1,2,3,4,4,5}
b = {4,5,6,7,7,8}

print("A:", a)
print("B:", b)

print("union:", a | b)
print("irisan:", a & b)
print("beda:", a - b)
print("xor:", a ^ b)

# ===== DICT =====
print("\n-- dict --")
mhs = {
    "nama":"Clarency",
    "nim":"12345678",
    "angkatan":2023,
    "kota":"Jakarta"
}

mhs["jurusan"] = "Informatika"
mhs["kota"] = "Bandung"
del mhs["angkatan"]

print("data:", mhs)

for k,v in mhs.items():
    print(k,":",v)

# ===== NESTED =====
buku = [
    {"judul":"Laskar Pelangi","penulis":"Andrea Hirata","tahun":2005},
    {"judul":"Bumi","penulis":"Tere Liye","tahun":2014},
    {"judul":"Atomic Habits","penulis":"James Clear","tahun":2018},
    {"judul":"Filosofi Teras","penulis":"Henry Manampiring","tahun":2018}
]

print("\njudul buku:")
for x in buku:
    print(x["judul"])

baru = [x for x in buku if x["tahun"] >= 2015]
print("\n>=2015:")
for x in baru:
    print(x["judul"], x["tahun"])

# ===== COMPREHENSION =====
angka = list(range(1,21))

print("genap:",[x for x in angka if x%2==0])
print("kuadrat:",[x*x for x in angka])

map_dict = {x:("genap" if x%2==0 else "ganjil") for x in range(1,11)}
print("mapping:", map_dict)

kal = "Belajar Python Itu Menyenangkan"
huruf = {c.lower() for c in kal if c!=" "}
print("huruf unik:", huruf)

# ===== CEK =====
print("\n-- cek data --")

print("apel ada?", "apel" in data)
print("6 ada di set?", 6 in b)

if "apel" in data:
    print("posisi apel:", data.index("apel"))

if "durian" not in data:
    print("durian ga ada")

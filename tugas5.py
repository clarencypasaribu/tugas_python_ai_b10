def greet(nama: str) -> str:
    return f"Halo, {nama}!"


def tambah(a: float, b: float = 0.0) -> float:
    return a + b


def rata_rata(angka: list[float]) -> float:
    if not angka:
        return 0.0
    return round(sum(angka) / len(angka), 2)


class Student:
    def __init__(self, nama: str, nim: str, nilai=None):
        self.nama = nama
        self.nim = nim
        self.nilai = nilai if nilai is not None else []

    def tambah_nilai(self, skor: float):
        self.nilai.append(skor)

    def rata_nilai(self) -> float:
        return rata_rata(self.nilai)

    def status(self, threshold: float = 70.0) -> str:
        if self.rata_nilai() >= threshold:
            return "LULUS"
        return "TIDAK LULUS"

    def __str__(self):
        return f"Student(nama='{self.nama}', nim='{self.nim}', rata={self.rata_nilai()}, status={self.status()})"


if __name__ == "__main__":
    print("=== FUNCTIONS ===")
    print(greet("Clarency"))
    print("tambah(5, 7) =", tambah(5, 7))
    print("tambah(10) =", tambah(10))
    print("rata_rata([70, 55, 65]) =", rata_rata([70, 55, 65]))
    print("rata_rata([]) =", rata_rata([]))

    print("\n=== CLASS STUDENT ===")
    mhs1 = Student("Budi", "B")
    mhs1.tambah_nilai(80)
    mhs1.tambah_nilai(85)
    mhs1.tambah_nilai(90)

    mhs2 = Student("Siti", "C")
    mhs2.tambah_nilai(60)
    mhs2.tambah_nilai(70)
    mhs2.tambah_nilai(65)

    print(mhs1)
    print("Rata-rata:", mhs1.rata_nilai())
    print("Status:", mhs1.status())

    print()

    print(mhs2)
    print("Rata-rata:", mhs2.rata_nilai())
    print("Status:", mhs2.status())
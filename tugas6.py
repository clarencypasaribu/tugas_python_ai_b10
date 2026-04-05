import numpy as np
import pandas as pd
import os

np.random.seed(42)


class GradeBook:
    def __init__(self, df: pd.DataFrame):
        self.df = df

    def average(self) -> float:
        return float(self.df["nilai"].mean())

    def pass_rate(self, threshold: float = 70.0) -> float:
        jumlah_lulus = (self.df["nilai"] >= threshold).sum()
        return round((jumlah_lulus / len(self.df)) * 100, 2)

    def save_summary(self, path: str):
        jumlah_lulus = (self.df["status"] == "LULUS").sum()
        jumlah_tidak_lulus = (self.df["status"] == "TIDAK LULUS").sum()

        with open(path, "a", encoding="utf-8") as file:
            file.write("\n=== RINGKASAN GRADEBOOK ===\n")
            file.write(f"Jumlah data       : {len(self.df)}\n")
            file.write(f"Rata-rata nilai   : {self.average():.2f}\n")
            file.write(f"Persentase lulus  : {self.pass_rate():.2f}%\n")
            file.write(f"Jumlah lulus      : {jumlah_lulus}\n")
            file.write(f"Jumlah tidak lulus: {jumlah_tidak_lulus}\n")

    def __str__(self) -> str:
        return f"GradeBook(jumlah_data={len(self.df)}, rata_rata={self.average():.2f})"


if __name__ == "__main__":
    print("=== NUMPY ===")
    nilai_ujian = np.random.randint(50, 101, size=10)
    print("Array nilai:", nilai_ujian)

    rata_rata = np.mean(nilai_ujian)
    median = np.median(nilai_ujian)
    std_dev = np.std(nilai_ujian)
    nilai_min = np.min(nilai_ujian)
    nilai_max = np.max(nilai_ujian)

    print(f"Rata-rata        : {rata_rata:.2f}")
    print(f"Median           : {median:.2f}")
    print(f"Standar deviasi  : {std_dev:.2f}")
    print(f"Nilai minimum    : {nilai_min}")
    print(f"Nilai maksimum   : {nilai_max}")

    print("\n=== PANDAS ===")
    data = {
        "nama": ["Sella", "Jeje", "Agnes", "Eten", "Lauren"],
        "nim": ["A001", "A002", "A003", "A004", "A005"],
        "nilai": nilai_ujian[:5]
    }

    df = pd.DataFrame(data)
    df["status"] = df["nilai"].apply(lambda x: "LULUS" if x >= 70 else "TIDAK LULUS")

    print(df.head())

    jumlah_lulus = (df["status"] == "LULUS").sum()
    jumlah_tidak_lulus = (df["status"] == "TIDAK LULUS").sum()

    nama_file = "ringkasan_tugas6.txt"
    with open(nama_file, "w", encoding="utf-8") as file:
        file.write("=== RINGKASAN STATISTIK NUMPY ===\n")
        file.write(f"Rata-rata       : {rata_rata:.2f}\n")
        file.write(f"Median          : {median:.2f}\n")
        file.write(f"Standar deviasi : {std_dev:.2f}\n")
        file.write(f"Nilai minimum   : {nilai_min}\n")
        file.write(f"Nilai maksimum  : {nilai_max}\n")

        file.write("\n=== RINGKASAN DATAFRAME ===\n")
        file.write(f"Jumlah baris        : {len(df)}\n")
        file.write(f"Jumlah lulus        : {jumlah_lulus}\n")
        file.write(f"Jumlah tidak lulus  : {jumlah_tidak_lulus}\n")

    print("\n=== OOP: GRADEBOOK ===")
    gb = GradeBook(df)
    print(gb)
    print(f"Average   : {gb.average():.2f}")
    print(f"Pass rate : {gb.pass_rate():.2f}%")
    gb.save_summary(nama_file)

    print(f"\nRingkasan berhasil disimpan ke file: {os.path.abspath(nama_file)}")
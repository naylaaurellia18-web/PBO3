class Karyawan:
    def __init__(self, nik, nama, jabatan):
        self.nik = nik
        self.nama = nama
        self.jabatan = jabatan


class SistemKaryawan:
    def __init__(self):
        self.database_karyawan = []

    def tambah_karyawan(self, karyawan):
        # Cek NIK duplikat
        for k in self.database_karyawan:
            if k.nik == karyawan.nik:
                print("❌ NIK sudah ada! Data tidak ditambahkan.")
                return
        self.database_karyawan.append(karyawan)
        print("✅ Karyawan berhasil ditambahkan!")

    def cari_karyawan(self, nik):
        for k in self.database_karyawan:
            if k.nik == nik:
                print("\nData Karyawan Ditemukan:")
                print(f"NIK     : {k.nik}")
                print(f"Nama    : {k.nama}")
                print(f"Jabatan : {k.jabatan}")
                return
        print("❌ Karyawan tidak ditemukan.")

    def tampilkan_semua(self):
        if not self.database_karyawan:
            print("Belum ada data karyawan.")
            return
        
        print("\nDaftar Karyawan:")
        print("-" * 40)
        print(f"{'NIK':<10}{'Nama':<15}{'Jabatan':<15}")
        print("-" * 40)
        for k in self.database_karyawan:
            print(f"{k.nik:<10}{k.nama:<15}{k.jabatan:<15}")
        print("-" * 40)


# Program utama
def main():
    sistem = SistemKaryawan()

    while True:
        print("\n=== MENU ===")
        print("1. Tambah Karyawan")
        print("2. Cari Karyawan (NIK)")
        print("3. Lihat Semua")
        print("4. Keluar")

        pilihan = input("Pilihan: ")

        if pilihan == "1":
            nik = input("Masukkan NIK: ")
            nama = input("Masukkan Nama: ")
            jabatan = input("Masukkan Jabatan: ")
            karyawan = Karyawan(nik, nama, jabatan)
            sistem.tambah_karyawan(karyawan)

        elif pilihan == "2":
            nik = input("Masukkan NIK yang dicari: ")
            sistem.cari_karyawan(nik)

        elif pilihan == "3":
            sistem.tampilkan_semua()

        elif pilihan == "4":
            print("Terima kasih!")
            break

        else:
            print("Pilihan tidak valid!")


if __name__ == "__main__":
    main()
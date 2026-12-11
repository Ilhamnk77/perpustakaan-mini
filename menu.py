from model import Buku

class Menu:
    def __init__(self, data_perpustakaan):
        self.data_perpustakaan = data_perpustakaan

    def tampilkan_menu(self):
        while True:
            print("\n=== APLIKASI PERPUSTAKAAN MINI ===")
            print("1. Kelola Buku")
            print("2. Peminjaman")
            print("3. Pengembalian")
            print("4. Cari Buku")
            print("5. Keluar")

            pilihan = input("Pilih menu: ")

            if pilihan == "1":
                self.menu_kelola_buku()
            elif pilihan == "2":
                self.menu_peminjaman()
            elif pilihan == "3":
                self.menu_pengembalian()
            elif pilihan == "4":
                keyword = input("Masukkan kode atau judul buku: ")
                self.data_perpustakaan.cari_buku(keyword)
            elif pilihan == "5":
                print("Terima kasih telah menggunakan aplikasi.")
                break
            else:
                print("Pilihan tidak valid!")

    def menu_kelola_buku(self):
        while True:
            print("\n=== KELOLA BUKU ===")
            print("1. Tambah Buku")
            print("2. Tampilkan Buku")
            print("3. Ubah Buku")
            print("4. Hapus Buku")
            print("5. Kembali")

            pilihan = input("Pilih menu: ")

            if pilihan == "1":
                kode = input("Kode buku: ")
                judul = input("Judul buku: ")
                penulis = input("Nama penulis: ")

                try:
                    tahun = int(input("Tahun terbit: "))
                    buku = Buku(kode, judul, penulis, tahun)
                    self.data_perpustakaan.tambah_buku(buku)
                except ValueError:
                    print("Tahun harus berupa angka!")

            elif pilihan == "2":
                self.data_perpustakaan.tampilkan_buku()

            elif pilihan == "3":
                kode = input("Kode buku yang ingin diubah: ")
                judul = input("Judul baru: ")
                penulis = input("Penulis baru: ")

                try:
                    tahun = int(input("Tahun terbit baru: "))
                    self.data_perpustakaan.ubah_buku(
                        kode, judul, penulis, tahun
                    )
                except ValueError:
                    print("Tahun harus berupa angka!")

            elif pilihan == "4":
                kode = input("Kode buku yang ingin dihapus: ")
                self.data_perpustakaan.hapus_buku(kode)

            elif pilihan == "5":
                break

            else:
                print("Pilihan tidak valid!")

    def menu_peminjaman(self):
        kode = input("Masukkan kode buku yang ingin dipinjam: ")
        self.data_perpustakaan.pinjam_buku(kode)

    def menu_pengembalian(self):
        kode = input("Masukkan kode buku yang ingin dikembalikan: ")
        self.data_perpustakaan.kembalikan_buku(kode)
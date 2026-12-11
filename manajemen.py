STATUS_TERSEDIA = "Tersedia"
STATUS_DIPINJAM = "Dipinjam"


class DataPerpustakaan:
    def __init__(self):
        self.data_buku = {}

    # CREATE
    def tambah_buku(self, buku):
        kode = buku.kode_buku.strip().upper()

        if kode == "" or buku.judul.strip() == "":
            print("Kode dan judul tidak boleh kosong.")
        elif kode in self.data_buku:
            print("Kode buku sudah digunakan.")
        else:
            buku.kode_buku = kode
            self.data_buku[kode] = buku
            print("Buku berhasil ditambahkan.")

    # READ
    def tampilkan_buku(self):
        if not self.data_buku:
            print("Belum ada data buku.")
        else:
            for buku in self.data_buku.values():
                buku.tampilkan_info()

    # SEARCH
    def cari_buku(self, keyword):
        keyword = keyword.strip().lower()
        ditemukan = False

        for buku in self.data_buku.values():
            if (keyword in buku.kode_buku.lower()
                    or keyword in buku.judul.lower()):
                buku.tampilkan_info()
                ditemukan = True

        if not ditemukan:
            print("Buku tidak ditemukan.")

    # UPDATE
    def ubah_buku(self, kode_buku, judul, penulis, tahun):
        kode_buku = kode_buku.strip().upper()

        if kode_buku in self.data_buku:
            buku = self.data_buku[kode_buku]
            buku.judul = judul
            buku.penulis = penulis
            buku.tahun_terbit = tahun
            print("Data buku berhasil diubah.")
        else:
            print("Buku tidak ditemukan.")

    # DELETE
    def hapus_buku(self, kode_buku):
        kode_buku = kode_buku.strip().upper()

        if kode_buku in self.data_buku:
            buku = self.data_buku[kode_buku]

            if buku.status == STATUS_DIPINJAM:
                print("Buku sedang dipinjam, tidak bisa dihapus.")
            else:
                del self.data_buku[kode_buku]
                print("Buku berhasil dihapus.")
        else:
            print("Buku tidak ditemukan.")

    # PEMINJAMAN
    def pinjam_buku(self, kode_buku):
        kode_buku = kode_buku.strip().upper()

        if kode_buku in self.data_buku:
            buku = self.data_buku[kode_buku]

            if buku.status == STATUS_TERSEDIA:
                buku.status = STATUS_DIPINJAM
                print("Buku berhasil dipinjam.")
            else:
                print("Buku sedang dipinjam.")
        else:
            print("Buku tidak ditemukan.")

    # PENGEMBALIAN
    def kembalikan_buku(self, kode_buku):
        kode_buku = kode_buku.strip().upper()

        if kode_buku in self.data_buku:
            buku = self.data_buku[kode_buku]

            if buku.status == STATUS_DIPINJAM:
                buku.status = STATUS_TERSEDIA
                print("Buku berhasil dikembalikan.")
            else:
                print("Buku belum dipinjam.")
        else:
            print("Buku tidak ditemukan.")
STATUS_TERSEDIA = "Tersedia"
STATUS_DIPINJAM = "Dipinjam"


class DataPerpustakaan:
    """Mengelola seluruh data buku di perpustakaan."""

    def __init__(self):
        # key = kode buku, value = object Buku
        self.daftar_buku = {}

    # CREATE
    def tambah_buku(self, buku):
        kode = buku.kode.strip().upper()
        if kode == "" or buku.judul.strip() == "":
            return False, "Kode dan judul tidak boleh kosong."
        if kode in self.daftar_buku:
            return False, "Kode buku sudah dipakai."
        buku.kode = kode
        self.daftar_buku[kode] = buku
        return True, "Buku berhasil ditambahkan."

    # READ
    def tampilkan_semua(self):
        return list(self.daftar_buku.values())

    # SEARCH
    def cari_kode(self, kode):
        return self.daftar_buku.get(kode.strip().upper())

    def cari_judul(self, kata_kunci):
        kata_kunci = kata_kunci.strip().lower()
        hasil = []
        if kata_kunci == "":
            return hasil
        for buku in self.daftar_buku.values():
            if kata_kunci in buku.judul.lower():
                hasil.append(buku)
        return hasil

    # UPDATE (data yang dikosongkan tidak diubah)
    def ubah_buku(self, kode, judul="", penulis="", tahun=""):
        buku = self.cari_kode(kode)
        if buku is None:
            return False, "Buku tidak ditemukan."
        if judul:
            buku.judul = judul
        if penulis:
            buku.penulis = penulis
        if tahun:
            buku.tahun = tahun
        return True, "Data buku berhasil diubah."

    # DELETE
    def hapus_buku(self, kode):
        buku = self.cari_kode(kode)
        if buku is None:
            return False, "Buku tidak ditemukan."
        if buku.status == STATUS_DIPINJAM:
            return False, "Buku sedang dipinjam, tidak bisa dihapus."
        del self.daftar_buku[buku.kode]
        return True, "Buku berhasil dihapus."
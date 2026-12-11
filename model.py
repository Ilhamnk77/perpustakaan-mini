class Buku:
    def __init__(self, kode_buku, judul, penulis, tahun_terbit):
        self.kode_buku = kode_buku
        self.judul = judul
        self.penulis = penulis
        self.tahun_terbit = tahun_terbit
        self.status = "Tersedia"

    def tampilkan_info(self):
        print("Kode Buku     :", self.kode_buku)
        print("Judul         :", self.judul)
        print("Penulis       :", self.penulis)
        print("Tahun Terbit  :", self.tahun_terbit)
        print("Status        :", self.status)
        print("--------------------------------")
# Aplikasi Pengelolaan Perpustakaan Mini

## 1. Nama Aplikasi
Aplikasi Pengelolaan Perpustakaan Mini

## 2. Deskripsi Aplikasi
Aplikasi Pengelolaan Perpustakaan Mini merupakan program sederhana berbasis Python yang digunakan untuk membantu mengelola data buku di perpustakaan. Aplikasi ini dibuat menggunakan konsep Object Oriented Programming (OOP) dan penyimpanan data menggunakan dictionary.

Dengan aplikasi ini, pengguna dapat menambahkan, melihat, mencari, mengubah, dan menghapus data buku. Selain itu, pengguna juga dapat melakukan peminjaman dan pengembalian buku.

## 3. Tujuan Aplikasi
Tujuan pembuatan aplikasi ini adalah:
- Mempermudah pengelolaan data buku.
- Membantu mencatat status ketersediaan buku.
- Menerapkan konsep OOP dalam bahasa Python.
- Melatih kerja sama tim menggunakan Git dan GitHub.

## 4. Fitur Aplikasi
Fitur yang tersedia dalam aplikasi ini meliputi:

1. **Tambah Buku** – Menambahkan data buku baru.
2. **Tampilkan Buku** – Menampilkan seluruh data buku.
3. **Cari Buku** – Mencari buku berdasarkan kode atau judul.
4. **Ubah Buku** – Mengubah informasi buku.
5. **Hapus Buku** – Menghapus data buku.
6. **Peminjaman** – Mengubah status buku menjadi Dipinjam.
7. **Pengembalian** – Mengubah status buku menjadi Tersedia.

Data buku terdiri dari:
- Kode buku
- Judul buku
- Nama penulis
- Tahun terbit
- Status buku

## 5. Struktur File

perpustakaan-mini/
│
├── main.py
├── model.py
├── manajemen_data.py
├── menu.py
└── README.md

Penjelasan file:
- `main.py` : File utama untuk menjalankan aplikasi.
- `model.py` : Berisi class Buku dan atribut serta method-nya.
- `manajemen_data.py` : Mengelola data buku dan fitur CRUD, peminjaman, serta pengembalian.
- `menu.py` : Menampilkan menu dan menerima input dari pengguna.
- `README.md` : Berisi informasi mengenai aplikasi.

## 6. Teknologi yang Digunakan
- Bahasa pemrograman Python.
- Konsep Object Oriented Programming (OOP).
- Dictionary untuk menyimpan data buku.
- Git untuk mengelola versi kode.
- GitHub untuk kolaborasi dan penyimpanan repository.

## 7. Cara Instalasi dan Menjalankan

### Persyaratan
- Python sudah terinstal di komputer.
- Git sudah terinstal jika ingin mengambil proyek melalui repository.

### Mengambil Repository

git clone https://github.com/Ilhamnk77/perpustakaan-mini.git

### Masuk ke Folder Proyek

cd perpustakaan-mini

### Menjalankan Aplikasi

python main.py

Setelah program dijalankan, menu utama aplikasi akan ditampilkan di terminal.

## 8. Anggota Kelompok dan Pembagian Tugas

| No. | Nama Anggota            | Tugas                                                                                          |
|  1  | Ilham Nur Kristyantoko  | Leader, membuat main.py, mengintegrasikan kode, dan melakukan review serta merge Pull Request. |
|  2  | Savinka Audesta Alfiani | Membuat model.py yang berisi class Buku.                                                       |
|  3  | Aisyah Mutiara Rosyidah | Membuat manajemen_data.py untuk mengelola data buku.                                           |
|  4  | Arief Wicaksono         | Membuat menu.py sebagai tampilan menu aplikasi.                                                |

## 9. Penutup
Aplikasi Pengelolaan Perpustakaan Mini dibuat sebagai salah satu bentuk penerapan pemrograman berorientasi objek menggunakan Python. Melalui proyek ini, anggota kelompok dapat memahami pengelolaan data sederhana serta belajar bekerja sama menggunakan Git dan GitHub.
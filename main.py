
from model import Buku
from manajemen_data import DataPerpustakaan
from menu import Menu

def main():
    data_perpustakaan = DataPerpustakaan()
    menu = Menu(data_perpustakaan)

    menu.tampilkan_menu()

if __name__ == "__main__":
    main()

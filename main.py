from datetime import date, timedelta
from hotel.kamar import Kamar
from hotel.hotel import Hotel
from hotel.pelanggan import Pelanggan
from hotel.reservasi import Reservasi
from hotel.pembayaran import Pembayaran

hotel = Hotel("Grand Mulia")

hotel.tambahKamar(Kamar(101, "Deluxe", 450000, "Kasur empuk, AC"))
hotel.tambahKamar(Kamar(102, "Deluxe", 450000, "Kasur empuk, AC"))
hotel.tambahKamar(Kamar(201, "Suite", 800000, "View kota malam"))

def menu_hotel():
    while True:
        print("\n=== SISTEM HOTEL ===")
        print("1. Lihat kamar")
        print("2. Pesan kamar")
        print("3. Hapus kamar")
        print("4. Keluar")
        pilih = input("Pilih menu: ")

        # ===========================
        # 1. LIHAT KAMAR
        # ===========================
        if pilih == "1":
            print("\nDAFTAR KAMAR:")
            hotel.daftarKamarTersedia()

        # ===========================
        # 2. PESAN KAMAR
        # ===========================
        elif pilih == "2":
            tipe = input("Tipe kamar (Deluxe/Suite): ")
            kosong = hotel.cariKamarKosong(tipe)

            if not kosong:
                print("Tidak ada kamar tersedia.")
                continue

            kamar = kosong[0]
            nama = input("Nama pelanggan: ")
            hp = input("Nomor HP: ")

            # Tambahan: berapa malam
            malam = int(input("Ingin menginap berapa malam? "))
            masuk = date.today()
            keluar = masuk + timedelta(days=malam)

            pel = Pelanggan(nama, hp)
            reserv = Reservasi("RES001", pel, kamar, masuk, keluar)
            reserv.konfirmasi()
            hotel.tambahReservasi(reserv)

            bayar = Pembayaran("PAY001", reserv, "otomatis")
            bayar.proses()

            print("\n=== DETAIL RESERVASI ===")
            kamar.tampilkanDetail()
            print("Tanggal check-in :", masuk)
            print("Tanggal check-out:", keluar)
            print("Total malam      :", malam)
            print("Total harga      :", reserv.totalHarga)

        # ===========================
        # 3. HAPUS KAMAR
        # ===========================
        elif pilih == "3":
            nomor = int(input("Nomor kamar yang ingin dihapus: "))
            if hotel.hapusKamar(nomor):
                print("Kamar berhasil dihapus.")
            else:
                print("Kamar tidak ditemukan.")

        # ===========================
        # 4. KELUAR
        # ===========================
        elif pilih == "4":
            break

menu_hotel()

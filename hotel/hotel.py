class Hotel:
    def __init__(self, namaHotel):
        self.namaHotel = namaHotel
        self.daftarKamar = []
        self.daftarReservasi = []

    def tambahKamar(self, kamar):
        self.daftarKamar.append(kamar)

    def daftarKamarTersedia(self):
        for k in self.daftarKamar:
            print(f"Kamar {k.nomor} | {k.tipe} | Rp{k.harga} | Status: {k.status}")

    def cariKamarKosong(self, tipe):
        return [k for k in self.daftarKamar if k.tipe == tipe and k.status == "kosong"]

    def tambahReservasi(self, reservasi):
        self.daftarReservasi.append(reservasi)

    def hapusKamar(self, nomor):
        for k in self.daftarKamar:
            if k.nomor == nomor:
                self.daftarKamar.remove(k)
                return True
        return False

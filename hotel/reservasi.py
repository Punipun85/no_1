class Reservasi:
    def __init__(self, idRes, pelanggan, kamar, masuk, keluar):
        self.id = idRes
        self.pelanggan = pelanggan
        self.kamar = kamar
        self.masuk = masuk
        self.keluar = keluar
        self.totalHarga = self.hitungTotalHarga()

    def hitungTotalHarga(self):
        selisih = (self.keluar - self.masuk).days
        return selisih * self.kamar.harga

    def konfirmasi(self):
        self.kamar.booking()

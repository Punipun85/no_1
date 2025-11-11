class Kamar:
    def __init__(self, nomor, tipe, harga, deskripsi):
        self.nomor = nomor
        self.tipe = tipe
        self.harga = harga
        self.deskripsi = deskripsi
        self.status = "kosong"

    def tampilkanDetail(self):
        print(f"Kamar {self.nomor} | {self.tipe} | {self.status}")
        print(f"Harga: Rp{self.harga}/malam")
        print(f"Deskripsi: {self.deskripsi}")

    def booking(self):
        if self.status == "kosong":
            self.status = "terisi"
        else:
            raise Exception("Kamar sudah terisi.")

    def kosongkan(self):
        self.status = "kosong"

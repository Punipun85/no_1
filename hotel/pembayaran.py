class Pembayaran:
    def __init__(self, idPay, reservasi, metode):
        self.idPay = idPay
        self.reservasi = reservasi
        self.metode = metode
        self.status = "pending"

    def proses(self):
        self.status = "berhasil"
        print("Pembayaran berhasil diproses!")

"""Kasus 1: Resep kue = class, kue jadi = object."""


class Kue:
    def __init__(self, nama, rasa):
        self.nama = nama
        self.rasa = rasa
        self.sudah_matang = False

    def panggang(self):
        self.sudah_matang = True
        print(f"{self.nama} rasa {self.rasa} sudah matang!")

    def cek_status(self):
        status = "matang" if self.sudah_matang else "masih adonan"
        return f"Aku {self.nama} ({self.rasa}), status: {status}"


kue1 = Kue("Bolu", "coklat")
kue2 = Kue("Brownies", "keju")
print(kue1.cek_status())
kue1.panggang()
print(kue1.cek_status())
print(kue2.cek_status())  # kue2 tidak ikut matang

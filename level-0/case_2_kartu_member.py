"""Kasus 2: Kartu member kafe."""


class KartuMember:
    def __init__(self, nama, poin=0):
        self.nama = nama
        self.poin = poin

    def tambah_poin(self, jumlah):
        self.poin += jumlah

    def bisa_tukar_kopi(self):
        return self.poin >= 10

    def tampilkan(self):
        print(f"{self.nama}: {self.poin} poin")


budi = KartuMember("Budi")
sari = KartuMember("Sari", 12)
budi.tambah_poin(4)
budi.tampilkan()
sari.tampilkan()
print("Sari bisa tukar kopi gratis?", sari.bisa_tukar_kopi())

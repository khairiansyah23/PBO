class Buku:
    def __init__(self, judul, penulis):
        self.judul = judul
        self.penulis = penulis

    def tampilkan_info(self):
        print(f"Judul: {self.judul}")
        print(f"Penulis: {self.penulis}")

class Mahasiswa:
    def __init__(self, nama, nim):
        self.nama = nama
        self.nim = nim

    def pinjam_buku(self, buku):
        print(f"{self.nama} meminjam buku '{buku.judul}'")

    def kembalikan_buku(self, buku):
        print(f"{self.nama} mengembalikan buku '{buku.judul}'")

class Perpustakaan:
    def __init__(self):
        self.daftar_buku = []

    def tambah_buku(self, buku):
        self.daftar_buku.append(buku)
        print(f"Buku '{buku.judul}' berhasil ditambahkan.")

    def hapus_buku(self, buku):
        self.daftar_buku.remove(buku)
        print(f"Buku '{buku.judul}' berhasil dihapus.")

    def tampilkan_semua_buku(self):
        print("Daftar Buku di Perpustakaan:")
        for buku in self.daftar_buku:
            print(f"- {buku.judul} oleh {buku.penulis}")

buku1 = Buku("Laskar Pelangi", "Andrea Hirata")
buku2 = Buku("Perahu Kertas", "Dewi Lestari")


mhs1 = Mahasiswa("Khairiansyah", "2303")

perpus = Perpustakaan()

perpus.tambah_buku(buku1)
perpus.tambah_buku(buku2)

perpus.tampilkan_semua_buku()

mhs1.pinjam_buku(buku1)
mhs1.kembalikan_buku(buku1)

perpus.hapus_buku(buku2)

perpus.tampilkan_semua_buku()
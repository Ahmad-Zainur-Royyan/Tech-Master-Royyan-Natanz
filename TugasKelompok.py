from abc import ABC, abstractmethod

# =================================================
# Tugas Kelompok Tech Master Royyan Natanz
# =================================================
class BarangElektronik(ABC):
    def __init__(self, nama, harga_dasar):
        self.nama = nama
        self.__stok = 0
        self.__harga_dasar = harga_dasar

    # ================= ENCAPSULATION =================
    def get_stok(self):
        return self.__stok

    def tambah_stok(self, jumlah):
        if jumlah < 0:
            print(f"Gagal update stok {self.nama}! Stok tidak boleh negatif ({jumlah}).")
        else:
            self.__stok += jumlah
            print(f"Berhasil menambahkan stok {self.nama}: {jumlah} unit.")

    def _get_harga_dasar(self):
        return self.__harga_dasar

    # ================= ABSTRACT METHOD =================
    @abstractmethod
    def tampilkan_detail(self):
        pass

    @abstractmethod
    def hitung_harga_total(self, jumlah):
        pass


# =================================================
# CHILD CLASS: LAPTOP (INHERITANCE)
# =================================================
class Laptop(BarangElektronik):
    def __init__(self, nama, harga_dasar, processor):
        super().__init__(nama, harga_dasar)
        self.processor = processor

    def tampilkan_detail(self):
        print(f"[LAPTOP] {self.nama} | Proc: {self.processor}")

    def hitung_harga_total(self, jumlah):
        harga = self._get_harga_dasar()
        pajak = harga * 0.10
        subtotal = (harga + pajak) * jumlah
        return harga, pajak, subtotal


# =================================================
# CHILD CLASS: SMARTPHONE (INHERITANCE)
# =================================================
class Smartphone(BarangElektronik):
    def __init__(self, nama, harga_dasar, kamera):
        super().__init__(nama, harga_dasar)
        self.kamera = kamera

    def tampilkan_detail(self):
        print(f"[SMARTPHONE] {self.nama} | Cam: {self.kamera}")

    def hitung_harga_total(self, jumlah):
        harga = self._get_harga_dasar()
        pajak = harga * 0.05
        subtotal = (harga + pajak) * jumlah
        return harga, pajak, subtotal


# =================================================
# POLYMORPHISM: PROSES TRANSAKSI
# =================================================
def proses_transaksi(daftar_barang):
    print("\n--- STRUK TRANSAKSI ---")
    total_tagihan = 0

    for i, (barang, jumlah) in enumerate(daftar_barang, start=1):
        print(f"{i}. ", end="")
        barang.tampilkan_detail()

        harga, pajak, subtotal = barang.hitung_harga_total(jumlah)

        print(f" Harga Dasar: Rp {harga:,} | Pajak: Rp {pajak:,}")
        print(f" Beli: {jumlah} unit | Subtotal: Rp {subtotal:,}\n")

        total_tagihan += subtotal

    print("----------------------------------------")
    print(f"TOTAL TAGIHAN: Rp {total_tagihan:,}")
    print("----------------------------------------")


# =================================================
# MAIN PROGRAM (WAJIB ADA)
# =================================================
print("--- SETUP DATA ---")

# Admin membuat data produk
laptop1 = Laptop("ROG Zephyrus", 20_000_000, "Ryzen 9")
hp1 = Smartphone("iPhone 13", 15_000_000, "12MP")

# Admin update stok
laptop1.tambah_stok(10)
hp1.tambah_stok(-5)   # harus ditolak
hp1.tambah_stok(20)

# User membeli barang
keranjang = [
    (laptop1, 2),
    (hp1, 1)
]

# Proses transaksi
proses_transaksi(keranjang)

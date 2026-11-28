"""Model dan pola desain untuk pemesanan kantin kampus."""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass


def rupiah(nilai: int) -> str:
    return f"Rp{nilai:,}".replace(",", ".")


def bulatkan_persen(nilai: int, persen: int) -> int:
    """Hitung persentase integer Rupiah, membulatkan .5 ke atas."""
    return (nilai * persen + 50) // 100


class Produk(ABC):
    """Superclass abstrak yang menyimpan data umum produk kantin."""

    def __init__(self, kode: str, nama: str, harga: int) -> None:
        if not kode.strip():
            raise ValueError("Kode produk tidak boleh kosong.")
        if not nama.strip():
            raise ValueError("Nama produk tidak boleh kosong.")
        if isinstance(harga, bool) or not isinstance(harga, int) or harga <= 0:
            raise ValueError("Harga harus integer lebih besar dari nol.")
        self.kode = kode.strip().upper()
        self.nama = nama.strip()
        self.harga = harga

    @abstractmethod
    def hitung_harga(self, jumlah: int) -> int:
        """Kembalikan harga akhir untuk jumlah unit yang diminta."""

    def _validasi_jumlah(self, jumlah: int) -> None:
        if isinstance(jumlah, bool) or not isinstance(jumlah, int) or jumlah <= 0:
            raise ValueError("Jumlah harus integer lebih besar dari nol.")


class Makanan(Produk):
    def hitung_harga(self, jumlah: int) -> int:
        self._validasi_jumlah(jumlah)
        return self.harga * jumlah


class Minuman(Produk):
    BIAYA_KEMASAN = 1_000

    def hitung_harga(self, jumlah: int) -> int:
        self._validasi_jumlah(jumlah)
        return (self.harga + self.BIAYA_KEMASAN) * jumlah


class Camilan(Produk):
    MINIMUM_DISKON = 3
    DISKON_PERSEN = 5

    def hitung_harga(self, jumlah: int) -> int:
        self._validasi_jumlah(jumlah)
        subtotal = self.harga * jumlah
        if jumlah >= self.MINIMUM_DISKON:
            return subtotal - bulatkan_persen(subtotal, self.DISKON_PERSEN)
        return subtotal


class PaketKantin(Produk):
    def hitung_harga(self, jumlah: int) -> int:
        self._validasi_jumlah(jumlah)
        # Harga produk ini adalah harga satu paket, bukan harga komponennya.
        return self.harga * jumlah


class StrategiDiskon(ABC):
    @abstractmethod
    def hitung_diskon(self, subtotal: int) -> int:
        """Hitung nominal diskon dari subtotal."""

    @property
    @abstractmethod
    def nama(self) -> str:
        """Nama strategi untuk ditampilkan pada ringkasan."""


class TanpaDiskon(StrategiDiskon):
    @property
    def nama(self) -> str:
        return "Tanpa diskon"

    def hitung_diskon(self, subtotal: int) -> int:
        return 0


class DiskonMahasiswa(StrategiDiskon):
    @property
    def nama(self) -> str:
        return "Diskon mahasiswa (10%)"

    def hitung_diskon(self, subtotal: int) -> int:
        return bulatkan_persen(subtotal, 10)


class DiskonPromo(StrategiDiskon):
    @property
    def nama(self) -> str:
        return "Promo (5% / 20%)"

    def hitung_diskon(self, subtotal: int) -> int:
        persen = 20 if subtotal >= 500_000 else 5
        return bulatkan_persen(subtotal, persen)


@dataclass(frozen=True)
class BarisPesanan:
    produk: Produk
    jumlah: int
    harga_akhir: int


class Pesanan:
    """Pesanan memiliki daftar item dan strategi diskon (composition)."""

    def __init__(self, strategi_diskon: StrategiDiskon | None = None) -> None:
        self.baris: list[BarisPesanan] = []
        self.strategi_diskon = strategi_diskon or TanpaDiskon()

    def tambah_produk(self, produk: Produk, jumlah: int) -> None:
        harga_akhir = produk.hitung_harga(jumlah)
        self.baris.append(BarisPesanan(produk, jumlah, harga_akhir))

    def ganti_strategi(self, strategi: StrategiDiskon) -> None:
        self.strategi_diskon = strategi

    def subtotal(self) -> int:
        return sum(baris.harga_akhir for baris in self.baris)

    def diskon(self) -> int:
        return self.strategi_diskon.hitung_diskon(self.subtotal())

    def total(self) -> int:
        return self.subtotal() - self.diskon()

    def ringkasan(self, metode: str, nominal_dibebankan: int, biaya: int) -> str:
        garis = "=" * 54
        baris = [garis, "RINGKASAN PESANAN KANTIN".center(54), garis]
        for item in self.baris:
            baris.append(
                f"{item.produk.nama} x {item.jumlah:<3} "
                f"{rupiah(item.harga_akhir):>16}"
            )
        baris.extend(
            [
                "-" * 54,
                f"{'Subtotal':<34}{rupiah(self.subtotal()):>20}",
                f"{('Diskon - ' + self.strategi_diskon.nama):<34}{rupiah(self.diskon()):>20}",
                f"{'Total setelah diskon':<34}{rupiah(self.total()):>20}",
                f"{'Metode pembayaran':<34}{metode:>20}",
                f"{'Biaya layanan':<34}{rupiah(biaya):>20}",
                f"{'Total dibebankan':<34}{rupiah(nominal_dibebankan):>20}",
                garis,
            ]
        )
        return "\n".join(baris)


@dataclass(frozen=True)
class HasilPembayaran:
    metode: str
    nominal: int
    biaya: int
    total_dibebankan: int
    keterangan: str


class Pembayaran(ABC):
    nama: str

    @abstractmethod
    def bayar(self, nominal: int) -> HasilPembayaran:
        """Simulasikan pembayaran dan kembalikan ringkasan hasil."""

    @staticmethod
    def _validasi_nominal(nominal: int) -> None:
        if isinstance(nominal, bool) or not isinstance(nominal, int) or nominal < 0:
            raise ValueError("Nominal pembayaran harus integer nol atau lebih.")


class Transfer(Pembayaran):
    nama = "Transfer"

    def bayar(self, nominal: int) -> HasilPembayaran:
        self._validasi_nominal(nominal)
        return HasilPembayaran(self.nama, nominal, 0, nominal, "Transfer berhasil disimulasikan.")


class EWallet(Pembayaran):
    nama = "E-Wallet"

    def bayar(self, nominal: int) -> HasilPembayaran:
        self._validasi_nominal(nominal)
        return HasilPembayaran(self.nama, nominal, 0, nominal, "E-Wallet berhasil disimulasikan.")


class Kartu(Pembayaran):
    nama = "Kartu"
    BIAYA_PERSEN = 2

    def bayar(self, nominal: int) -> HasilPembayaran:
        self._validasi_nominal(nominal)
        biaya = bulatkan_persen(nominal, self.BIAYA_PERSEN)
        return HasilPembayaran(
            self.nama,
            nominal,
            biaya,
            nominal + biaya,
            "Pembayaran kartu berhasil disimulasikan.",
        )


class PembayaranFactory:
    """Memusatkan pembuatan objek metode pembayaran."""

    _METODE: dict[str, type[Pembayaran]] = {
        "transfer": Transfer,
        "ewallet": EWallet,
        "e-wallet": EWallet,
        "kartu": Kartu,
    }

    @staticmethod
    def buat(metode: str) -> Pembayaran:
        kelas = PembayaranFactory._METODE.get(metode.strip().lower())
        if kelas is None:
            raise ValueError("Metode pembayaran tidak tersedia.")
        return kelas()


class DasarLaporan:
    def aksi(self) -> list[str]:
        return ["ringkasan"]


class DapatDicetak:
    def aksi(self) -> list[str]:
        return ["cetak", *super().aksi()]  # type: ignore[misc]


class DapatDiekspor:
    def aksi(self) -> list[str]:
        return ["ekspor", *super().aksi()]  # type: ignore[misc]


class LaporanPesanan(DapatDicetak, DapatDiekspor, DasarLaporan):
    """Contoh mixin kooperatif untuk mengamati Method Resolution Order."""

    def aksi(self) -> list[str]:
        return ["laporan", *super().aksi()]

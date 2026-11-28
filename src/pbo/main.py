"""Sistem Pemesanan Kantin Kampus: model domain dan antarmuka terminal."""


class Produk:
    """Superclass yang menyimpan data umum produk kantin."""

    def __init__(self, kode, nama, harga):
        if not kode.strip():
            raise ValueError("Kode produk tidak boleh kosong.")
        if not nama.strip():
            raise ValueError("Nama produk tidak boleh kosong.")
        if isinstance(harga, bool) or not isinstance(harga, int) or harga <= 0:
            raise ValueError("Harga harus integer lebih besar dari nol.")
        self.kode = kode.strip().upper()
        self.nama = nama.strip()
        self.harga = harga

    def hitung_harga(self, jumlah):
        """Kembalikan harga akhir untuk jumlah unit yang diminta."""
        raise NotImplementedError

    def _validasi_jumlah(self, jumlah):
        if isinstance(jumlah, bool) or not isinstance(jumlah, int) or jumlah <= 0:
            raise ValueError("Jumlah harus integer lebih besar dari nol.")

    def _subtotal(self, jumlah):
        self._validasi_jumlah(jumlah)
        return self.harga * jumlah


class Makanan(Produk):
    def hitung_harga(self, jumlah):
        return self._subtotal(jumlah)


class Minuman(Produk):
    BIAYA_KEMASAN = 1_000

    def hitung_harga(self, jumlah):
        return self._subtotal(jumlah) + self.BIAYA_KEMASAN * jumlah


class Camilan(Produk):
    MINIMUM_DISKON = 3
    DISKON_PERSEN = 5

    def hitung_harga(self, jumlah):
        subtotal = self._subtotal(jumlah)
        if jumlah >= self.MINIMUM_DISKON:
            return subtotal - (subtotal * self.DISKON_PERSEN + 50) // 100
        return subtotal


class PaketKantin(Produk):
    def hitung_harga(self, jumlah):
        return self._subtotal(jumlah)


class StrategiDiskon:
    def hitung_diskon(self, subtotal):
        """Hitung nominal diskon dari subtotal."""
        raise NotImplementedError

    @property
    def nama(self):
        """Nama strategi untuk ditampilkan pada ringkasan."""
        raise NotImplementedError


class TanpaDiskon(StrategiDiskon):
    @property
    def nama(self):
        return "Tanpa diskon"

    def hitung_diskon(self, subtotal):
        return 0


class DiskonMahasiswa(StrategiDiskon):
    @property
    def nama(self):
        return "Diskon mahasiswa (10%)"

    def hitung_diskon(self, subtotal):
        return (subtotal * 10 + 50) // 100


class DiskonPromo(StrategiDiskon):
    @property
    def nama(self):
        return "Promo (5% / 20%)"

    def hitung_diskon(self, subtotal):
        persen = 20 if subtotal >= 500_000 else 5
        return (subtotal * persen + 50) // 100


class BarisPesanan:
    def __init__(self, produk, jumlah, harga_akhir):
        self.produk = produk
        self.jumlah = jumlah
        self.harga_akhir = harga_akhir


class Pesanan:
    """Pesanan memiliki daftar item dan strategi diskon (composition)."""

    def __init__(self, strategi_diskon=None):
        self.baris = []
        self.strategi_diskon = strategi_diskon or TanpaDiskon()

    def tambah_produk(self, produk, jumlah):
        self.baris.append(BarisPesanan(produk, jumlah, produk.hitung_harga(jumlah)))

    def ganti_strategi(self, strategi):
        self.strategi_diskon = strategi

    def subtotal(self):
        return sum(baris.harga_akhir for baris in self.baris)

    def diskon(self):
        return self.strategi_diskon.hitung_diskon(self.subtotal())

    def total(self):
        return self.subtotal() - self.diskon()

    def ringkasan(self, metode, nominal_dibebankan, biaya):
        garis = "=" * 54
        baris = [garis, "RINGKASAN PESANAN KANTIN".center(54), garis]
        for item in self.baris:
            baris.append(
                f"{item.produk.nama} x {item.jumlah:<3} "
                f"{('Rp' + format(item.harga_akhir, ',').replace(',', '.')):>16}"
            )
        baris.extend(
            [
                "-" * 54,
                f"{'Subtotal':<34}{('Rp' + format(self.subtotal(), ',').replace(',', '.')):>20}",
                (
                    f"{('Diskon - ' + self.strategi_diskon.nama):<34}"
                    f"{('Rp' + format(self.diskon(), ',').replace(',', '.')):>20}"
                ),
                (
                    f"{'Total setelah diskon':<34}"
                    f"{('Rp' + format(self.total(), ',').replace(',', '.')):>20}"
                ),
                f"{'Metode pembayaran':<34}{metode:>20}",
                f"{'Biaya layanan':<34}{('Rp' + format(biaya, ',').replace(',', '.')):>20}",
                (
                    f"{'Total dibebankan':<34}"
                    f"{('Rp' + format(nominal_dibebankan, ',').replace(',', '.')):>20}"
                ),
                garis,
            ]
        )
        return "\n".join(baris)


class HasilPembayaran:
    def __init__(
        self,
        metode,
        nominal,
        biaya,
        total_dibebankan,
    ):
        self.metode = metode
        self.nominal = nominal
        self.biaya = biaya
        self.total_dibebankan = total_dibebankan


class Pembayaran:
    def bayar(self, nominal):
        """Simulasikan pembayaran dan kembalikan ringkasan hasil."""
        raise NotImplementedError

    @staticmethod
    def _validasi_nominal(nominal):
        if isinstance(nominal, bool) or not isinstance(nominal, int) or nominal < 0:
            raise ValueError("Nominal pembayaran harus integer nol atau lebih.")


class Transfer(Pembayaran):
    nama = "Transfer"

    def bayar(self, nominal):
        self._validasi_nominal(nominal)
        return HasilPembayaran(self.nama, nominal, 0, nominal)


class EWallet(Pembayaran):
    nama = "E-Wallet"

    def bayar(self, nominal):
        self._validasi_nominal(nominal)
        return HasilPembayaran(self.nama, nominal, 0, nominal)


class Kartu(Pembayaran):
    nama = "Kartu"
    BIAYA_PERSEN = 2

    def bayar(self, nominal):
        self._validasi_nominal(nominal)
        biaya = (nominal * self.BIAYA_PERSEN + 50) // 100
        return HasilPembayaran(
            self.nama,
            nominal,
            biaya,
            nominal + biaya,
        )


class PembayaranFactory:
    """Memusatkan pembuatan objek metode pembayaran."""

    _METODE = (
        ("transfer", Transfer),
        ("ewallet", EWallet),
        ("e-wallet", EWallet),
        ("kartu", Kartu),
    )

    @staticmethod
    def buat(metode):
        metode = metode.strip().lower()
        kelas = next(
            (kelas for nama, kelas in PembayaranFactory._METODE if nama == metode),
            None,
        )
        if kelas is None:
            raise ValueError("Metode pembayaran tidak tersedia.")
        return kelas()


def data_menu():
    produk = [
        (Makanan, "Nasi Goreng", 20_000),
        (Minuman, "Es Teh", 8_000),
        (Camilan, "Keripik", 10_000),
        (PaketKantin, "Paket Nasi + Teh", 27_000),
    ]
    return [
        jenis(str(nomor), nama, harga)
        for nomor, (jenis, nama, harga) in enumerate(produk, start=1)
    ]


def _baca_integer(prompt, input_fn):
    try:
        return int(input_fn(prompt).strip())
    except ValueError as exc:
        raise ValueError("Masukkan bilangan bulat tanpa titik atau koma.") from exc


def _pilih_strategi(input_fn, print_fn):
    strategi = {"0": TanpaDiskon, "1": DiskonMahasiswa, "2": DiskonPromo}
    print_fn("\nStrategi diskon:")
    print_fn("0. Tanpa diskon")
    print_fn("1. Mahasiswa (10%)")
    print_fn("2. Promo (5% di bawah Rp500.000, selain itu 20%)")
    kelas = strategi.get(input_fn("Pilih strategi: ").strip())
    if kelas is None:
        raise ValueError("Pilihan strategi diskon tidak tersedia.")
    return kelas()


def _pilih_pembayaran(input_fn, print_fn):
    print_fn("\nMetode pembayaran:")
    print_fn("1. Transfer")
    print_fn("2. E-Wallet")
    print_fn("3. Kartu (biaya layanan 2%)")
    nama_metode = {"1": "transfer", "2": "ewallet", "3": "kartu"}.get(
        input_fn("Pilih metode: ").strip()
    )
    if nama_metode is None:
        raise ValueError("Pilihan metode pembayaran tidak tersedia.")
    return PembayaranFactory.buat(nama_metode)


def _buat_pesanan(menu, input_fn, print_fn):
    katalog = {produk.kode: produk for produk in menu}
    pesanan = Pesanan()
    print_fn("\nMasukkan nomor produk. Tekan Enter jika item sudah lengkap.")
    for produk in menu:
        print_fn(
            f"{produk.kode} | {produk.nama} | "
            f"{'Rp' + format(produk.harga, ',').replace(',', '.')}"
        )

    while True:
        kode = input_fn("Nomor produk: ").strip()
        if not kode:
            break
        produk = katalog.get(kode)
        if produk is None:
            print_fn("Produk tidak ditemukan.")
            continue
        try:
            jumlah = _baca_integer("Jumlah: ", input_fn)
            pesanan.tambah_produk(produk, jumlah)
            print_fn(f"{produk.nama} ditambahkan.")
        except ValueError as exc:
            print_fn(f"Input tidak valid: {exc}")

    if not pesanan.baris:
        print_fn("Pesanan dibatalkan karena belum ada produk.")
        return

    try:
        pesanan.ganti_strategi(_pilih_strategi(input_fn, print_fn))
        hasil = _pilih_pembayaran(input_fn, print_fn).bayar(pesanan.total())
    except ValueError as exc:
        print_fn(f"Pesanan tidak dapat diproses: {exc}")
        return

    print_fn(pesanan.ringkasan(hasil.metode, hasil.total_dibebankan, hasil.biaya))


def jalankan(input_fn=input, print_fn=print):
    menu = data_menu()
    print_fn("=== Sistem Pemesanan Kantin Kampus ===")
    while True:
        print_fn("\n1. Lihat menu kantin")
        print_fn("2. Buat pesanan")
        print_fn("0. Keluar")
        pilihan = input_fn("Pilih menu: ").strip()
        if pilihan == "0":
            print_fn("Terima kasih.")
            return
        if pilihan == "1":
            for produk in menu:
                print_fn(
                    f"{produk.kode} | {produk.nama} | "
                    f"{'Rp' + format(produk.harga, ',').replace(',', '.')}"
                )
        elif pilihan == "2":
            _buat_pesanan(menu, input_fn, print_fn)
        else:
            print_fn("Pilihan menu tidak valid.")


def main():
    try:
        jalankan()
    except (EOFError, KeyboardInterrupt):
        print("\nProgram dihentikan.")


if __name__ == "__main__":
    main()

"""Antarmuka terminal Sistem Pemesanan Kantin Kampus."""

from __future__ import annotations

from collections.abc import Callable

from pbo.models import (
    Camilan,
    DiskonMahasiswa,
    DiskonPromo,
    LaporanPesanan,
    Makanan,
    Minuman,
    PaketKantin,
    Pembayaran,
    PembayaranFactory,
    Pesanan,
    Produk,
    StrategiDiskon,
    TanpaDiskon,
    Transfer,
    rupiah,
)

Input = Callable[[str], str]
Output = Callable[..., None]


def data_menu() -> list[Produk]:
    return [
        Makanan("M001", "Nasi Goreng", 20_000),
        Minuman("D001", "Es Teh", 8_000),
        Camilan("C001", "Keripik", 10_000),
        PaketKantin("P001", "Paket Nasi + Teh", 27_000),
    ]


def _baca_integer(prompt: str, input_fn: Input) -> int:
    try:
        return int(input_fn(prompt).strip())
    except ValueError as exc:
        raise ValueError("Masukkan bilangan bulat tanpa titik atau koma.") from exc


def _pilih_strategi(input_fn: Input, print_fn: Output) -> StrategiDiskon:
    strategi = {
        "0": TanpaDiskon,
        "1": DiskonMahasiswa,
        "2": DiskonPromo,
    }
    print_fn("\nStrategi diskon:")
    print_fn("0. Tanpa diskon")
    print_fn("1. Mahasiswa (10%)")
    print_fn("2. Promo (5% di bawah Rp500.000, selain itu 20%)")
    pilihan = input_fn("Pilih strategi: ").strip()
    kelas = strategi.get(pilihan)
    if kelas is None:
        raise ValueError("Pilihan strategi diskon tidak tersedia.")
    return kelas()


def _pilih_pembayaran(input_fn: Input, print_fn: Output) -> Pembayaran:
    print_fn("\nMetode pembayaran:")
    print_fn("1. Transfer")
    print_fn("2. E-Wallet")
    print_fn("3. Kartu (biaya layanan 2%)")
    pilihan = input_fn("Pilih metode: ").strip()
    nama_metode = {"1": "transfer", "2": "ewallet", "3": "kartu"}.get(pilihan)
    if nama_metode is None:
        raise ValueError("Pilihan metode pembayaran tidak tersedia.")
    return PembayaranFactory.buat(nama_metode)


def _buat_pesanan(menu: list[Produk], input_fn: Input, print_fn: Output) -> None:
    katalog = {produk.kode: produk for produk in menu}
    pesanan = Pesanan()
    print_fn("\nMasukkan kode produk. Tekan Enter jika item sudah lengkap.")
    for produk in menu:
        print_fn(f"{produk.kode} | {produk.nama} | {rupiah(produk.harga)}")

    while True:
        kode = input_fn("Kode produk: ").strip().upper()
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
        pembayaran = _pilih_pembayaran(input_fn, print_fn)
        hasil = pembayaran.bayar(pesanan.total())
    except ValueError as exc:
        print_fn(f"Pesanan tidak dapat diproses: {exc}")
        return

    print_fn(pesanan.ringkasan(hasil.metode, hasil.total_dibebankan, hasil.biaya))
    print_fn(hasil.keterangan)


def _tampilkan_demo_mro(print_fn: Output) -> None:
    print_fn("MRO LaporanPesanan:")
    print_fn(" -> ".join(kelas.__name__ for kelas in LaporanPesanan.mro()))
    print_fn(f"Aksi kooperatif: {', '.join(LaporanPesanan().aksi())}")


def jalankan(input_fn: Input = input, print_fn: Output = print) -> None:
    menu = data_menu()
    print_fn("=== Sistem Pemesanan Kantin Kampus ===")
    while True:
        print_fn("\n1. Lihat menu kantin")
        print_fn("2. Buat pesanan")
        print_fn("3. Lihat demonstrasi MRO")
        print_fn("0. Keluar")
        pilihan = input_fn("Pilih menu: ").strip()
        if pilihan == "0":
            print_fn("Terima kasih.")
            return
        if pilihan == "1":
            for produk in menu:
                print_fn(f"{produk.kode} | {produk.nama} | {rupiah(produk.harga)}")
        elif pilihan == "2":
            _buat_pesanan(menu, input_fn, print_fn)
        elif pilihan == "3":
            _tampilkan_demo_mro(print_fn)
        else:
            print_fn("Pilihan menu tidak valid.")


def main() -> None:
    try:
        jalankan()
    except (EOFError, KeyboardInterrupt):
        print("\nProgram dihentikan.")

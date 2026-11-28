# Sistem Pemesanan Kantin Kampus

Aplikasi CLI Python untuk latihan inheritance, overriding, polymorphism, composition, Strategy Pattern, Factory Pattern, dan `uv`.

## Menyiapkan dan menjalankan

Gunakan Python sesuai `requires-python` pada `pyproject.toml` dan instal `uv`.

```bash
uv sync
uv run pbo
```

Data menu contoh hanya tersimpan selama aplikasi berjalan. Pilih produk, strategi diskon, dan metode pembayaran dari menu. Nilai uang dimasukkan sebagai integer Rupiah tanpa pemisah, misalnya `60000`.

## Desain

- `Produk` adalah superclass abstrak. `Makanan`, `Minuman`, `Camilan`, dan `PaketKantin` mengoverride `hitung_harga()` dan digunakan secara polymorphic.
- `Pesanan` memiliki daftar produk dan objek strategi diskon (composition).
- `StrategiDiskon` memiliki implementasi tanpa diskon, mahasiswa, dan promo.
- `PembayaranFactory` membuat objek Transfer, E-Wallet, atau Kartu; program utama tidak membuat class pembayaran konkret.
- `DapatDicetak` dan `DapatDiekspor` menunjukkan multiple inheritance, `super()`, serta inspeksi urutan MRO sebagai demonstrasi materi.

Aturan harga kategori dan biaya kartu yang tidak ditetapkan dalam modul merupakan asumsi demonstrasi yang dijelaskan di [requirements](docs/requirements.md). Detail perencanaan ada di [PRD](docs/PRD.md), dan naskah presentasi ada di [sini](docs/naskah_presentasi_3_orang.md).

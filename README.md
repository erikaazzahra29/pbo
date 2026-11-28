# Sistem Pemesanan Kantin Kampus

Aplikasi CLI Python untuk latihan inheritance, overriding, polymorphism, composition, Strategy Pattern, dan Factory Pattern.

## Menyiapkan dan menjalankan

Gunakan Python sesuai `requires-python` di `pyproject.toml` dan instal `uv`.

```bash
uv sync
uv run pbo
```

Data menu contoh hanya tersimpan selama aplikasi berjalan. Pilih nomor produk, strategi diskon, dan metode pembayaran dari menu. Masukkan nilai uang sebagai integer Rupiah tanpa pemisah, misalnya `60000`.

## Desain

- Seluruh logika produk, pesanan, diskon, pembayaran, dan CLI berada di `src/pbo/main.py`.
- `Produk` menjadi superclass bagi `Makanan`, `Minuman`, `Camilan`, dan `PaketKantin`; harga dihitung secara polymorphic.
- `Pesanan` memakai objek strategi diskon melalui composition.
- `PembayaranFactory` membuat objek Transfer, E-Wallet, atau Kartu; alur checkout tidak membuat class pembayaran konkret.
- Aturan harga kategori dan biaya kartu yang tidak ditetapkan dalam modul merupakan asumsi demonstrasi di [requirements](docs/requirements.md). Detail perencanaan ada di [PRD](docs/PRD.md), dan naskah presentasi ada di [sini](docs/naskah_presentasi_3_orang.md).

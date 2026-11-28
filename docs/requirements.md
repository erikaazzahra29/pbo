# Requirements: Sistem Pemesanan Kantin Kampus

## 1. Kebutuhan Fungsional

### FR-01 — Katalog contoh

Program menyediakan produk kantin contoh dengan kode, nama, harga satuan, dan jenis produk. Kode produk unik. Data hanya berada di memori selama aplikasi berjalan.

### FR-02 — Hierarki produk dan polymorphism

`Produk` menjadi superclass abstrak yang menyimpan dan memvalidasi kode, nama, dan harga. Program menyediakan sekurangnya empat subclass: `Makanan`, `Minuman`, `Camilan`, dan `PaketKantin`. Masing-masing mengimplementasikan `hitung_harga(jumlah)`. Kode checkout menghitung seluruh item dengan satu loop pemanggilan method tersebut, tanpa `if/elif` berdasarkan tipe produk.

### FR-03 — Validasi item

Jumlah harus integer positif dan kode harus menunjuk produk yang tersedia. Input salah atau jumlah nol/negatif ditolak dengan pesan yang jelas; item invalid tidak masuk ke pesanan.

### FR-04 — Perhitungan subtotal

Setiap produk menghitung harga sesuai jenisnya. Subtotal pesanan merupakan jumlah hasil `hitung_harga(jumlah)` untuk setiap item.

### FR-05 — Strategy Pattern diskon

Program menyediakan antarmuka `StrategiDiskon` dengan method `hitung_diskon(subtotal)` dan minimal tiga implementasi:

- `TanpaDiskon`: 0%.
- `DiskonMahasiswa`: 10% dari subtotal.
- `DiskonPromo`: 5% jika subtotal < Rp500.000; 20% jika subtotal ≥ Rp500.000.

`Pesanan` menerima dan menyimpan object strategi diskon (composition) serta mendelegasikan perhitungan padanya. Strategi aktif dapat diganti tanpa mengubah class `Pesanan`.

### FR-06 — Total pesanan

Sistem menghitung nilai diskon menggunakan pembulatan Rupiah terdekat, dengan 0,5 dibulatkan ke atas. Total setelah diskon adalah subtotal dikurangi diskon. Biaya pembayaran dihitung setelah total diskon.

### FR-07 — Factory Pattern pembayaran

Program menyediakan abstraksi pembayaran dengan method `bayar(nominal)` dan minimal tiga implementasi: `Transfer`, `EWallet`, dan `Kartu`. `PembayaranFactory.buat(metode)` membuat object yang sesuai. Pilihan tidak dikenal ditolak dengan `ValueError` yang jelas. Alur utama tidak membuat object class pembayaran konkret atau memiliki rangkaian `if/elif` untuk pembuatannya.

### FR-08 — Hasil pembayaran

Transfer dan e-wallet memproses nominal tanpa biaya tambahan. Kartu menambahkan biaya layanan 2% dari total setelah diskon. Hasil metode pembayaran menjelaskan metode dan nominal yang diproses/dibebankan. Ini simulasi, bukan transaksi keuangan nyata.

### FR-09 — Ringkasan transaksi

Ringkasan mencakup rincian produk, jumlah, harga akhir tiap baris, subtotal, strategi dan nilai diskon, total setelah diskon, metode pembayaran, biaya kartu jika ada, dan nominal pembayaran akhir.

### FR-10 — Demonstrasi MRO dan composition

Program menyediakan contoh kecil multiple inheritance dengan mixin `DapatDicetak` dan `DapatDiekspor`, class `LaporanPesanan`, pemanggilan kooperatif `super()`, serta cara melihat `LaporanPesanan.mro()`. Strategi diskon tetap dipasang ke `Pesanan` melalui composition, bukan inheritance.

## 2. Aturan Harga Demo

PDF tidak menetapkan formula harga kantin per subclass. Implementasi memakai default yang eksplisit berikut; formula ini dapat diganti tanpa mengubah checkout polymorphic:

| Subclass | Formula harga akhir |
| --- | --- |
| `Makanan` | harga satuan × jumlah |
| `Minuman` | (harga satuan + Rp1.000 biaya kemasan per item) × jumlah |
| `Camilan` | harga satuan × jumlah; jika jumlah ≥ 3, potongan 5% untuk item tersebut |
| `PaketKantin` | harga paket satuan × jumlah |

Diskon produk camilan masuk ke perhitungan harga item sebelum subtotal pesanan. Strategi pesanan kemudian diterapkan ke subtotal gabungan. Semua nilai adalah integer Rupiah dan dibulatkan ke Rupiah terdekat.

## 3. Kebutuhan Nonfungsional

- CLI, prompt, dan kesalahan menggunakan Bahasa Indonesia.
- Perhitungan uang memakai integer Rupiah, bukan floating point.
- Input tidak valid ditangani tanpa traceback yang tidak informatif.
- Logika domain dipisahkan dari interaksi terminal agar class dapat digunakan langsung.
- Tidak ada dependency runtime pihak ketiga; `uv` digunakan untuk environment, lockfile, dan entry point.
- Versi Python mengikuti `requires-python` di `pyproject.toml`.

## 4. Antarmuka Domain

- `Produk(kode, nama, harga)`; abstraksi method `hitung_harga(jumlah) -> int`.
- `Pesanan(strategi_diskon)`; menyimpan item dan strategi sebagai komposisi, serta menyediakan tambah item, ganti strategi, subtotal, diskon, dan total.
- `StrategiDiskon.hitung_diskon(subtotal) -> int`.
- `Pembayaran.bayar(nominal) -> hasil`; implementasi transfer, e-wallet, dan kartu.
- `PembayaranFactory.buat(metode) -> Pembayaran`.
- `LaporanPesanan` menunjukkan mixin/multiple inheritance dan MRO secara terisolasi dari checkout.

## 5. Kriteria Penerimaan

1. Keempat subclass dapat dimasukkan ke pesanan dan dihitung dalam satu loop polymorphic.
2. Harga makanan Rp20.000 × 2 menjadi Rp40.000; minuman Rp10.000 × 2 dengan biaya kemasan menjadi Rp22.000.
3. Tiga camilan seharga Rp10.000 menghasilkan Rp28.500 setelah potongan kategori 5%.
4. Subtotal Rp400.000 mendapat promo Rp20.000; subtotal Rp500.000 mendapat promo Rp100.000.
5. Diskon mahasiswa pada Rp100.000 adalah Rp10.000; tanpa diskon pada subtotal sama adalah Rp0.
6. Pesanan yang sama dapat mengganti strategi dan memperoleh hasil berbeda tanpa mengganti implementasi `Pesanan`.
7. Factory membuat masing-masing metode pembayaran; metode yang tidak dikenal ditolak.
8. Pembayaran kartu pada nominal Rp100.000 menampilkan biaya Rp2.000 dan total beban Rp102.000; transfer/e-wallet tetap Rp100.000.
9. Harga nonpositif, jumlah nonpositif, atau jumlah bukan integer ditolak.
10. Demo MRO memperlihatkan urutan class dan alur `super()`; `LaporanPesanan` menggunakan dua mixin berbeda.
11. Ringkasan menampilkan rincian, subtotal, diskon, total, metode dan nominal pembayaran.

## 6. `uv` dan Cara Menjalankan

```bash
uv sync
uv run pbo
```

Dependencies runtime tetap kosong pada MVP. Jika dependency baru memang diperlukan, tambahkan menggunakan `uv add <paket>`; dependency pengembangan menggunakan `uv add --dev <paket>`. Simpan `uv.lock` di version control.

## 7. Di Luar Cakupan

Persistensi, manajemen menu, akun mahasiswa terverifikasi, kupon jarak jauh, pembayaran/gateway sungguhan, refund, pajak, dan integrasi kantin produksi.

# PRD: Sistem Pemesanan Kantin Kampus

## Ringkasan

Aplikasi CLI untuk membuat ringkasan pesanan kantin dengan beberapa jenis produk, strategi diskon yang dapat diganti, dan metode pembayaran yang dibuat melalui factory. Proyek ini menerapkan materi Modul Praktikum PBO Pertemuan 10: inheritance, overriding, polymorphism, composition, Strategy Pattern, Factory Pattern, serta pengantar multiple inheritance dan MRO.

## Masalah dan Tujuan

Jika aturan harga, diskon, dan pembayaran ditumpuk di satu fungsi dengan banyak percabangan, program cepat sulit dibaca dan diperluas. Sistem ini memisahkan perilaku produk, algoritma diskon, dan proses pembayaran supaya aturan dapat ditambahkan tanpa membebani alur utama.

Tujuan MVP:

- Menghitung harga beberapa jenis produk melalui satu pemanggilan polymorphic `hitung_harga(jumlah)`.
- Memilih dan mengganti strategi diskon tanpa mengubah class `Pesanan`.
- Membuat metode pembayaran melalui `PembayaranFactory`, bukan dengan percabangan di program utama.
- Memvalidasi harga, jumlah, diskon, dan metode pembayaran serta menampilkan ringkasan pesanan.
- Menunjukkan composition untuk strategi pesanan dan contoh multiple inheritance/MRO yang kooperatif.

## Pengguna

- Kasir atau pengguna demo yang menyusun pesanan dan memilih diskon serta metode pembayaran.
- Mahasiswa yang mempelajari desain class, inheritance, polymorphism, composition, dan design pattern.

## Ruang Lingkup MVP

### Termasuk

- CLI Python dengan menu, katalog menu kantin contoh, dan satu pesanan dalam satu alur.
- Minimal empat subclass produk: `Makanan`, `Minuman`, `Camilan`, dan `PaketKantin`.
- Tiga strategi diskon: tanpa diskon, diskon mahasiswa, dan promo.
- Tiga metode pembayaran: transfer, e-wallet, dan kartu; pembayaran dipilih melalui factory.
- Ringkasan subtotal, nilai/persentase diskon, total setelah diskon, metode, biaya tambahan bila ada, dan hasil pembayaran.
- Validasi input dan pesan kesalahan yang mudah dipahami.
- Demonstrasi MRO melalui mixin kemampuan yang memiliki tanggung jawab berbeda.

### Tidak termasuk

- Database, akun/login, pembayaran sungguhan, integrasi gateway, stok/inventori, pajak, refund, dan laporan.
- Verifikasi status mahasiswa atau kupon promo ke layanan eksternal.

## Alur Utama

1. Pengguna melihat katalog dan memasukkan kode serta jumlah untuk satu atau lebih produk.
2. Program menghitung harga setiap produk dengan satu loop polymorphic, lalu menjumlahkannya sebagai subtotal.
3. Pengguna memilih strategi diskon. `Pesanan` mendelegasikan hitung diskon ke objek strategi yang dimilikinya.
4. Program menghitung total setelah diskon.
5. Pengguna memilih metode pembayaran; factory mengembalikan objek pembayaran yang sesuai.
6. Objek pembayaran memproses nominal dan mengembalikan keterangan hasil. Kartu menerapkan biaya layanan sesuai asumsi demo.
7. Program menampilkan ringkasan transaksi.

## Aturan Bisnis MVP

- Semua harga dan jumlah uang adalah integer Rupiah.
- Jumlah pembelian harus integer positif; harga produk harus integer positif.
- Diskon mahasiswa adalah 10% dari subtotal.
- Diskon promo adalah 5% jika subtotal di bawah Rp500.000 dan 20% jika subtotal Rp500.000 atau lebih.
- Diskon tanpa strategi bernilai 0%.
- Total setelah diskon = subtotal − nilai diskon.
- Metode kartu menambahkan biaya layanan 2% dari total setelah diskon. Transfer dan e-wallet tidak menambah biaya.
- Persentase diskon diterapkan pada subtotal gabungan setelah harga tiap jenis produk dihitung.
- Diskon mahasiswa/promo adalah pilihan demo; tidak ada verifikasi identitas atau kode promo.

## Ukuran Keberhasilan

- Semua jenis produk dapat diproses dalam satu loop tanpa pemeriksaan tipe subclass di alur utama.
- Strategi diskon dapat ditukar pada object pesanan dan mengubah hasil hitung tanpa mengubah `Pesanan`.
- Metode pembayaran dibuat melalui factory; pilihan tidak dikenal menghasilkan pesan yang jelas.
- Input tidak valid tidak menyebabkan traceback kepada pengguna.
- Ringkasan menampilkan komponen perhitungan secara konsisten dan dapat direproduksi.

## Batasan dan Asumsi

Modul menentukan arsitektur dan strategi, tetapi tidak menetapkan formula harga khusus untuk kategori kantin atau biaya kartu. Untuk membuat demo konkret, MVP menetapkan: makanan memakai harga satuan; minuman menambahkan biaya kemasan Rp1.000 per item; camilan mendapat potongan harga item 5% jika jumlah minimal tiga; paket kantin memakai harga paket per unit. Kartu menambahkan biaya layanan 2%. Angka-angka ini adalah asumsi contoh yang dapat diubah, bukan kebijakan resmi kantin.

Untuk contoh MRO, `DapatDicetak` dan `DapatDiekspor` merupakan mixin kemampuan yang berbeda. `LaporanPesanan` mewarisi keduanya dan menggunakan `super()` secara kooperatif; contoh tersebut bersifat edukatif dan tidak menjadi ketergantungan alur checkout.

## Project Management

- Python project dan dependency dikelola dengan `uv`; MVP tidak memerlukan dependency runtime pihak ketiga.
- Jalankan `uv sync` untuk menyiapkan environment dan `uv run pbo` untuk memulai CLI.
- Lockfile `uv.lock` dicatat agar resolusi dependency dapat direproduksi.

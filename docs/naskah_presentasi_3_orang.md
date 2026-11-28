# Naskah Presentasi: Sistem Pemesanan Kantin Kampus

**Pembicara:** 3 orang  
**Durasi:** sekitar 11–14 menit, termasuk demo CLI

**Arahan dalam tanda kurung siku tidak perlu dibacakan.**

---

## Pembicara 1 — Latar belakang dan inheritance produk (±4 menit)

**Pembicara 1:**

Selamat pagi/siang. Kami akan mempresentasikan **Sistem Pemesanan Kantin Kampus**, sebuah program CLI berbasis Python. Program ini dibuat untuk menunjukkan materi PBO Pertemuan 10, yaitu inheritance, overriding, polymorphism, composition, Strategy Pattern, dan Factory Pattern.

Masalah yang kami jadikan contoh adalah perhitungan harga pesanan kantin. Produk memiliki jenis berbeda, diskon bisa berganti, dan pembayaran juga memiliki beberapa metode. Jika seluruh aturan dimasukkan ke satu fungsi, fungsi tersebut akan dipenuhi percabangan dan semakin sulit dirawat. Karena itu, program memisahkan aturan-aturan tersebut ke class yang bertanggung jawab atas satu jenis perilaku.

Program memiliki menu untuk melihat produk, membuat pesanan, dan keluar. Katalog contoh terdiri dari makanan, minuman, camilan, dan paket kantin. Pengguna memilih nomor produk dan memasukkan jumlahnya. Setelah itu pengguna memilih strategi diskon dan metode pembayaran, kemudian program menampilkan ringkasan harga.

> Program ini tidak memerlukan dependency runtime pihak ketiga. Siapkan environment dengan `uv sync`, lalu jalankan CLI dengan `uv run pbo`.

Model domain dan alur CLI kini berada dalam satu file, `src/pbo/main.py`, sebagai entry point program.

Class utama pertama adalah superclass `Produk`. Class ini menyimpan kode, nama, dan harga umum serta menetapkan method `hitung_harga` yang diimplementasikan oleh setiap jenis produk.

Empat subclass yang digunakan adalah `Makanan`, `Minuman`, `Camilan`, dan `PaketKantin`. Semuanya mewarisi data produk, lalu mengoverride method `hitung_harga(jumlah)`. Makanan mengalikan harga dengan jumlah. Minuman juga menambahkan biaya kemasan Rp1.000 per item. Camilan memberi potongan item lima persen jika jumlahnya paling sedikit tiga. Paket kantin mengalikan harga satu paket dengan jumlah paket yang dipesan.

Rumus harga khusus kategori tersebut tidak ditetapkan oleh modul, jadi angka kemasan dan diskon camilan adalah asumsi demo yang kami nyatakan di requirements. Asumsi ini memudahkan kita melihat hasil overriding yang berbeda, dan dapat disesuaikan tanpa mengubah cara checkout memproses produk.

Saat setiap item dimasukkan, `Pesanan` memanggil `hitung_harga(jumlah)` pada object produk tersebut. Program tidak perlu memeriksa apakah item merupakan makanan, minuman, camilan, atau paket. Python menjalankan method milik subclass yang sesuai. Ini mengurangi percabangan berdasarkan tipe.

Selanjutnya, pembicara kedua akan menjelaskan komposisi dan Strategy Pattern untuk menghitung diskon.

---

## Pembicara 2 — Composition dan Strategy Pattern (±4 menit)

**Pembicara 2:**

Saya akan menjelaskan class `Pesanan` dan strategi diskon. Dalam desain ini, `Pesanan` memiliki daftar baris produk dan memiliki satu object strategi diskon. Hubungan “pesanan memiliki strategi” adalah composition atau relasi has-a. Pesanan bukanlah diskon; ia menggunakan strategi diskon.

Strategy Pattern memisahkan algoritma yang tujuannya sama, yaitu menghitung potongan, tetapi aturannya berbeda. Semua strategi memiliki method dengan kontrak yang sama, `hitung_diskon(subtotal)`. Program menyediakan `TanpaDiskon`, `DiskonMahasiswa`, dan `DiskonPromo`.

`TanpaDiskon` mengembalikan nol. `DiskonMahasiswa` menghitung sepuluh persen dari subtotal. `DiskonPromo` memberi lima persen jika subtotal kurang dari Rp500.000 dan dua puluh persen jika subtotal mulai dari Rp500.000. Nilai Rupiah tetap dihitung menggunakan integer. Perhitungan persentase menambahkan lima puluh sebelum pembagian integer agar nilai setengah Rupiah dibulatkan ke atas.

Saat pesanan dibuat, strategi default-nya adalah tanpa diskon. Object strategi dapat diganti melalui method `ganti_strategi`. Method `Pesanan.total` meminta strategi yang sedang terpasang menghitung potongannya, lalu mengurangi subtotal dengan hasil diskon. Dengan cara ini, class Pesanan tidak perlu mengetahui rumus spesifik masing-masing strategi.

Contohnya, subtotal Rp400.000 dengan strategi promo akan mendapatkan diskon lima persen, yaitu Rp20.000. Jika subtotalnya Rp500.000, diskonnya menjadi dua puluh persen atau Rp100.000. Kita juga dapat mengganti strategi menjadi diskon mahasiswa tanpa mengubah class `Pesanan`.

Dibandingkan menumpuk semua aturan di `if/elif` di dalam `Pesanan`, setiap strategi dapat dibaca dan diperiksa secara terpisah. Ketika strategi baru ditambahkan, implementasi baru cukup mengikuti kontrak yang sama. Alur pesanan tetap mendelegasikan perhitungan kepada object strategi yang dimilikinya.

Ada juga diskon di level produk camilan. Ini berbeda dari strategi diskon pesanan: harga camilan dihitung oleh subclass sebelum seluruh nilai item dijumlahkan menjadi subtotal. Setelah subtotal terbentuk, barulah strategi diskon pesanan diterapkan. Urutan ini dicatat agar perhitungan tidak membingungkan.

Selanjutnya pembicara ketiga akan menjelaskan Factory pembayaran dan menunjukkan demo program.

---

## Pembicara 3 — Factory dan demo (±4–6 menit)

Bagian pembayaran menggunakan abstraksi `Pembayaran` dengan method `bayar(nominal)`. Implementasinya adalah `Transfer`, `EWallet`, dan `Kartu`. Transfer dan e-wallet tidak menambahkan biaya. Kartu menambahkan biaya layanan dua persen dari total setelah diskon. Ini hanya simulasi, tidak ada transaksi keuangan nyata.

Class `PembayaranFactory` memusatkan pembuatan object metode pembayaran. Program utama mengirim nama metode ke `PembayaranFactory.buat`, lalu menerima object yang sesuai. Jadi kode alur utama tidak membuat `Transfer`, `EWallet`, atau `Kartu` secara langsung dengan rangkaian if/elif. Factory yang menangani pemilihan class konkret dan memberi pesan kesalahan jika metode tidak dikenal.

Ringkasan pembayaran menampilkan nama metode, biaya, dan total yang dibebankan. Misalnya, total setelah diskon Rp100.000 dengan kartu memiliki biaya Rp2.000 dan total beban Rp102.000.

> Sekarang kita demo. [Jalankan `uv run pbo`, pilih menu 2, lalu masukkan nomor produk `1` jumlah 2, `2` jumlah 2, dan `3` jumlah 3. Tekan Enter pada nomor produk untuk lanjut, pilih strategi diskon `2` dan metode pembayaran `3`.] Harga makanan menjadi Rp40.000. Minuman dua gelas berharga Rp18.000 karena setiap item menambah kemasan Rp1.000. Tiga camilan yang harga satuannya Rp10.000 menjadi Rp28.500 setelah potongan lima persen. Subtotalnya Rp86.500.

Pilih diskon promo. Karena subtotal masih di bawah Rp500.000, diskonnya lima persen, sekitar Rp4.325. Total setelah diskon menjadi Rp82.175. Pilih metode kartu. Biaya dua persen dibebankan setelah diskon, sekitar Rp1.644, sehingga total yang diproses sekitar Rp83.819 setelah pembulatan Rupiah.

Ringkasan menampilkan item dan jumlah, subtotal, strategi serta nominal diskon, total setelah diskon, metode pembayaran, biaya layanan, dan nominal yang dibebankan.

Sebagai rangkuman: inheritance digunakan karena makanan, minuman, camilan, dan paket adalah jenis produk. Overriding memberi tiap jenis aturan harga sendiri. Polymorphism membuat checkout memanggil method yang sama pada semua jenis produk. Composition menghubungkan pesanan dengan strategi diskon. Strategy memisahkan algoritma diskon. Factory memusatkan pembuatan metode pembayaran.

Terima kasih. Kami siap menerima pertanyaan.

---

## Panduan durasi

- Pembicara 1: sekitar 3½–4 menit.
- Pembicara 2: sekitar 3½–4 menit.
- Pembicara 3: sekitar 4–6 menit termasuk demo.
- Total: sekitar 11–14 menit, tergantung tempo bicara dan waktu menjalankan CLI.

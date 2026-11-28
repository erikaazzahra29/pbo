# Naskah Presentasi: Sistem Pemesanan Kantin Kampus

**Pembicara:** 3 orang  
**Durasi:** sekitar 12–14 menit, termasuk demo CLI  
**Arahan dalam tanda kurung siku tidak perlu dibacakan.**

---

## Pembicara 1 — Latar belakang dan inheritance produk (±4 menit)

**Pembicara 1:**

Selamat pagi/siang. Kami akan mempresentasikan **Sistem Pemesanan Kantin Kampus**, sebuah program CLI berbasis Python. Program ini dibuat untuk menunjukkan materi PBO Pertemuan 10, yaitu inheritance, overriding, polymorphism, composition, Strategy Pattern, Factory Pattern, serta pengantar multiple inheritance dan MRO.

Masalah yang kami jadikan contoh adalah perhitungan harga pesanan kantin. Produk memiliki jenis berbeda, diskon bisa berganti, dan pembayaran juga memiliki beberapa metode. Jika seluruh aturan dimasukkan ke satu fungsi, fungsi tersebut akan dipenuhi percabangan dan semakin sulit dirawat. Karena itu, program memisahkan aturan-aturan tersebut ke class yang bertanggung jawab atas satu jenis perilaku.

Program memiliki menu untuk melihat produk, membuat pesanan, melihat demo MRO, dan keluar. Katalog contoh terdiri dari makanan, minuman, camilan, dan paket kantin. Pengguna memasukkan kode dan jumlah setiap barang. Setelah itu pengguna memilih strategi diskon dan metode pembayaran, kemudian program menampilkan ringkasan harga.

> Project dikelola memakai `uv`. File `pyproject.toml` berisi metadata project dan entry point `pbo`, sedangkan `uv.lock` mengunci resolusi dependency. Tidak ada dependency runtime pihak ketiga. Untuk menjalankan program, gunakan `uv sync`, lalu `uv run pbo`.

Kode domain terdapat di `models.py`, sementara menu terminal dan alur input berada di `cli.py`. Pemisahan ini membuat model harga, strategi diskon, dan metode pembayaran dapat digunakan tanpa bergantung pada prompt terminal.

Class utama pertama adalah superclass abstrak `Produk`. Class ini menyimpan kode, nama, dan harga umum. Kata abstrak berarti class dasar ini menetapkan kontrak, tetapi tidak digunakan untuk membuat produk langsung karena setiap jenis produk harus menentukan sendiri cara menghitung harga akhir.

Empat subclass yang digunakan adalah `Makanan`, `Minuman`, `Camilan`, dan `PaketKantin`. Semuanya mewarisi data produk, lalu mengoverride method `hitung_harga(jumlah)`. Makanan mengalikan harga dengan jumlah. Minuman juga menambahkan biaya kemasan Rp1.000 per item. Camilan memberi potongan item lima persen jika jumlahnya paling sedikit tiga. Paket kantin mengalikan harga satu paket dengan jumlah paket yang dipesan.

Rumus harga khusus kategori tersebut tidak ditetapkan oleh modul, jadi angka kemasan dan diskon camilan adalah asumsi demo yang kami nyatakan di requirements. Asumsi ini memudahkan kita melihat hasil overriding yang berbeda, dan dapat disesuaikan tanpa mengubah cara checkout memproses produk.

Polymorphism terlihat di satu loop yang memanggil `hitung_harga(jumlah)` untuk setiap produk. Loop tidak perlu memeriksa apakah item merupakan makanan, minuman, camilan, atau paket. Python menjalankan method milik subclass yang sesuai. Ini mengurangi percabangan berdasarkan tipe.

Selanjutnya, pembicara kedua akan menjelaskan komposisi dan Strategy Pattern untuk menghitung diskon.

---

## Pembicara 2 — Composition dan Strategy Pattern (±4 menit)

**Pembicara 2:**

Saya akan menjelaskan class `Pesanan` dan strategi diskon. Dalam desain ini, `Pesanan` memiliki daftar baris produk dan memiliki satu object strategi diskon. Hubungan “pesanan memiliki strategi” adalah composition atau relasi has-a. Pesanan bukanlah diskon; ia menggunakan strategi diskon.

Strategy Pattern memisahkan algoritma yang tujuannya sama, yaitu menghitung potongan, tetapi aturannya berbeda. Semua strategi memiliki method dengan kontrak yang sama, `hitung_diskon(subtotal)`. Program menyediakan `TanpaDiskon`, `DiskonMahasiswa`, dan `DiskonPromo`.

`TanpaDiskon` mengembalikan nol. `DiskonMahasiswa` menghitung sepuluh persen dari subtotal. `DiskonPromo` memberi lima persen jika subtotal kurang dari Rp500.000 dan dua puluh persen jika subtotal mulai dari Rp500.000. Nilai Rupiah tetap dihitung menggunakan integer. Fungsi pembulatan menambahkan lima puluh sebelum pembagian integer agar nilai setengah Rupiah dibulatkan ke atas.

Saat pesanan dibuat, strategi default-nya adalah tanpa diskon. Object strategi dapat diganti melalui method `ganti_strategi`. Method `Pesanan.total` meminta strategi yang sedang terpasang menghitung potongannya, lalu mengurangi subtotal dengan hasil diskon. Dengan cara ini, class Pesanan tidak perlu mengetahui rumus spesifik masing-masing strategi.

Contohnya, subtotal Rp400.000 dengan strategi promo akan mendapatkan diskon lima persen, yaitu Rp20.000. Jika subtotalnya Rp500.000, diskonnya menjadi dua puluh persen atau Rp100.000. Kita juga dapat mengganti strategi menjadi diskon mahasiswa tanpa mengubah class `Pesanan`.

Dibandingkan menumpuk semua aturan di `if/elif` di dalam `Pesanan`, setiap strategi dapat dibaca dan diperiksa secara terpisah. Ketika strategi baru ditambahkan, implementasi baru cukup mengikuti kontrak yang sama. Alur pesanan tetap mendelegasikan perhitungan kepada object strategi yang dimilikinya.

Ada juga diskon di level produk camilan. Ini berbeda dari strategi diskon pesanan: harga camilan dihitung oleh subclass sebelum seluruh nilai item dijumlahkan menjadi subtotal. Setelah subtotal terbentuk, barulah strategi diskon pesanan diterapkan. Urutan ini dicatat agar perhitungan tidak membingungkan.

Selanjutnya pembicara ketiga akan menjelaskan Factory pembayaran, MRO, dan menunjukkan demo program.

---

## Pembicara 3 — Factory, MRO, dan demo (±4–6 menit)

Bagian pembayaran menggunakan abstraksi `Pembayaran` dengan method `bayar(nominal)`. Implementasinya adalah `Transfer`, `EWallet`, dan `Kartu`. Transfer dan e-wallet tidak menambahkan biaya. Kartu menambahkan biaya layanan dua persen dari total setelah diskon. Ini hanya simulasi, tidak ada transaksi keuangan nyata.

Class `PembayaranFactory` memusatkan pembuatan object metode pembayaran. Program utama mengirim nama metode ke `PembayaranFactory.buat`, lalu menerima object yang sesuai. Jadi kode alur utama tidak membuat `Transfer`, `EWallet`, atau `Kartu` secara langsung dengan rangkaian if/elif. Factory yang menangani pemilihan class konkret dan memberi pesan kesalahan jika metode tidak dikenal.

Hasil pembayaran berisi nama metode, nominal, biaya, total yang dibebankan, dan keterangan simulasi berhasil. Misalnya, total setelah diskon Rp100.000 dengan kartu memiliki biaya Rp2.000 dan total beban Rp102.000.

Modul juga membahas multiple inheritance dan Method Resolution Order atau MRO. Di program terdapat demonstrasi terpisah dengan `DapatDicetak`, `DapatDiekspor`, `DasarLaporan`, dan `LaporanPesanan`. Dua mixin pertama memberikan kemampuan berbeda. Method `aksi` memanggil `super()` secara kooperatif, sehingga pemanggilan diteruskan mengikuti urutan MRO. Kita dapat melihat urutan class melalui `LaporanPesanan.mro()`.

Perlu diingat, pada multiple inheritance, `super()` tidak selalu berarti memanggil parent langsung. `super()` mencari method berikutnya berdasarkan MRO. Karena itu, melihat urutan MRO membantu kita memahami alur pemanggilan. Demo ini tidak dipakai dalam checkout agar relasi yang tidak perlu tidak dicampurkan ke alur pemesanan.

> Sekarang kita demo. [Jalankan `uv run pbo`, pilih menu 2, lalu masukkan `M001` jumlah 2, `D001` jumlah 2, dan `C001` jumlah 3. Tekan Enter pada kode produk untuk lanjut.] Harga makanan menjadi Rp40.000. Minuman dua gelas berharga Rp18.000 karena setiap item menambah kemasan Rp1.000. Tiga camilan yang harga satuannya Rp10.000 menjadi Rp28.500 setelah potongan lima persen. Subtotalnya Rp86.500.

Pilih diskon promo. Karena subtotal masih di bawah Rp500.000, diskonnya lima persen, sekitar Rp4.325. Total setelah diskon menjadi Rp82.175. Pilih metode kartu. Biaya dua persen dibebankan setelah diskon, sekitar Rp1.644, sehingga total yang diproses sekitar Rp83.819 setelah pembulatan Rupiah.

Ringkasan menampilkan item dan jumlah, subtotal, strategi serta nominal diskon, total setelah diskon, metode pembayaran, biaya layanan, dan nominal yang dibebankan. Untuk melihat MRO, kembali ke menu dan pilih nomor 3.

Sebagai rangkuman: inheritance digunakan karena makanan, minuman, camilan, dan paket adalah jenis produk. Overriding memberi tiap jenis aturan harga sendiri. Polymorphism membuat checkout memanggil method yang sama pada semua jenis produk. Composition menghubungkan pesanan dengan strategi diskon. Strategy memisahkan algoritma diskon. Factory memusatkan pembuatan metode pembayaran. Multiple inheritance dan MRO diperlihatkan pada demo mixin yang kooperatif.

Terima kasih. Kami siap menerima pertanyaan.

---

## Panduan durasi

- Pembicara 1: sekitar 3½–4 menit.
- Pembicara 2: sekitar 3½–4 menit.
- Pembicara 3: sekitar 4–6 menit termasuk demo.
- Total: sekitar 11–14 menit, tergantung tempo bicara dan waktu menjalankan CLI.

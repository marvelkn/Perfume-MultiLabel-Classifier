# Pegangan Teman Penguji 2

Versi santai dan sopan - 18 November 2026.

Bacakan pertanyaan, cocokkan inti jawaban, lalu gunakan lanjutan jika perlu. Tidak perlu menilai sendiri bagian teknis yang belum kamu pahami; tandai untuk dicek.

## P2-01 - Mudah

**Bacakan:** Judulnya menyebut parfum. Apakah model ini bisa menebak aroma satu botol parfum?

**Maksudnya:** Batas pentingnya adalah satu molekul, bukan campuran bahan.

**Pegangan jawaban (tidak dibacakan):**

- [ ] Yang diuji hanya label aroma satu molekul yang strukturnya diketahui.
- [ ] Interaksi campuran, konsentrasi, perubahan aroma dari waktu ke waktu, stabilitas, dan keamanan tidak diuji.
- [ ] Parfum menjadi konteks pemakaian potensial, bukan bukti model bisa memprediksi produk parfum.

**Kapan lanjut:** Kalau bilang tinggal menggabungkan dua SMILES.

**Bacakan lanjutannya:** Apakah menulis dua SMILES langsung menghasilkan satu molekul baru? Data campurannya ada?

**Arah jawaban lanjut:** Tidak; data penelitian ini bukan dataset campuran parfum.

**Dasar:** L1: Batasan; L3: Validasi Masukan.

## P2-02 - Mudah

**Bacakan:** Kalau semua label ditebak negatif dan accuracy-nya malah lebih tinggi, kenapa tidak pakai cara itu saja?

**Maksudnya:** Banyaknya nol bisa membuat tebakan selalu negatif terlihat bagus menurut accuracy.

**Pegangan jawaban (tidak dibacakan):**

- [ ] Semua-negatif mendapat accuracy 0,960970, tetapi recall dan F1 nol.
- [ ] LightGBM D accuracy 0,923660 dan menemukan sebagian label positif; seleksi menargetkan ranking positif.
- [ ] Accuracy saja tidak cukup pada label tidak seimbang; manfaat praktis tetap belum diukur.

**Kapan lanjut:** Kalau hanya bilang accuracy model memang lebih rendah.

**Bacakan lanjutannya:** Metrik apa yang menunjukkan bahwa menebak negatif semua itu melewatkan seluruh contoh positif?

**Arah jawaban lanjut:** Recall dan F1 nol menunjukkan kegagalan menemukan contoh positif.

**Dasar:** L4: Hasil Utama; K3.

## P2-03 - Mudah

**Bacakan:** Di aplikasi tertulis Ethereal 95,3 persen. Apakah artinya orang punya peluang 95,3 persen mencium aroma itu?

**Maksudnya:** Persen tampilan tidak otomatis menjadi peluang yang sudah terbukti lewat manusia.

**Pegangan jawaban (tidak dibacakan):**

- [ ] Itu skor model yang ditampilkan sebagai persen.
- [ ] Belum dikalibrasi sebagai peluang persepsi manusia; bukan intensitas atau kadar.
- [ ] Tiap label dinilai sendiri; seluruh skor tidak perlu berjumlah 100 persen.

**Kapan lanjut:** Kalau menjawab itu peluang yang sudah terjamin.

**Bacakan lanjutannya:** Data dan pengujian kalibrasi apa yang mendukung arti peluang tersebut?

**Arah jawaban lanjut:** Belum ada bukti kalibrasi persepsi manusia dalam penelitian ini.

**Dasar:** L4: Implementasi; A1.

## P2-04 - Mudah

**Bacakan:** Kenapa datamu lebih sedikit daripada Suh, tetapi labelnya justru lebih banyak?

**Maksudnya:** Jumlah molekul tidak otomatis menentukan jumlah label yang bisa dipilih.

**Pegangan jawaban (tidak dibacakan):**

- [ ] Jumlah label bergantung pada kamus, pemetaan istilah, dan aturan frekuensi.
- [ ] Suh mulai dari 200 kandidat menjadi 100; penelitian ini dari 184 menjadi 109 berdasarkan training.
- [ ] Jumlah lebih besar belum membuktikan cakupan atau anotasinya lebih baik.

**Kapan lanjut:** Kalau bilang 109 berarti lebih lengkap dari 100.

**Bacakan lanjutannya:** Daftar istilah dan definisinya sudah kamu cocokkan satu per satu?

**Arah jawaban lanjut:** Belum bisa mengklaim lebih lengkap tanpa menyamakan definisi dan proses seleksi.

**Dasar:** L2: Penelitian Terdahulu; L3: Seleksi.

## P2-05 - Mudah

**Bacakan:** Saat bilang LightGBM D terbaik, apakah maksudnya LightGBM selalu mengalahkan XGBoost?

**Maksudnya:** Batas kata terbaik harus jelas: metrik apa dan dalam eksperimen yang mana.

**Pegangan jawaban (tidak dibacakan):**

- [ ] Terbaik hanya menurut mean macro AP validasi dari delapan kandidat yang diuji.
- [ ] Selisih LightGBM D dan XGBoost D adalah 0,002772 pada AP validasi.
- [ ] Belum ada uji signifikansi atau evaluasi eksternal yang mendukung klaim umum.

**Kapan lanjut:** Kalau menjawab LightGBM selalu lebih baik.

**Bacakan lanjutannya:** Kenapa hasil atau pilihan yang ditonjolkan Suh bisa berbeda?

**Arah jawaban lanjut:** Rancangan dan data berbeda; hasil penelitian ini bukan aturan universal.

**Dasar:** L4: Validasi; L5: Simpulan.

## P2-06 - Mudah

**Bacakan:** Lima seed itu artinya kamu punya lima dataset yang benar-benar berbeda?

**Maksudnya:** Seed di sini mengubah pembagian validasi, bukan menciptakan lima kumpulan molekul independen.

**Pegangan jawaban (tidak dibacakan):**

- [ ] Molekul training dan test tetap; seed 7, 21, 42, 84, dan 100 mengubah fold training.
- [ ] Seed model tetap 42; pencarian Optuna tidak diulang lima kali dari nol.
- [ ] SD hanya merangkum variasi split yang diperiksa, bukan seluruh ketidakpastian penelitian.

**Kapan lanjut:** Kalau bilang SD kecil sudah menjamin hasil pasti stabil di semua situasi.

**Bacakan lanjutannya:** Apakah perubahan seed model, pencarian Optuna, dan dataset baru sudah tercakup dalam SD itu?

**Arah jawaban lanjut:** Belum; cakupan variasinya terbatas pada pembagian yang diperiksa.

**Dasar:** L3: Pembagian Data; L4: Validasi; K4.

## P2-07 - Mudah

**Bacakan:** Kalau SMILES sudah dikanonisasi, apakah semua persoalan struktur kimia otomatis selesai?

**Maksudnya:** Penulisan lebih seragam tidak berarti seluruh perbedaan kimia sudah ditangani.

**Pegangan jawaban (tidak dibacakan):**

- [ ] Kanonisasi menyeragamkan penulisan struktur menurut RDKit.
- [ ] Tidak dilakukan netralisasi muatan, penyamaan tautomer/protonasi, atau pengambilan fragmen terbesar otomatis.
- [ ] SMILES menyimpan stereokimia, tetapi fitur Morgan model tidak memakai kiralitas.

**Kapan lanjut:** Kalau bilang semua bentuk struktur yang setara pasti sudah tersatukan.

**Bacakan lanjutannya:** Bagaimana perlakuan terhadap tautomer dan stereoisomer?

**Arah jawaban lanjut:** Tidak semuanya diseragamkan; batas pemrosesan dan representasi harus disebutkan.

**Dasar:** L3: Pencocokan Identitas dan Struktur; K1, K2.

## P2-08 - Mudah

**Bacakan:** Ada 82 tes frontend. Apakah berarti prediksi aromanya sudah terbukti benar?

**Maksudnya:** Aplikasi yang berjalan benar belum tentu prediksinya cocok dengan penciuman manusia.

**Pegangan jawaban (tidak dibacakan):**

- [ ] Tes frontend memeriksa logika dan alur aplikasi; sebagian memakai layanan prediksi tiruan.
- [ ] Tes API dan kesesuaian model memeriksa hal teknis yang berbeda.
- [ ] Kualitas prediksi dinilai lewat dataset; belum ada validasi sensori atau uji manfaat pengguna.

**Kapan lanjut:** Kalau menyamakan tes aplikasi dengan tes aroma.

**Bacakan lanjutannya:** Dari tes itu, mana yang membandingkan prediksi dengan panel penciuman independen?

**Arah jawaban lanjut:** Belum ada tes tersebut dalam bukti penelitian ini.

**Dasar:** L4: Hasil Pengujian Fungsional; A2, A3.

## P2-09 - Mudah

**Bacakan:** Kenapa memilih XGBoost dan LightGBM, bukan langsung neural network atau GNN?

**Maksudnya:** Jawaban perlu menjelaskan fokus penelitian, bukan menebak kelemahan model yang tidak diuji.

**Pegangan jawaban (tidak dibacakan):**

- [ ] Keduanya cocok dengan rancangan fitur numerik/fingerprint dan punya pijakan pada studi terdahulu.
- [ ] Tujuannya membandingkan algoritma, fitur, dan optimasi pada protokol yang sama.
- [ ] Model lain belum dibandingkan; pemilihan ini membatasi ruang eksperimen, bukan membuktikan model lain buruk.

**Kapan lanjut:** Kalau bilang neural network pasti perlu jutaan data.

**Bacakan lanjutannya:** Apakah ada eksperimen atau sumber di skripsimu yang mendukung batas jutaan itu?

**Arah jawaban lanjut:** Jangan membuat aturan jumlah data yang tidak didukung sumber atau eksperimen.

**Dasar:** L1: Latar Belakang; L2: Penelitian Terdahulu.

## P2-10 - Mudah

**Bacakan:** Sebutkan satu kesimpulan yang sengaja kamu batasi meskipun angkanya terlihat bagus.

**Maksudnya:** Jawaban dianggap kuat kalau menyebut batas yang nyata, bukan hanya semua penelitian ada kekurangan.

**Pegangan jawaban (tidak dibacakan):**

- [ ] Tidak mengklaim mengalahkan Suh karena data dan cara evaluasinya berbeda.
- [ ] Tidak menyamakan AP dengan persen akurasi atau skor aplikasi dengan intensitas aroma.
- [ ] Hasil tetap eksploratori karena test pernah diakses dan validasi belum nested.

**Kapan lanjut:** Kalau jawabannya masih sangat umum.

**Bacakan lanjutannya:** Keterbatasan mana yang paling langsung membatasi kesimpulanmu?

**Arah jawaban lanjut:** Riwayat akses test dan validasi belum nested membatasi kekuatan klaim generalisasi.

**Dasar:** L4: Komparasi dan Keterbatasan; L5.

## P2-11 - Menengah

**Bacakan:** Keputusan model akhirnya dibekukan sebelum test. Apakah itu menghapus pengaruh akses test sebelumnya?

**Maksudnya:** Membekukan keputusan sekarang tidak menghapus informasi yang sudah diketahui sebelumnya.

**Pegangan jawaban (tidak dibacakan):**

- [ ] Pembekuan menjaga agar pilihan akhir tidak diganti lagi karena hasil test.
- [ ] Informasi test yang sudah dilihat sebelumnya tetap mungkin memengaruhi pengembangan.
- [ ] Karena itu hasil eksploratori; penilaian yang lebih kuat perlu data baru dan protokol lebih dulu.

**Kapan lanjut:** Kalau bilang pembekuan membuat evaluasi sepenuhnya bebas bias.

**Bacakan lanjutannya:** Apakah keputusan sebelum pembekuan juga pasti belum dipengaruhi hasil test?

**Arah jawaban lanjut:** Tidak bisa dijamin; keterbatasan akses test terdahulu tetap harus diakui.

**Dasar:** L1: Batasan; L3: Pemilihan; L4: Keterbatasan; K3.

## P2-12 - Menengah

**Bacakan:** Kenapa aplikasi tetap memakai D, padahal F1 test B lebih tinggi?

**Maksudnya:** Mempertahankan aturan seleksi bukan berarti menganggap F1 tidak penting.

**Pegangan jawaban (tidak dibacakan):**

- [ ] Aturan seleksi sejak awal memakai AP validasi.
- [ ] Mengganti model setelah membaca F1 test akan menyesuaikan keputusan pada data penilaian akhir.
- [ ] Kalau tujuan produk lebih menekankan label pada satu ambang, sasaran itu perlu ditetapkan lalu dinilai lewat validasi yang sesuai.

**Kapan lanjut:** Kalau bilang F1 tidak perlu diperhatikan.

**Bacakan lanjutannya:** Aplikasi menampilkan label lewat ambang. Bagaimana kamu menjelaskan hubungan itu dengan tujuan AP?

**Arah jawaban lanjut:** Ada perbedaan sasaran ranking dan keputusan; perlu diakui serta dievaluasi lebih lanjut.

**Dasar:** L4: Hasil Utama; L5: Simpulan.

## P2-13 - Menengah

**Bacakan:** Kalau deskriptor membuat prediksi membaik, apakah berarti kamu sudah menemukan penyebab aroma?

**Maksudnya:** Membantu menebak aroma tidak sama dengan membuktikan penyebab aroma.

**Pegangan jawaban (tidak dibacakan):**

- [ ] Eksperimen menilai manfaat paket deskriptor untuk prediksi.
- [ ] B dibanding A menjaga parameter baseline tetap sehingga pengaruh tambahan fitur lebih jelas pada kondisi itu.
- [ ] Belum ada uji tiap fitur, perubahan kimia terkontrol, atau uji penciuman untuk membuktikan sebab-akibat.

**Kapan lanjut:** Kalau menunjuk satu fitur sebagai penyebab aroma tertentu.

**Bacakan lanjutannya:** Bagaimana kamu memisahkan pengaruh fitur itu dari fitur lain yang berkaitan?

**Arah jawaban lanjut:** Belum dipisahkan dalam eksperimen ini; perlu analisis atau pengujian tersendiri.

**Dasar:** L3: Kontras Kondisi; L4: Pengaruh Deskriptor.

## P2-14 - Menengah

**Bacakan:** Batas waktunya sama-sama delapan jam, tetapi jumlah trial beda jauh. Seadil apa perbandingannya?

**Maksudnya:** Adil perlu disebut menurut patokan yang dipakai, yaitu anggaran waktu.

**Pegangan jawaban (tidak dibacakan):**

- [ ] Yang disamakan batas waktu pada mesin dan prosedur yang dicatat, bukan jumlah percobaan.
- [ ] Trial selesai XGBoost C/D: 12/12; LightGBM C/D: 104/74.
- [ ] Hasil mencakup algoritma dan efisiensi pencarian; tidak membuktikan kapasitas atau kesempatan evaluasi sepenuhnya sama.

**Kapan lanjut:** Kalau bilang seluruh kondisi sudah setara dalam semua hal.

**Bacakan lanjutannya:** Kalau jumlah trial disamakan, apakah hasilnya pasti tetap sama?

**Arah jawaban lanjut:** Belum diketahui; eksperimen itu tidak dilakukan.

**Dasar:** L3: Optuna; L4: Hasil Optimasi; K6.

## P2-15 - Menengah

**Bacakan:** Kenapa memilih delapan jam? Tambahan dari empat ke delapan jam memberi hasil apa?

**Maksudnya:** Bedakan nilai saat tuning dari nilai test dan bedakan satu jejak dengan dua eksperimen baru.

**Pegangan jawaban (tidak dibacakan):**

- [ ] Delapan jam adalah batas kerja penelitian, bukan durasi optimal dari teori.
- [ ] Pada jejak yang sama, AP tuning LightGBM D naik dari 0,300815 ke 0,301979; selisih 0,001164.
- [ ] Tiga studi lain tidak naik; ini pembacaan jejak tersimpan, bukan eksperimen independen atau bukti AP test naik.

**Kapan lanjut:** Kalau bilang delapan jam pasti selalu dibutuhkan.

**Bacakan lanjutannya:** Kalau begitu, kenapa tiga studi lain tidak mendapat best score yang lebih baik?

**Arah jawaban lanjut:** Manfaat tambahan waktu tidak sama pada setiap studi; tidak ada jaminan selalu membaik.

**Dasar:** L4: Perbandingan Titik Empat dan Delapan Jam.

## P2-16 - Menengah

**Bacakan:** Kalau semua model memakai ambang 0,5, apakah hasilnya otomatis adil untuk semua model?

**Maksudnya:** Ambang sama memudahkan pembacaan, tetapi tidak menyamakan seluruh perilaku skor.

**Pegangan jawaban (tidak dibacakan):**

- [ ] Aturan keputusannya sama, tetapi kalibrasi dan F1 terbaik tiap model belum tentu sama.
- [ ] Pembobotan kelas dan pengaturan model bisa mengubah distribusi skor.
- [ ] AP tetap bisa dibandingkan tanpa ambang itu; skor 0,5 belum berarti peluang persepsi 50 persen.

**Kapan lanjut:** Kalau bilang ambang yang sama menjamin semua model sudah optimal.

**Bacakan lanjutannya:** Apakah 0,5 sudah dibuktikan memberi F1 terbaik pada setiap model?

**Arah jawaban lanjut:** Belum; itu aturan keputusan tetap, bukan hasil pencarian ambang optimal.

**Dasar:** L3: Evaluasi Akhir; L4: Hasil Utama.

## P2-17 - Menengah

**Bacakan:** Saat menyamakan istilah aroma, apakah arti labelnya bisa ikut berubah?

**Maksudnya:** Alias adalah aturan penggantian istilah, jadi tetap perlu diperiksa dari sisi makna.

**Pegangan jawaban (tidak dibacakan):**

- [ ] Bisa; menyamakan ejaan berbeda dengan menyamakan makna.
- [ ] Jasmine ke jasmin terutama beda penulisan; tropical ke tropical fruit lebih spesifik.
- [ ] Ada 31 aturan alias dan belum divalidasi pakar aroma; program berjalan belum membuktikan maknanya tepat.

**Kapan lanjut:** Kalau bilang aturannya benar karena kode tidak error.

**Bacakan lanjutannya:** Bagaimana memastikan dua istilah itu benar-benar sinonim, bukan kategori berbeda?

**Arah jawaban lanjut:** Perlu peninjauan makna oleh pakar, bukan hanya tes program.

**Dasar:** L3: Penyeragaman Istilah; L4: Audit Token; K1.

## P2-18 - Menengah

**Bacakan:** Ada 6.494 istilah tidak terpetakan. Apakah berarti 6.494 molekul dibuang?

**Maksudnya:** Satuan istilah, kemunculan, baris, dan molekul jangan tertukar.

**Pegangan jawaban (tidak dibacakan):**

- [ ] Itu 6.494 kemunculan istilah dari 498 istilah berbeda, bukan jumlah molekul.
- [ ] 3.898 baris tetap diterima karena punya label lain yang cocok; 552 baris ditolak karena tidak ada label yang cocok.
- [ ] Baris diterima belum berarti semua catatan aromanya tersimpan sebagai target.

**Kapan lanjut:** Kalau bilang semua catatan dari baris diterima pasti masuk ke model.

**Bacakan lanjutannya:** Kalau istilahnya tidak ada dalam kamus, apakah tetap menjadi label model?

**Arah jawaban lanjut:** Tidak; sebagian informasi aroma bisa tidak terwakili pada target.

**Dasar:** L4: Hasil Pemetaan Istilah; K1.

## P2-19 - Menengah

**Bacakan:** Kenapa masih ada molekul yang semua 109 labelnya nol?

**Maksudnya:** Label awalnya ada, tetapi bisa tidak termasuk 109 label yang dipakai model.

**Pegangan jawaban (tidak dibacakan):**

- [ ] Sebelum seleksi, molekul punya label yang cocok dengan kamus.
- [ ] Labelnya bisa gugur dari target terpilih karena kurang dari 30 positif training; ada 11 baris training dan empat test menjadi semua nol.
- [ ] Yang dikurangi kolom label, bukan molekulnya; semua nol tidak membuktikan tidak beraroma.

**Kapan lanjut:** Kalau menyebut molekul itu pasti tidak beraroma.

**Bacakan lanjutannya:** Sumber memang menulis tidak beraroma, atau label yang tercatat hanya tidak ikut terpilih?

**Arah jawaban lanjut:** Tidak boleh disimpulkan tidak beraroma hanya karena target terpilih semuanya nol.

**Dasar:** L3: Seleksi Label; L4: Kelompok, Label, dan Fitur.

## P2-20 - Menengah

**Bacakan:** Ada 616 kelompok dengan fitur sama tetapi label berbeda. Apa akibatnya untuk model?

**Maksudnya:** Informasi yang tidak ada pada fitur tidak bisa diperoleh hanya dengan membuat model lebih besar.

**Pegangan jawaban (tidak dibacakan):**

- [ ] 616 kelompok itu mencakup 1.474 molekul dengan fitur gabungan identik tetapi target tidak seluruhnya sama.
- [ ] Model deterministik memberi skor sama untuk masukan sama; fitur tidak bisa membedakan semua target tersebut.
- [ ] Penyebab tiap kasus belum dipastikan; bisa terkait representasi dan perbedaan anotasi.

**Kapan lanjut:** Kalau bilang seluruh label dalam kelompok itu pasti salah.

**Bacakan lanjutannya:** Apakah konflik itu berarti semua label berbeda, atau bisa hanya sebagian?

**Arah jawaban lanjut:** Bisa hanya sebagian; konflik tidak membuktikan semua anotasi salah secara sensori.

**Dasar:** L4: Pembagian Kelompok, Label, dan Fitur; K1, K2.

## P2-21 - Sulit

**Bacakan:** Apakah hasilmu benar-benar membuktikan tahap adaptif TPE menemukan pengaturan XGBoost terbaik?

**Maksudnya:** Hasil proses Optuna boleh disebut terbaik di antara trial yang selesai, bukan terbaik dari semua kemungkinan.

**Pegangan jawaban (tidak dibacakan):**

- [ ] Best trial XGBoost C/D ada di indeks 2, masih dalam 10 trial awal.
- [ ] Tahap awal masih acak; best trial ini belum membuktikan manfaat tahap adaptif yang memakai hasil sebelumnya.
- [ ] Hanya 12 trial selesai per studi XGBoost dan tidak ada pembanding random/grid search.

**Kapan lanjut:** Kalau bilang semua trial sejak awal sudah adaptif.

**Bacakan lanjutannya:** Apa arti n_startup_trials sama dengan 10 di pengaturan sampler?

**Arah jawaban lanjut:** Sepuluh trial awal memakai pengambilan sampel acak sebelum tahap adaptif.

**Dasar:** L3: Model dan Optuna; L4: Hasil Optimasi; K6.

## P2-22 - Sulit

**Bacakan:** Kalau membandingkan D dengan C, apakah yang berubah benar-benar hanya tambahan fitur?

**Maksudnya:** Perbandingan harus dilihat dari hal yang benar-benar dikendalikan.

**Pegangan jawaban (tidak dibacakan):**

- [ ] C dan D punya studi tuning terpisah, jadi parameter terpilih bisa berbeda.
- [ ] LightGBM C/D memang beda parameter; selisih hasil memuat perubahan fitur dan konfigurasi.
- [ ] XGBoost C/D kebetulan mendapat parameter sama; B dibanding A lebih langsung menguji paket fitur dengan parameter baseline tetap.

**Kapan lanjut:** Kalau bilang D-C pasti mengisolasi pengaruh fitur sepenuhnya.

**Bacakan lanjutannya:** Kalau fitur dan pengaturan berubah bersamaan, bagaimana kamu tahu bagian mana penyebab selisihnya?

**Arah jawaban lanjut:** Tidak bisa dipisahkan sepenuhnya dari kontras itu saja.

**Dasar:** L3: Rancangan; L4: Parameter Terpilih dan Kontras.

## P2-23 - Sulit

**Bacakan:** Kenapa lima pengulangan CV belum disebut nested CV? Apa yang seharusnya berbeda?

**Maksudnya:** Nested berarti proses memilih parameter berada di dalam proses penilaian lain yang terpisah.

**Pegangan jawaban (tidak dibacakan):**

- [ ] Parameter dipilih lewat CV seed 42 lalu dinilai pada lima seed dengan training yang sama.
- [ ] Belum ada putaran luar yang penilaiannya benar-benar terpisah dari pencarian parameter.
- [ ] Nested CV memilih parameter di inner CV, lalu menilainya pada outer validation yang tidak ikut pencarian; kelompok dijaga di dua tingkat.

**Kapan lanjut:** Kalau bilang lima seed sudah otomatis menjadi outer loop.

**Bacakan lanjutannya:** Di tiap putaran luar, apakah tuning diulang tanpa melihat data penilaian luarnya?

**Arah jawaban lanjut:** Itulah yang diperlukan; lima seed yang dipakai belum membentuk proses tersebut.

**Dasar:** L2: Optimasi dan Pemisahan; L3: Validasi; K4, K6.

## P2-24 - Sulit

**Bacakan:** Selisih AP validasi cuma 0,002772 dan arahnya sama pada lima seed. Boleh langsung disebut signifikan?

**Maksudnya:** Terlihat konsisten berbeda dengan sudah diuji signifikan secara statistik.

**Pegangan jawaban (tidak dibacakan):**

- [ ] Arah selisih konsisten pada pembagian yang diperiksa.
- [ ] Belum dilakukan uji signifikansi; lima skor berasal dari kumpulan molekul yang sama dan tidak independen.
- [ ] Kesimpulannya peringkat deskriptif menurut kriteria seleksi, bukan bukti signifikansi atau manfaat praktis.

**Kapan lanjut:** Kalau langsung menyarankan t-test biasa tanpa membahas datanya.

**Bacakan lanjutannya:** Lima skor itu benar-benar saling independen atau memakai molekul yang sama?

**Arah jawaban lanjut:** Memakai molekul yang sama; ketergantungan perlu diperhitungkan dalam analisis statistik.

**Dasar:** L4: Validasi; L5: Batas Simpulan.

## P2-25 - Sulit

**Bacakan:** Macro F1 dan micro F1 bedanya apa? Boleh menghitung macro F1 dari rata-rata precision dan recall?

**Maksudnya:** Perhatikan urutan hitungnya; hasilnya tidak bisa saling ditukar.

**Pegangan jawaban (tidak dibacakan):**

- [ ] Macro F1: hitung F1 tiap label dulu, lalu ambil rata-ratanya.
- [ ] Micro F1: gabungkan TP, FP, dan FN semua label dulu, lalu hitung F1.
- [ ] F1 dari rata-rata precision dan recall umumnya berbeda dari rata-rata F1 per label.

**Kapan lanjut:** Kalau menghitung langsung dari TP 3.525, FP 8.946, dan FN 2.146.

**Bacakan lanjutannya:** Kalau memakai gabungan hitungan itu, yang kamu dapat macro atau micro?

**Arah jawaban lanjut:** Micro F1; macro harus dihitung per label lebih dulu.

**Dasar:** L2: Macro F1; L4: Confusion Matrix; K3, K7.

## P2-26 - Sulit

**Bacakan:** Coba jelaskan cara AP dihitung dengan bahasa sederhana, bukan hanya bilang luas di bawah kurva.

**Maksudnya:** Intinya posisi contoh positif dalam urutan skor; istilah AP tidak boleh otomatis disamakan dengan semua versi AUPRC.

**Pegangan jawaban (tidak dibacakan):**

- [ ] AP satu label menjumlahkan precision yang dibobot oleh kenaikan recall: jumlah delta recall dikali precision.
- [ ] Kode memakai average_precision_score; hitungannya berbeda dari integrasi trapesium kurva PR.
- [ ] Macro AP adalah rata-rata AP label; frekuensi positif juga memengaruhi nilai dan kestabilannya.

**Kapan lanjut:** Kalau menyamakan persis AP penelitian ini dengan AUPRC Suh.

**Bacakan lanjutannya:** Ada bukti cara menghitung luas dan rata-ratanya sama di kedua penelitian?

**Arah jawaban lanjut:** Kesetaraannya belum dipastikan, jadi angka lintas studi dibaca secara kontekstual.

**Dasar:** L2: Average Precision; L4: Komparasi; K7.

## P2-27 - Sulit

**Bacakan:** Kenapa pengelompokan memakai 1.024 bit, tetapi fitur model memakai 2.048 bit? Apa tidak bertentangan?

**Maksudnya:** Pisahkan fungsi membentuk kelompok dari fungsi memberi masukan ke model.

**Pegangan jawaban (tidak dibacakan):**

- [ ] Aturan kelompok mengikuti split historis yang dibekukan agar pembagian tetap konsisten.
- [ ] Fitur model v7 memakai Morgan 2.048; B/D ditambah delapan deskriptor. Matriks 1.024 ditambah lima yang lama bukan fitur aktif.
- [ ] Perannya berbeda; aturan kelompok belum dibuktikan optimal dan belum memisahkan semua kemiripan scaffold.

**Kapan lanjut:** Kalau menyimpulkan model aktif hanya punya 1.029 fitur karena melihat file lama.

**Bacakan lanjutannya:** File fitur v7 yang sebenarnya diambil loader dari mana?

**Arah jawaban lanjut:** Dari data/builds/perfume-m2048-d8-v7/features.npz, dengan pemeriksaan kecocokan indeks baris.

**Dasar:** L3: Pembagian dan Ekstraksi; K1, K2, K4.

## P2-28 - Sulit

**Bacakan:** Apakah Optuna menjamin hasil lebih baik daripada baseline kalau baseline sendiri tidak masuk ruang pencariannya?

**Maksudnya:** Terbaik dalam ruang pencarian tidak berarti otomatis mengalahkan pengaturan di luar ruang itu.

**Pegangan jawaban (tidak dibacakan):**

- [ ] Tidak; learning_rate XGBoost baseline 0,3 ada di luar batas tuning 0,20.
- [ ] LightGBM baseline juga punya depth tidak terbatas dan reg_lambda 0 yang berbeda dari ruang tuning.
- [ ] Hasil aktual AP naik, tetapi F1 turun pada semua kontras tuning; tidak ada jaminan semua metrik membaik.

**Kapan lanjut:** Kalau bilang Optuna pasti selalu mencoba pengaturan baseline dulu.

**Bacakan lanjutannya:** Apakah trial awal 300 pohon dan learning_rate 0,05 sama dengan baseline 100 pohon?

**Arah jawaban lanjut:** Tidak; trial awal yang dicatat bukan konfigurasi baseline.

**Dasar:** L3: Baseline, Ruang Pencarian dan Trial Awal; L4: Kontras.

## P2-29 - Sulit

**Bacakan:** Kalau sebuah SMILES organik lolos pemeriksaan aplikasi, apakah prediksinya otomatis bisa dipercaya?

**Maksudnya:** Bisa dihitung oleh program berbeda dengan sudah terbukti andal.

**Pegangan jawaban (tidak dibacakan):**

- [ ] Pemeriksaan menjaga struktur sah dan satu fragmen; guard menolak beberapa masukan yang tidak didukung.
- [ ] Belum ada tes domain yang menjamin semua masukan mirip data training atau relevan sebagai bahan pewangi.
- [ ] Program bisa mengeluarkan skor pada struktur yang jauh dari data; keandalannya perlu diuji terpisah.

**Kapan lanjut:** Kalau bilang lolos RDKit berarti kualitas prediksi pasti baik.

**Bacakan lanjutannya:** Apa bukti bahwa struktur itu masih berada dalam cakupan data training?

**Arah jawaban lanjut:** Lolos validasi format saja belum memberi bukti tersebut.

**Dasar:** L3: Validasi Masukan; L4: Keterbatasan; A1.

## P2-30 - Sulit

**Bacakan:** Kalau dosen bilang hasilnya masih rendah dan penelitiannya gagal, bagaimana kamu menjawabnya?

**Maksudnya:** Jawaban tidak perlu defensif: sebut tujuan, temuan, dan bagian yang memang belum terbukti.

**Pegangan jawaban (tidak dibacakan):**

- [ ] Tujuan penelitian adalah penerapan dan perbandingan yang terukur; ada temuan AP dan trade-off F1.
- [ ] AP test 0,310531 dan F1 0,293156 belum membuktikan siap dipakai di dunia nyata.
- [ ] Nilainya ada pada bukti yang bisa ditelusuri dan batas kesimpulannya; belum ada batas keberhasilan praktis yang diuji lewat pengguna atau sensori.

**Kapan lanjut:** Kalau bilang hasilnya sudah cukup untuk industri.

**Bacakan lanjutannya:** Siapa yang sudah menguji kecukupan itu, dengan tugas dan ukuran keberhasilan apa?

**Arah jawaban lanjut:** Belum ada bukti uji industri/pengguna yang mendukung klaim tersebut.

**Dasar:** L1: Tujuan; L4: Hasil dan Keterbatasan; L5.

# Pegangan Teman Penguji 1

Versi santai dan sopan - 18 November 2026.

Bacakan pertanyaan, cocokkan inti jawaban, lalu gunakan lanjutan jika perlu. Tidak perlu menilai sendiri bagian teknis yang belum kamu pahami; tandai untuk dicek.

## P1-01 - Mudah

**Bacakan:** Coba jelaskan penelitianmu dalam satu menit. Apa yang dimasukkan, diproses, lalu dihasilkan?

**Maksudnya:** Cari tiga hal: masalah yang diteliti, cara mengujinya, dan hasilnya.

**Pegangan jawaban (tidak dibacakan):**

- [ ] Membandingkan XGBoost dan LightGBM dalam delapan kondisi kandidat.
- [ ] Masukannya struktur satu molekul; datanya 6.686 molekul dengan 109 label aroma.
- [ ] Model terpilih LightGBM D, lalu dipakai lewat aplikasi Essenza dan komputer lokal.

**Kapan lanjut:** Kalau jawabannya hanya membahas aplikasi.

**Bacakan lanjutannya:** Selain membuat aplikasi, apa yang ingin kamu cari tahu lewat eksperimen ini?

**Arah jawaban lanjut:** Perbandingan hasil dua algoritma saat fitur dan pengaturan model diubah.

**Dasar:** L1, L3, L4, L5.

## P1-02 - Mudah

**Bacakan:** Kenapa satu molekul bisa punya beberapa label aroma sekaligus?

**Maksudnya:** Multi-label berarti satu benda boleh mendapat beberapa label sekaligus.

**Pegangan jawaban (tidak dibacakan):**

- [ ] Satu molekul bisa tercatat punya beberapa aroma, misalnya fruity dan sweet.
- [ ] Setiap label dinilai sendiri; munculnya satu label tidak menutup label lain.
- [ ] Model menghasilkan 109 skor, bukan hanya memilih satu nama aroma.

**Kapan lanjut:** Kalau hanya bilang karena pilihan aromanya banyak.

**Bacakan lanjutannya:** Kalau pilihannya banyak tetapi hanya boleh memilih satu, apa bedanya dengan penelitianmu?

**Arah jawaban lanjut:** Itu multiclass; penelitian ini membolehkan beberapa label sekaligus.

**Dasar:** L2: Klasifikasi Multi-Label.

## P1-03 - Mudah

**Bacakan:** Masalah utama apa yang ingin kamu bahas lewat penelitian ini?

**Maksudnya:** Jawabannya perlu membahas masalah penelitian, bukan hanya kebutuhan aplikasi parfum.

**Pegangan jawaban (tidak dibacakan):**

- [ ] Data aroma dari beberapa sumber punya istilah dan kelengkapan yang berbeda.
- [ ] Sebagian label jauh lebih sering muncul; accuracy saja bisa menyesatkan.
- [ ] Penelitian membandingkan fitur dan optimasi pada pembagian data yang sama.

**Kapan lanjut:** Kalau bilang model ini bisa menggantikan penciuman ahli parfum.

**Bacakan lanjutannya:** Sudah ada tes penciuman atau tes pengguna yang membuktikan itu?

**Arah jawaban lanjut:** Belum; hasilnya masih terbatas pada prediksi terhadap catatan aroma dataset.

**Dasar:** L1: Latar Belakang; L4: Dataset.

## P1-04 - Mudah

**Bacakan:** Dibandingkan penelitian Suh, bagian apa yang kamu kerjakan berbeda?

**Maksudnya:** Yang dicari adalah perbedaan rancangan yang jelas, bukan klaim paling baru di dunia.

**Pegangan jawaban (tidak dibacakan):**

- [ ] Suh menguji Morgan dan delapan deskriptor secara terpisah; penelitian ini menggabungkannya.
- [ ] Ada delapan kandidat untuk melihat pengaruh fitur dan pencarian pengaturan model.
- [ ] Ada integrasi Essenza, tetapi tidak mengklaim membuat algoritma baru atau mengalahkan Suh secara langsung.

**Kapan lanjut:** Kalau bilang hasilnya pasti lebih baik daripada Suh.

**Bacakan lanjutannya:** Apakah data, label, pembagian data, dan hitungan metrik kedua penelitian sama?

**Arah jawaban lanjut:** Tidak bisa dianggap sama; perbandingannya hanya untuk memberi konteks.

**Dasar:** L1, L2: Penelitian Terdahulu; L5: Kontribusi.

## P1-05 - Mudah

**Bacakan:** Sebenarnya ada pertanyaan penelitian apa saja, dan bagaimana kamu menjawabnya?

**Maksudnya:** Pastikan tujuan awal terhubung dengan hasil yang dibahas.

**Pegangan jawaban (tidak dibacakan):**

- [ ] Bagaimana menerapkan XGBoost dan LightGBM dengan pilihan fitur dan Optuna.
- [ ] Bagaimana hasil kedua algoritma pada setiap kondisi eksperimen.
- [ ] Penerapan dijawab lewat pipeline dan integrasi; perbandingan dijawab lewat hasil delapan kandidat.

**Kapan lanjut:** Kalau jawabannya hanya mencari model terbaik.

**Bacakan lanjutannya:** Terbaik itu ditentukan dari metrik apa dan pada data yang mana?

**Arah jawaban lanjut:** Dari rata-rata macro AP validasi, bukan dari memilih angka test paling bagus.

**Dasar:** L1: Rumusan Masalah dan Tujuan; L5.

## P1-06 - Mudah

**Bacakan:** Datanya berasal dari mana? Kenapa memakai lima sumber itu?

**Maksudnya:** Pyrfume menjadi jalur memperoleh arsip; isi lima sumbernya tetap beragam.

**Pegangan jawaban (tidak dibacakan):**

- [ ] GoodScents, IFRA 2019, Leffingwell, Arctander 1960, dan Sigma-Aldrich 2014 melalui Pyrfume.
- [ ] Sumber menyediakan catatan aroma dan identitas yang dapat dihubungkan ke struktur molekul.
- [ ] Belum membuktikan lima sumber ini paling lengkap atau semua molekulnya bahan parfum.

**Kapan lanjut:** Kalau menggambarkan semua sumber punya format yang sama.

**Bacakan lanjutannya:** Cara menghubungkan nama, identitas, dan struktur di semua sumber memang sama?

**Arah jawaban lanjut:** Tidak; penghubung identitas dan format diproses sesuai sumber.

**Dasar:** L3: Pemilihan Lima Sumber; K1.

## P1-07 - Mudah

**Bacakan:** Berapa jumlah data akhirnya? Coba ceritakan dari data mentah sampai pembagian training dan test.

**Maksudnya:** Baris sumber, molekul, kelompok, dan label itu satuan yang berbeda.

**Pegangan jawaban (tidak dibacakan):**

- [ ] 13.337 baris awal menjadi 11.777 baris diterima, lalu 6.686 molekul unik.
- [ ] Ada 5.363 kelompok; hasil split adalah 5.353 molekul training dan 1.333 test.
- [ ] Dari 184 istilah, 109 label lolos aturan seleksi berdasarkan training.

**Kapan lanjut:** Kalau menyebut 13.337 sebagai jumlah molekul unik.

**Bacakan lanjutannya:** Kenapa 11.777 baris yang diterima akhirnya menjadi 6.686 molekul?

**Arah jawaban lanjut:** Struktur yang sama dari beberapa rekaman digabung; 5.091 rekaman berulang tersatukan.

**Dasar:** L4: Dataset dan Penyiapan Fitur; K1.

## P1-08 - Mudah

**Bacakan:** Kenapa rumus C2H6O saja belum cukup untuk memprediksi aroma? Apa gunanya SMILES?

**Maksudnya:** Rumus menghitung atom; struktur menjelaskan bagaimana atomnya terhubung.

**Pegangan jawaban (tidak dibacakan):**

- [ ] SMILES menuliskan struktur: atom, ikatan, cabang, dan cincin.
- [ ] C2H6O bisa berarti etanol dengan CCO atau dimetil eter dengan COC.
- [ ] Pengguna harus memastikan satu struktur sebelum aplikasi menghitung prediksi.

**Kapan lanjut:** Kalau langsung menganggap C2H6O pasti etanol.

**Bacakan lanjutannya:** Bagaimana aplikasi mencegah prediksi untuk struktur yang salah?

**Arah jawaban lanjut:** Meminta pengguna memilih atau mengonfirmasi struktur senyawanya.

**Dasar:** L2: SMILES; L4: Implementasi; A1.

## P1-09 - Mudah

**Bacakan:** Di tabel ada kondisi A, B, C, dan D. Bedanya apa?

**Maksudnya:** A-B membedakan fitur; baseline-Optuna membedakan pengaturan model.

**Pegangan jawaban (tidak dibacakan):**

- [ ] A: Morgan 2.048 bit; B: Morgan ditambah delapan deskriptor. Keduanya baseline 100 pohon.
- [ ] C: Morgan dengan Optuna; D: Morgan ditambah delapan deskriptor dengan Optuna.
- [ ] Empat kondisi diuji pada dua algoritma, jadi total delapan kandidat.

**Kapan lanjut:** Kalau bilang kondisi A tidak memakai RDKit.

**Bacakan lanjutannya:** Kalau begitu, Morgan pada kondisi A dihitung memakai apa?

**Arah jawaban lanjut:** Tetap RDKit; yang tidak ditambahkan pada A adalah delapan deskriptor.

**Dasar:** L3: Rancangan Penelitian; K2.

## P1-10 - Mudah

**Bacakan:** Model mana yang dipilih? Hasil apa yang paling perlu saya tahu?

**Maksudnya:** AP, AUROC, dan F1 adalah ukuran berbeda. Angka bagus pada satu ukuran tidak berarti unggul di semuanya.

**Pegangan jawaban (tidak dibacakan):**

- [ ] LightGBM D dipilih dari AP validasi 0,299731; SD-nya 0,001360.
- [ ] AP test 0,310531 dan AUROC test 0,842985.
- [ ] F1 D pada ambang 0,5 adalah 0,293156; F1 B justru lebih tinggi, yaitu 0,320721.

**Kapan lanjut:** Kalau menyebut AP sebagai akurasi 31 persen.

**Bacakan lanjutannya:** AP itu sama dengan persentase semua keputusan yang benar, atau beda?

**Arah jawaban lanjut:** Beda; AP menilai urutan skor untuk menemukan contoh positif.

**Dasar:** L4: Perbandingan Delapan Kandidat; K3.

## P1-11 - Menengah

**Bacakan:** Bisa ceritakan proses membersihkan data sampai siap dipakai model?

**Maksudnya:** Perhatikan urutannya: seleksi label tidak mengambil informasi frekuensi dari test.

**Pegangan jawaban (tidak dibacakan):**

- [ ] Catatan aroma dihubungkan ke struktur memakai identitas seperti Stimulus, CID, atau CAS.
- [ ] Struktur dan catatan diperiksa, istilah diseragamkan, lalu struktur sama digabung beserta labelnya.
- [ ] Sesudah kelompok dan split dibuat, label dipilih dari training dan fitur disiapkan.

**Kapan lanjut:** Kalau bilang struktur yang kosong diisi dengan dugaan.

**Bacakan lanjutannya:** Apa dasar bahwa struktur yang kamu isikan masih molekul yang benar?

**Arah jawaban lanjut:** Identitas harus didukung data; struktur tidak diisi berdasarkan tebakan.

**Dasar:** L3: Pengumpulan dan Penyiapan Data; K1.

## P1-12 - Menengah

**Bacakan:** Kenapa dari 184 istilah akhirnya dipakai 109 label? Kenapa batasnya 30?

**Maksudnya:** Angka 109 adalah hasil aturan seleksi, bukan jumlah yang ditargetkan sejak awal.

**Pegangan jawaban (tidak dibacakan):**

- [ ] Label harus punya minimal 30 contoh positif dan dua negatif pada training setelah split.
- [ ] Semua label yang memenuhi aturan dipakai; 75 gugur karena positif training kurang dari 30.
- [ ] Batas 30 punya rujukan pada Suh, tetapi belum diuji sebagai batas paling optimal.

**Kapan lanjut:** Kalau bilang sengaja memilih tepat 109 label.

**Bacakan lanjutannya:** Jumlah 109 ditentukan dulu, atau baru muncul setelah menghitung data training?

**Arah jawaban lanjut:** Baru diperoleh dari label yang lolos aturan pada training.

**Dasar:** L3: Seleksi Label; L4: Tahap Seleksi; K1.

## P1-13 - Menengah

**Bacakan:** Morgan 2.048 bit itu menggambarkan molekul dengan cara seperti apa?

**Maksudnya:** Bayangkan daftar posisi penanda pola struktur, bukan daftar 2.048 aroma.

**Pegangan jawaban (tidak dibacakan):**

- [ ] Pola lingkungan atom sampai radius dua ikatan dipetakan ke posisi bit.
- [ ] Bit bernilai 1 berarti ada pola yang mengaktifkan posisi itu; pola berbeda bisa masuk posisi sama.
- [ ] Contoh vanilin punya 25 bit aktif dan 2.023 bit nol; bit bukan nama aroma.

**Kapan lanjut:** Kalau bilang setiap bit pasti mewakili satu gugus yang unik.

**Bacakan lanjutannya:** Kalau dua pola masuk ke posisi bit yang sama, apa akibatnya?

**Arah jawaban lanjut:** Terjadi hash collision; makna satu bit tidak selalu bisa ditafsirkan sebagai satu pola unik.

**Dasar:** L2: Representasi; L3: Ekstraksi Fitur; K2.

## P1-14 - Menengah

**Bacakan:** Delapan deskriptor tambahan itu apa? Informasi apa yang ditambahkan ke Morgan?

**Maksudnya:** Teman penguji cukup cocokkan nama dan gambaran fungsinya; tidak perlu menghafal kimia.

**Pegangan jawaban (tidak dibacakan):**

- [ ] MolWt, MolLogP, NumHDonors, NumHAcceptors, TPSA, NumRotatableBonds, HeavyAtomCount, dan RingCount.
- [ ] Meringkas massa, polaritas, partisi lemak-air, ikatan hidrogen, fleksibilitas, atom berat, dan cincin.
- [ ] B/D memakai 2.056 fitur float32; manfaat tiap deskriptor belum diuji satu per satu.

**Kapan lanjut:** Kalau menunjuk satu deskriptor sebagai penyebab utama kenaikan hasil.

**Bacakan lanjutannya:** Sudah ada pengujian yang memisahkan pengaruh deskriptor itu saja?

**Arah jawaban lanjut:** Belum; eksperimen menilai paket delapan deskriptor.

**Dasar:** L2: Makna Deskriptor; L3: Ekstraksi Fitur; K2.

## P1-15 - Menengah

**Bacakan:** Kenapa nilai fitur tidak disamakan skalanya dulu sebelum masuk model?

**Maksudnya:** Scaling berarti mengubah skala nilai, misalnya supaya rentang fitur lebih sebanding.

**Pegangan jawaban (tidak dibacakan):**

- [ ] Model pohon memisahkan data lewat batas pada masing-masing fitur.
- [ ] Nilai besar tidak otomatis membuat suatu fitur lebih dominan seperti pada metode berbasis jarak.
- [ ] Fitur dipakai dalam angka aslinya sebagai float32; tidak ada eksperimen pembanding scaling.

**Kapan lanjut:** Kalau bilang scaling pasti tidak akan pernah mengubah hasil model pohon.

**Bacakan lanjutannya:** Itu alasan dari sifat model, atau sudah kamu buktikan lewat eksperimen di penelitian ini?

**Arah jawaban lanjut:** Alasannya dari sifat model; penelitian ini tidak menguji hasil dengan dan tanpa scaling.

**Dasar:** L3: Ekstraksi Fitur; K2.

## P1-16 - Menengah

**Bacakan:** Kenapa kamu membuat satu model untuk setiap label aroma?

**Maksudnya:** Ini pilihan cara membangun model, bukan bukti aroma-aromanya tidak saling terkait.

**Pegangan jawaban (tidak dibacakan):**

- [ ] Binary Relevance membuat kedua algoritma biner bisa dipakai untuk 109 label.
- [ ] Tiap label punya model, bobot kelas, dan validasinya sendiri.
- [ ] Hubungan antarlabel tidak dipelajari secara langsung; alternatif seperti Classifier Chains belum dibandingkan.

**Kapan lanjut:** Kalau bilang label fruity dan sweet berarti tidak berhubungan.

**Bacakan lanjutannya:** Apakah satu model per label membuktikan dua aroma itu tidak berkaitan?

**Arah jawaban lanjut:** Tidak; pemisahan model tidak membuktikan hubungan aroma di dunia nyata.

**Dasar:** L2: Klasifikasi Multi-Label; L3: Model.

## P1-17 - Menengah

**Bacakan:** Kenapa data dibagi berdasarkan kelompok, bukan diacak per molekul saja?

**Maksudnya:** Tujuannya mengurangi bocornya contoh yang terlalu dekat; perlindungannya tetap punya batas.

**Pegangan jawaban (tidak dibacakan):**

- [ ] Struktur tanpa stereokimia yang sama atau Morgan historis 1.024 bit identik ditempatkan dalam kelompok.
- [ ] Satu kelompok tidak boleh tersebar pada training dan test; artefak juga tidak menunjukkan Morgan 2.048 identik melintasi split.
- [ ] Cara ini belum memisahkan semua struktur yang mirip atau semua scaffold yang sama.

**Kapan lanjut:** Kalau bilang semua jenis kebocoran sudah pasti hilang.

**Bacakan lanjutannya:** Apakah semua molekul yang mirip sebagian juga sudah dipisahkan?

**Arah jawaban lanjut:** Belum; grouped split ini bukan pemisahan seluruh kemiripan atau scaffold split.

**Dasar:** L3: Pembagian Data; K1, K4.

## P1-18 - Menengah

**Bacakan:** Kalau ada aroma yang jauh lebih jarang muncul, model menanganinya bagaimana?

**Maksudnya:** Bobot training mengubah proses belajar; macro mengubah cara merangkum nilai evaluasi.

**Pegangan jawaban (tidak dibacakan):**

- [ ] Saat training, kelas yang lebih jarang diberi bobot lebih besar dengan w_c = N/(2N_c).
- [ ] Bobot dihitung hanya dari bagian training yang sedang dipakai, termasuk di setiap fold.
- [ ] Macro AP memberi tiap label bobot evaluasi yang sama; belum ada eksperimen tanpa pembobotan.

**Kapan lanjut:** Kalau hanya menjawab memakai macro AP.

**Bacakan lanjutannya:** Selain cara menghitung nilai, apa yang kamu ubah saat model belajar?

**Arah jawaban lanjut:** Model memakai bobot sampel seimbang untuk tiap label.

**Dasar:** L2: Pembobotan; L3: Model; K5.

## P1-19 - Menengah

**Bacakan:** Dalam satu percobaan Optuna, sebenarnya model melakukan apa saja?

**Maksudnya:** Trial adalah satu percobaan kombinasi pengaturan, bukan satu kali prediksi.

**Pegangan jawaban (tidak dibacakan):**

- [ ] Optuna mencoba satu kombinasi pengaturan untuk semua model label pada kandidat tersebut.
- [ ] 109 label dinilai dengan lima fold; satu trial selesai berarti 545 fitting biner.
- [ ] Ada empat studi C/D, masing-masing dibatasi delapan jam; sampler seed 42, tanpa early stopping dan pruning.

**Kapan lanjut:** Kalau bilang ada pengaturan berbeda untuk masing-masing dari 109 label.

**Bacakan lanjutannya:** Satu trial memilih satu set pengaturan bersama, atau 109 set yang berbeda?

**Arah jawaban lanjut:** Satu set pengaturan bersama untuk label-label pada studi tersebut.

**Dasar:** L3: Model dan Optuna; K6.

## P1-20 - Menengah

**Bacakan:** Di Essenza, pekerjaan HP dan komputer dibagi seperti apa?

**Maksudnya:** Yang tampil di HP tidak berarti modelnya berjalan di HP.

**Pegangan jawaban (tidak dibacakan):**

- [ ] HP memilih struktur, mengirim SMILES, menampilkan hasil, dan menyimpan Riwayat/Koleksi.
- [ ] Komputer menjalankan FastAPI, RDKit, serta 109 model LightGBM asli; USB memakai adb reverse.
- [ ] Prediksi baru memerlukan komputer dan layanan aktif; manfaat pengguna belum diuji.

**Kapan lanjut:** Kalau bilang aplikasinya bisa memprediksi sendiri tanpa komputer.

**Bacakan lanjutannya:** Kalau layanan di komputer dimatikan, apakah bisa membuat prediksi baru?

**Arah jawaban lanjut:** Tidak; riwayat yang sudah tersimpan tetap bisa dibuka.

**Dasar:** L3: Essenza; L4: Implementasi; A1, A2.

## P1-21 - Sulit

**Bacakan:** Angka AP validasi 0,299731 itu didapat dengan merata-ratakan apa saja?

**Maksudnya:** Urutannya: fold, label, lalu seed. Tidak perlu menghitung ulang enam desimal saat latihan.

**Pegangan jawaban (tidak dibacakan):**

- [ ] Hitung AP pada tiap fold untuk tiap label.
- [ ] Rata-ratakan lima fold untuk satu label, lalu 109 label untuk satu seed.
- [ ] Rata-ratakan hasil lima seed; SD memakai ddof=1. Ini berbeda dari menghitung AP setelah semua skor fold digabung.

**Kapan lanjut:** Kalau bilang semua pasangan molekul-label langsung digabung jadi satu nilai.

**Bacakan lanjutannya:** Kalau semua label digabung dulu, apa masih sama dengan macro per label?

**Arah jawaban lanjut:** Tidak; macro memberi bobot yang sama ke tiap label setelah AP per label dihitung.

**Dasar:** L3: Objektif dan Evaluasi; K4, K6.

## P1-22 - Sulit

**Bacakan:** Kenapa AP test bisa lebih tinggi daripada AP validasi? Apakah itu otomatis aneh?

**Maksudnya:** Bandingkan konteks nilainya dulu, jangan langsung menebak satu penyebab.

**Pegangan jawaban (tidak dibacakan):**

- [ ] Model validasi belajar dari sebagian training; model test dilatih ulang pada seluruh 5.353 training.
- [ ] Data yang dinilai dan distribusi anotasinya berbeda; test tidak memakai lima pengulangan fold/seed.
- [ ] Dua nilai itu saja belum membuktikan penyebab selisih; akses test terdahulu tetap perlu diakui.

**Kapan lanjut:** Kalau langsung bilang pasti karena test lebih mudah.

**Bacakan lanjutannya:** Ada analisis yang membuktikan data test memang lebih mudah?

**Arah jawaban lanjut:** Belum bisa dipastikan hanya dari dua nilai agregat tersebut.

**Dasar:** L3: Pemilihan Model; L4: Validasi dan Test.

## P1-23 - Sulit

**Bacakan:** Kenapa AP naik, tetapi F1 pada ambang 0,5 malah turun?

**Maksudnya:** Model bisa lebih baik mengurutkan contoh tanpa lebih baik pada satu batas keputusan.

**Pegangan jawaban (tidak dibacakan):**

- [ ] AP melihat urutan skor; F1 melihat hasil keputusan pada satu ambang.
- [ ] AP test D/B: 0,310531/0,296380; F1 D/B: 0,293156/0,320721. D punya recall lebih tinggi dan precision lebih rendah.
- [ ] Optuna mengejar AP validasi; ambang 0,5 belum tentu menghasilkan F1 terbaik.

**Kapan lanjut:** Kalau mengusulkan memilih ambang dari hasil test.

**Bacakan lanjutannya:** Kalau mau menentukan ambang baru, boleh langsung memakai test ini?

**Arah jawaban lanjut:** Seharusnya lewat data validasi yang sesuai, bukan menyesuaikan keputusan berdasarkan test.

**Dasar:** L4: Hasil Utama dan Kontras; K3.

## P1-24 - Sulit

**Bacakan:** Sama-sama boosting pohon, apa perbedaan XGBoost dan LightGBM yang penting di sini?

**Maksudnya:** Yang diuji adalah pemahaman cara kerja dan pengaturan, bukan sekadar nama library.

**Pegangan jawaban (tidak dibacakan):**

- [ ] Keduanya menambah pohon bertahap; XGBoost memakai hist, LightGBM memakai gbdt dengan pertumbuhan leaf-wise.
- [ ] LightGBM mengatur num_leaves, max_depth, dan min_child_samples; XGBoost antara lain min_child_weight dan gamma.
- [ ] Sama-sama 100 pohon belum berarti kapasitas modelnya sama.

**Kapan lanjut:** Kalau menyebut min_child_weight sebagai jumlah minimum sampel.

**Bacakan lanjutannya:** Min_child_weight XGBoost membatasi jumlah sampel atau jumlah Hessian?

**Arah jawaban lanjut:** Jumlah Hessian, yaitu ukuran kelengkungan loss; bukan langsung jumlah sampel.

**Dasar:** L2: Algoritma; L3: Baseline dan Ruang Pencarian; K5, K6.

## P1-25 - Sulit

**Bacakan:** Kalau target sebuah aroma bernilai nol, apakah molekulnya pasti tidak punya aroma itu?

**Maksudnya:** Data tidak menyediakan tes penciuman lengkap untuk semua label pada semua molekul.

**Pegangan jawaban (tidak dibacakan):**

- [ ] Satu berarti label tercatat; nol berarti label itu tidak tercatat.
- [ ] Prediksi positif tanpa anotasi disebut FP, tetapi belum otomatis kesalahan penciuman yang terbukti.
- [ ] FN berarti label tercatat terlewat; metrik menilai kecocokan dengan catatan dataset.

**Kapan lanjut:** Kalau menganggap semua nol pasti negatif secara nyata.

**Bacakan lanjutannya:** Sudah ada panel penciuman yang memeriksa seluruh label nol itu?

**Arah jawaban lanjut:** Belum; nol tidak boleh diperlakukan sebagai negatif sensori terverifikasi.

**Dasar:** L3: Target Aroma; L4: Confusion dan Keterbatasan.

## P1-26 - Sulit

**Bacakan:** Cara membaca grafik learning curve di skripsimu bagaimana?

**Maksudnya:** Di penelitian ini, learning curve bukan grafik jumlah sampel training.

**Pegangan jawaban (tidak dibacakan):**

- [ ] Sumbu mendatar menunjukkan jumlah pohon; kurva memakai 109 label dan lima fold seed 42.
- [ ] Training bisa terus naik saat validasi mendatar atau turun; ini tanda overfitting.
- [ ] Kurva tidak memakai test, tidak memilih ulang jumlah pohon, dan belum membuktikan overfitting hilang.

**Kapan lanjut:** Kalau bilang jumlah pohon final dipilih ulang dari puncak kurva.

**Bacakan lanjutannya:** Kalau puncak LightGBM D sekitar 850 pohon, kenapa model final tetap 1.100?

**Arah jawaban lanjut:** Model final mengikuti pengaturan hasil optimasi; kurva ini diagnostik, tanpa pemilihan ulang atau early stopping.

**Dasar:** L3: Visualisasi; L4: Learning Curve.

## P1-27 - Sulit

**Bacakan:** Apa buktinya model yang dipakai aplikasi sesuai dengan model penelitian?

**Maksudnya:** Tes ini membandingkan dua implementasi model, bukan membandingkan prediksi dengan hidung manusia.

**Pegangan jawaban (tidak dibacakan):**

- [ ] 109 model asli disalin, lalu identitas, urutan fitur, dan urutan label diperiksa.
- [ ] Uji tersimpan memakai 32 vektor training tetap dan dua molekul: 34 input menghasilkan 3.706 skor.
- [ ] Selisih skor maksimum dan beda keputusan sama-sama nol pada uji itu; bukan berarti akurasi aroma 100 persen.

**Kapan lanjut:** Kalau bilang hasilnya dijamin sama untuk semua kemungkinan senyawa.

**Bacakan lanjutannya:** Apakah 34 input sudah membuktikan semua kemungkinan SMILES dan versi library?

**Arah jawaban lanjut:** Belum; kesimpulannya terbatas pada cakupan pengujian yang tercatat.

**Dasar:** L4: Verifikasi; A2, A3.

## P1-28 - Sulit

**Bacakan:** Kalau rata-rata hasil naik setelah tambah fitur, apakah semua aroma ikut membaik?

**Maksudnya:** Nilai rata-rata bisa naik walaupun beberapa bagian turun.

**Pegangan jawaban (tidak dibacakan):**

- [ ] Rata-rata AP naik; arah kontras AP validasi tambahan fitur juga positif pada lima seed yang diperiksa.
- [ ] Hasil per label tetap ada yang naik dan turun.
- [ ] Contoh popcorn: AP 0,916667, tetapi hanya tiga positif test; jumlah contoh perlu ikut dibaca.

**Kapan lanjut:** Kalau bilang semua label pasti membaik.

**Bacakan lanjutannya:** Kalau begitu, kenapa ada selisih negatif di tabel per label?

**Arah jawaban lanjut:** Perbaikan rata-rata tidak berlaku merata pada seluruh label.

**Dasar:** L4: Pengaruh dan Variasi Label; L6; K3.

## P1-29 - Sulit

**Bacakan:** Kalau dosen bilang ini hanya membandingkan dua library, kamu akan menjawab apa?

**Maksudnya:** Jawaban yang kuat menunjukkan pekerjaan dan temuannya tanpa membesar-besarkan kebaruan.

**Pegangan jawaban (tidak dibacakan):**

- [ ] Ada kurasi beberapa sumber, seleksi label dari training, grouped split, dan delapan kandidat eksperimen.
- [ ] Ada temuan yang spesifik: AP naik dengan fitur/tuning, tetapi F1 ambang tetap turun pada kontras tuning.
- [ ] Kontribusinya bukti perbandingan dan integrasi teknis; bukan algoritma boosting baru.

**Kapan lanjut:** Kalau hanya membela dengan menunjukkan aplikasi.

**Bacakan lanjutannya:** Kalau aplikasinya tidak dibahas, temuan penelitiannya masih apa?

**Arah jawaban lanjut:** Pengaruh kondisi fitur/optimasi pada AP dan F1 beserta batas interpretasinya.

**Dasar:** L5: Kontribusi; L3, L4.

## P1-30 - Sulit

**Bacakan:** Kalau penelitian ini diteruskan, apa yang paling perlu dikerjakan dulu? Kenapa?

**Maksudnya:** Prioritas harus menjawab kelemahan utama, bukan sekadar menambah model yang lebih rumit.

**Pegangan jawaban (tidak dibacakan):**

- [ ] Evaluasi memakai data baru yang belum pernah dilihat dan perbaikan validasi, misalnya nested CV.
- [ ] Tinjau alias/anotasi bersama pakar; scaffold split bisa menguji generalisasi struktur berbeda.
- [ ] Uji pengguna dan operasional aplikasi juga diperlukan; semuanya masih usulan lanjutan.

**Kapan lanjut:** Kalau langsung menyarankan deep learning sebagai solusi semua masalah.

**Bacakan lanjutannya:** Kalau modelnya diganti, masalah akses test dan label yang belum lengkap otomatis selesai?

**Arah jawaban lanjut:** Tidak; kualitas anotasi dan rancangan evaluasi tetap perlu diperbaiki.

**Dasar:** L4: Keterbatasan; L5: Saran.

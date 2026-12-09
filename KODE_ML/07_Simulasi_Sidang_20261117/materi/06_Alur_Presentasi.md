# Alur Presentasi dan Catatan Pembicara

Slide 1–26 merupakan presentasi utama. Slide 27–33 disembunyikan saat slide show dan tersedia untuk tanya jawab. Gunakan sekitar 18–22 menit sebagai alokasi latihan, kemudian sesuaikan dengan ketentuan sidang yang berlaku.

## Slide 1. Judul dan identitas

Sampaikan judul dan identitas. Buka dengan sifat multi-label aroma satu molekul. Fokus penelitian adalah komparasi fitur dan optimasi pada dua algoritma, dengan Essenza sebagai implementasi pendukung. Alokasi latihan slide utama sekitar 18–22 menit. Slide 27–33 merupakan cadangan tersembunyi yang dapat dibuka saat tanya jawab.

## Slide 2. Tantangan klasifikasi aroma molekul

Jelaskan mengapa satu struktur dapat memiliki beberapa catatan aroma. Data dari sumber berbeda mempunyai format dan istilah berbeda, serta banyak label positif yang jarang. Hubungkan tantangan tersebut dengan perlunya komparasi kandidat pada data dan prosedur yang sama. Target penelitian mengikuti catatan aroma, bukan uji sensori baru.

## Slide 3. Posisi terhadap penelitian terdahulu

Suh menguji Morgan dan delapan deskriptor sebagai representasi terpisah. Penelitian ini menguji penambahan deskriptor pada Morgan, serta kondisi baseline dan hasil Optuna. Saini memberi konteks klasifikasi multi-label, sedangkan Tyagi memberi konteks fitur fisikokimia. Kebaruan dibatasi pada kontribusi empiris dan teknis yang dinyatakan, tanpa klaim pertama di seluruh literatur.

## Slide 4. Rumusan masalah dan tujuan

Jelaskan dua tujuan secara berurutan: mengimplementasikan pipeline kedua algoritma, kemudian mengevaluasi perbedaan kinerja menurut kondisi fitur dan optimasi. Hasil delapan kandidat menjawab tujuan evaluasi. Integrasi Essenza mendukung tujuan implementasi dan belum membuktikan manfaat pengguna.

## Slide 5. Cakupan penelitian

Tegaskan bahwa unit prediksi adalah satu molekul terhubung dengan struktur diketahui. Model menghasilkan 109 skor yang dapat menghasilkan beberapa label positif sekaligus. Campuran parfum, intensitas, keamanan, dan stabilitas formula berada di luar evaluasi. Skor belum merupakan probabilitas persepsi manusia yang terkalibrasi.

## Slide 6. Alur penelitian

Ikuti lima fase pada diagram aktif laporan. Setelah kurasi, kelompok, dan split tetap, Optuna mencari parameter C/D. Validasi berulang menilai semua kandidat dan menentukan pilihan. Semua kandidat kemudian dilatih ulang dari awal pada seluruh training untuk evaluasi test. Urutan tahap akhir ini tidak menghapus riwayat akses test sebelumnya.

## Slide 7. Kurasi lima sumber data

Bedakan baris sumber dari molekul unik. Ada 13.337 baris awal dan 1.560 penolakan pada alasan pertama yang gagal. Sebanyak 11.777 baris diterima, lalu 5.091 rekaman berulang digabung menjadi 6.686 molekul unik. Penggabungan mempertahankan union label dan asal sumber, bukan membuang ribuan molekul unik.

## Slide 8. Seleksi label dan ketidakseimbangan

Kamus memuat 184 istilah dari arsip IFRA 2019. Sesudah split, hanya frekuensi training menentukan label yang memenuhi sedikitnya 30 positif dan dua negatif. Hasilnya 109 label. Grafik menunjukkan 66 label mempunyai kurang dari 120 positif. Nilai nol berarti tidak tercatat. Pemetaan alias dan kelengkapan anotasi tetap membatasi interpretasi.

## Slide 9. Representasi struktur dan sifat molekul

Morgan radius 2 memetakan lingkungan atom hingga dua ikatan melalui hashing ke 2.048 bit. Collision memungkinkan pola berbeda berbagi posisi bit. Delapan deskriptor memberi ringkasan sifat numerik dari struktur yang sama. A/C mempunyai 2.048 fitur, B/D 2.056. Kiralitas tidak masuk Morgan. Delapan fitur belum diuji melalui ablasi satu per satu.

## Slide 10. Pembagian berdasarkan kelompok molekul

Kelompok terbentuk dari struktur tanpa stereokimia atau Morgan historis 1.024 yang identik, termasuk hubungan berantai. Split kelompok seed 42 menghasilkan 5.353 training dan 1.333 test. Proporsi 20% diterapkan pada kelompok. Overlap grup dan Morgan identik tidak ditemukan, tetapi scaffold atau struktur yang sebagian mirip belum sepenuhnya terpisah. Fold validasi dibentuk per label.

## Slide 11. Delapan kandidat eksperimen

Definisikan A sampai D sebelum membaca hasil. B–A membandingkan tambahan paket deskriptor dengan parameter baseline tetap. C–A dan D–B membandingkan hasil pencarian dengan baseline pada representasi tetap. D–C dapat melibatkan perubahan parameter, terutama pada LightGBM. Semua kondisi memakai RDKit untuk menghitung Morgan.

## Slide 12. Pemodelan dengan Binary Relevance

Binary Relevance berarti satu klasifier biner untuk setiap label, tanpa pemodelan dependensi label secara eksplisit. Bobot N/(2Nc) dihitung dari training label yang sedang dilatih pada setiap fold. XGBoost menggunakan histogram dan LightGBM memakai gbdt dengan pertumbuhan leaf-wise. Seratus pohon tidak membuktikan kapasitas kedua algoritma identik. Eksperimen memakai CPU dengan enam thread dan seed model 42.

## Slide 13. Rancangan dan biaya optimasi Optuna

Satu trial lengkap menilai satu kombinasi parameter bersama pada 109 label dan lima fold, yaitu 545 fitting. Anggaran sama delapan jam tidak menyamakan jumlah trial. XGBoost hanya menyelesaikan 12 trial per studi dan best trial indeks 2 berasal dari fase awal sampler. Ada satu trial terputus per studi. Tidak ada early stopping, pruning, atau kontrol random/grid search.

## Slide 14. Validasi, pemilihan, dan evaluasi akhir

AP dihitung per label pada setiap fold validasi, lalu dirata-ratakan antarfold, antarlabel, dan antarseed. Tuning memakai seed fold 42. Evaluasi berulang memakai seed 7, 21, 42, 84, dan 100 dengan seed model tetap. Rata-rata tersebut bukan AP dari pooled OOF. Test menilai model hasil refit seluruh training dengan rata-rata antarlabel, tanpa pengulangan CV.

## Slide 15. LightGBM D terpilih berdasarkan validasi

LightGBM D terpilih dengan mean macro AP validasi 0,299731 dan SD sampel 0,001360. XGBoost D mempunyai mean 0,296959 dan SD 0,001128. Selisih mean 0,002772 positif pada lima seed yang diperiksa. Hasil bersifat deskriptif. SD bukan interval kepercayaan dari lima dataset independen, dan belum ada uji signifikansi. Angka rinci tersedia pada slide cadangan 27.

## Slide 16. Hasil test delapan kandidat

AP dan AUROC berasal dari skor, sedangkan precision, recall, dan F1 memakai keputusan pada threshold 0,5. Semua 109 label mempunyai kedua kelas pada test. LightGBM D tertinggi pada AP dan AUROC, B tertinggi pada precision dan F1, serta C tertinggi pada recall. Angka dibulatkan empat desimal untuk tampilan. Pemilihan model tetap berdasarkan validasi.

## Slide 17. AP lebih tinggi, F1 pada 0,5 lebih rendah

Dibanding B, LightGBM D meningkatkan AP test dari 0,296380 ke 0,310531 tetapi menurunkan F1 dari 0,320721 ke 0,293156. Recall naik dan precision turun. AP menilai ranking, F1 menilai keputusan pada ambang tertentu. Threshold 0,5 belum optimal atau terkalibrasi. Jangan memilih ulang kandidat berdasarkan hasil test.

## Slide 18. Dampak fitur dan tuning pada test

Kontras fitur B–A dan D–C meningkatkan AP serta F1 secara agregat, tetapi tidak setiap metrik atau label membaik. Kontras tuning C–A dan D–B menaikkan AP sekaligus menurunkan F1 pada 0,5. Untuk LightGBM, D–C juga mengubah parameter hasil pencarian. Semua delta adalah selisih skor absolut, bukan perubahan relatif dalam persen.

## Slide 19. Kurva terhadap jumlah pohon

Dua panel menggunakan titik diagnostik aktual untuk LightGBM A dan D. Sumbu mendatar adalah jumlah pohon, dengan batas berbeda mengikuti kandidat. Sumbu AP sama 0–1. A menunjukkan skor training terus naik saat validasi menurun setelah puncak. D masih mempunyai gap. Kurva memakai lima fold, 109 label, seed 42, tanpa test. Puncak kurva tidak digunakan memilih ulang jumlah pohon.

## Slide 20. Kinerja per label perlu dibaca bersama support

Baca AP bersama jumlah positif. Fruity memiliki 511 positif test, sedangkan tea 13, narcissus dua, dan popcorn tiga. AP popcorn tinggi belum membuktikan kestabilan pada populasi luas. Macro memberi bobot label sama, tetapi ketidakpastian masing-masing label tidak sama. Tabel seluruh label tersedia pada lampiran evaluasi.

## Slide 21. Perbandingan kontekstual dengan Suh

Suh menggunakan 8.681 molekul dari sepuluh sumber dan 100 label. Penelitian ini memakai 6.686 molekul dari lima sumber dan 109 label. AUPRC Suh belum dipastikan sama rumus dan averaging dengan AP penelitian ini. Data, kurasi, split, parameter, dan threshold juga berbeda. Tabel hanya komparasi kontekstual. Bukti pengaruh metode berasal dari kontras internal pada dataset yang sama.

## Slide 22. Arsitektur lokal Essenza

Android mengirim satu struktur melalui USB, sedangkan komputer menjalankan FastAPI, RDKit, dan 109 model LightGBM asli. adb reverse menghubungkan localhost pada HP dengan layanan PC. Frontend memeriksa identitas model, skema, urutan label, dan skor. Riwayat tersimpan pada HP. Prediksi baru memerlukan komputer dan layanan aktif. Implementasi aktif tidak menjalankan ONNX atau TFLite di Android.

## Slide 23. Pemilihan struktur dan hasil prediksi

Screenshot asli memperlihatkan bahwa C2H6O cocok dengan etanol CCO dan dimetil eter COC. Pengguna memilih satu struktur sebelum prediksi. Etanol menghasilkan tujuh label pada threshold 0,5. Ethereal 95,3% adalah skor model, bukan intensitas, kadar, atau peluang persepsi terkalibrasi. Cuplikan hanya menampilkan awal daftar dan merupakan bukti antarmuka tersimpan.

## Slide 24. Bukti pengujian implementasi

Pisahkan tiga jenis bukti. Parity 34 input kali 109 label menghasilkan 3.706 skor identik terhadap sumber pada cakupan uji. Sebanyak 82 tes JavaScript menilai logika dan antarmuka, dengan layanan tiruan untuk tes UI. Sebanyak 18 tes API terdiri atas 14 endpoint dan empat integritas. Bukti perangkat berasal dari pengujian Samsung SM-G990E yang terdokumentasi. Semua ini belum menggantikan evaluasi sensori atau pengguna.

## Slide 25. Keterbatasan dan arah pengembangan

Prioritaskan batas yang memengaruhi kesimpulan. Riwayat akses test dan validasi nonnested membatasi generalisasi. Anotasi dan alias belum tervalidasi ahli. Terdapat 616 kelompok dengan 1.474 molekul yang mempunyai fitur gabungan identik tetapi target berbeda. Usulan data eksternal, nested CV, scaffold split, dan ablasi merupakan pekerjaan lanjutan yang belum selesai dilakukan.

## Slide 26. Simpulan

Tutup dengan jawaban dua tujuan. Implementasi dan komparasi delapan kandidat telah dijalankan, dan LightGBM D dipilih menurut mean AP validasi. Tambahan deskriptor serta optimasi meningkatkan AP, namun manfaatnya tidak merata pada metrik dan label. Essenza mempertahankan jalur model asli pada PC lokal. Kesimpulan tetap eksploratori, belum membuktikan manfaat pengguna atau generalisasi eksternal.

## Slide 27. Cadangan: mean dan SD AP validasi (cadangan)

Tabel ini menyediakan mean dan SD presisi enam desimal. SD sampel memakai ddof 1 dan mencerminkan perubahan pembagian fold, bukan seluruh variasi pipeline. Tabel per seed ada pada lampiran. Jangan membandingkan selisih dengan SD sebagai pengganti uji signifikansi.

## Slide 28. Cadangan: parameter hasil Optuna (cadangan)

Angka desimal parameter dibulatkan untuk tampilan. Model asli memakai nilai presisi penuh tersimpan. XGBoost C dan D memperoleh recipe sama pada dua studi terpisah. LightGBM C dan D memperoleh recipe berbeda, sehingga D–C belum mengisolasi pengaruh fitur pada konfigurasi yang sama. Parameter tambahan XGBoost dan subsample_freq LightGBM tertulis di bawah tabel.

## Slide 29. Cadangan: ruang pencarian hiperparameter (cadangan)

Rentang pencarian merupakan keputusan eksperimen. Learning rate dan regularisasi memakai skala log sesuai tabel. Tambahan XGBoost adalah min_child_weight 1–30 pada skala log serta gamma 0–5. LightGBM memakai min_child_samples 10–150 dan num_leaves 8 sampai minimum 128 atau 2 pangkat depth. subsample_freq 1 tetap. Baseline tidak seluruhnya tercakup, sehingga tuning tidak menjamin mempertahankan baseline.

## Slide 30. Cadangan: definisi dan agregasi metrik (cadangan)

AP adalah penjumlahan precision yang dibobot kenaikan recall, bukan integrasi trapesium PR. Macro F1 adalah rata-rata F1 tiap label, bukan F1 yang dihitung dari mean precision dan recall. Mengganti threshold keputusan saja tidak mengubah skor atau ranking, sehingga AP dan AUROC tetap. Validasi dan test memakai agregasi berbeda sebagaimana alur metode.

## Slide 31. Cadangan: confusion matrix dan accuracy (cadangan)

Total pasangan molekul–label adalah 1.333 kali 109, yaitu 145.297. Hitungan tabel merupakan jumlah seluruh label. Precision, recall, atau F1 yang dihitung dari jumlah ini adalah micro. Macro memerlukan hitungan per label terlebih dahulu. Semua negatif memiliki accuracy lebih tinggi tetapi recall dan F1 nol. Target nol berarti tidak tercatat, sehingga FP belum otomatis kesalahan sensori yang terverifikasi.

## Slide 32. Cadangan: kurva XGBoost A dan D (cadangan)

Dua panel berasal dari titik diagnostik aktual. XGBoost A mencapai puncak validasi yang tercatat pada sekitar 30 pohon sebelum menurun. XGBoost D meningkat sampai batas 1.200 pohon yang diperiksa. Hal itu belum membuktikan jumlah pohon optimal atau pencarian mencapai plateau. Kurva satu seed tidak menggantikan mean validasi lima seed.

## Slide 33. Cadangan: referensi utama (cadangan)

Daftar ini berisi rujukan utama untuk pembahasan. Bibliografi lengkap mengikuti 33 entri aktif skripsi. Gunakan catatan sumber pada setiap slide dan peta sumber untuk penelusuran. Jangan menambahkan asumsi tentang parameter atau prosedur studi Suh yang tidak dilaporkan.


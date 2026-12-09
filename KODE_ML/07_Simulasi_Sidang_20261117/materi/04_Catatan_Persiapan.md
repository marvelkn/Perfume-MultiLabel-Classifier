# Catatan Persiapan Sidang

## Prioritas penguasaan

| Urutan | Topik | Bukti kamu sudah menguasai |
|---|---|---|
| 1 | Tujuan, gap, kontribusi, batas molekul tunggal | Menjelaskan penelitian dalam satu menit dan membedakannya dari prediksi parfum campuran. |
| 2 | Rantai kurasi dan target | Menggambar 13.337 → 11.777 → 6.686; menjelaskan 184 → 109, union label, arti nol, dan alias. |
| 3 | Split dan leakage | Menjelaskan grup historis, 5.353/1.333, fold per label, training-only weighting, serta yang belum dicegah grouped split. |
| 4 | AP validasi dan test | Menggambar urutan fold → label → seed, lalu menjelaskan refit final dan macro AP test tanpa pengulangan fold. |
| 5 | AP, F1, accuracy, kalibrasi | Menjelaskan kenapa D terpilih meski F1 B lebih tinggi, dan kenapa all-negative accuracy tinggi. |
| 6 | A–D dan kontrol eksperimen | Memilih kontras yang tepat untuk fitur atau tuning serta menjelaskan keterbatasan D–C. |
| 7 | Morgan dan delapan deskriptor | Menjelaskan radius, bit, hashing, collision, chirality, sifat tiap deskriptor, dan urutan fitur. |
| 8 | Boosting dan Optuna | Menjelaskan loss vs objektif seleksi, parameter kompleksitas, trial, TPE startup, anggaran, dan tidak adanya early stopping. |
| 9 | Ancaman validitas | Menjelaskan akses test, nonnested CV, SD bukan CI, label jarang, konflik fitur identik, dan rencana evaluasi baru. |
| 10 | Essenza dan bukti teknis | Menggambar jalur Android–USB–PC, membedakan tes UI, parity, evaluasi test, dan manfaat pengguna. |

## Angka acuan

| Fakta | Nilai yang perlu dikenali |
|---|---|
| Dataset | 6.686 molekul, 5.363 kelompok, 109 label |
| Split | 5.353 training, 1.333 test |
| Representasi | Morgan radius 2 tanpa chirality, 2.048 bit; +8 menjadi 2.056 fitur float32 |
| Kondisi | A/B baseline 100 pohon, C/D hasil Optuna 8 jam per studi |
| CV | 5 fold per label, seed 7/21/42/84/100, seed model tetap 42 |
| Model terpilih | LightGBM D, AP validasi 0,299731 ± SD 0,001360 |
| Pembanding terbaik XGB | XGBoost D, AP validasi 0,296959 |
| Hasil D | AP test 0,310531, AUROC 0,842985, F1 0,293156 pada 0,5 |
| Hasil B LightGBM | AP test 0,296380, F1 0,320721 pada 0,5 |
| All-negative | Accuracy 0,960970, recall/F1 nol |
| Trial selesai | XGB C/D 12/12, LightGBM C/D 104/74 |
| Konflik fitur identik | 616 kelompok, 1.474 molekul |
| Uji integrasi tersimpan | 34 input, 3.706 skor, maksimum selisih 0 dan keputusan berbeda 0 |

Tidak perlu menghafal enam desimal semua tabel. Kuasai urutan besarnya, kandidat pembanding, konteks metrik, dan letak bukti. Enam desimal tersedia pada slide cadangan/tabel materi.

## Delapan deskriptor dalam bahasa sederhana

| Nama | Inti informasi |
|---|---|
| MolWt | Ukuran massa molekul menurut bobot atom rata-rata |
| MolLogP | Kecenderungan berada pada fase lemak dibanding air |
| NumHDonors | Potensi donor ikatan hidrogen menurut definisi RDKit |
| NumHAcceptors | Potensi akseptor ikatan hidrogen |
| TPSA | Luas permukaan polar topologis |
| NumRotatableBonds | Ikatan yang dapat berotasi menurut aturan RDKit |
| HeavyAtomCount | Jumlah atom selain hidrogen |
| RingCount | Jumlah cincin menurut RDKit |

## Latihan di papan atau kertas

1. **Alur data:** gambar hubungan tabel sumber, identitas, validasi struktur, pemetaan label, penggabungan, pembentukan grup, split, seleksi label, dan ekstraksi fitur.
2. **Alur penilaian:** untuk satu kandidat, gambar 109 label. Pada tiap label ada lima fold per seed. Tunjukkan tiga tingkat rata-rata dan tahap refit seluruh training sebelum test.
3. **Bobot kelas:** gunakan contoh latihan sintetis 100 sampel, 10 positif dan 90 negatif. Bobot positif = 100/(2×10) = 5, negatif = 100/(2×90) ≈ 0,556. Total bobot masing-masing kelas 50. Angka ini latihan hitung, bukan komposisi dataset penelitian.
4. **AP sederhana:** contoh latihan sintetis tanpa skor seri: urutan label setelah sorting skor adalah [1, 0, 1, 0]. Dua positif ada pada peringkat 1 dan 3, sehingga AP = (1 + 2/3)/2 = 5/6 ≈ 0,8333. Jelaskan mengapa memindah satu threshold keputusan tanpa mengubah skor tidak mengubah AP. Contoh ini bukan hasil eksperimen.
5. **F1 dan agregasi:** dari confusion LightGBM D, TP=3.525, FP=8.946, FN=2.146. Menggunakan gabungan hitungan memberi micro-F1 sekitar 0,3886. Macro-F1 tetap 0,293156 karena dihitung per label dahulu. Jangan menukar kedua angka.
6. **Arsitektur:** gambar batas Android dan komputer. Tunjukkan di mana SMILES divalidasi, fitur dihitung, model berjalan, dan riwayat disimpan.

## Rumus yang perlu dapat dijelaskan

- **Bobot:** w_c = N/(2N_c), hanya dari bagian training label yang sedang dilatih.
- **AP:** AP_j = Σ_k (R_jk − R_j,k−1)P_jk. Pada skor tanpa tie, dapat dipahami sebagai rata-rata precision pada peringkat setiap positif.
- **Macro AP:** rata-rata AP semua label. Untuk validasi penelitian, AP per label lebih dahulu dirata-ratakan antarfold, kemudian antarlabel, dan antar-seed.
- **Precision:** TP/(TP+FP). **Recall:** TP/(TP+FN).
- **F1 per label:** 2TP/(2TP+FP+FN). **Macro F1:** rata-rata F1 label.
- **Accuracy biner:** (TP+TN)/(TP+TN+FP+FN), dihitung per label dalam pelaporan.

## Jawaban singkat ketika informasi belum tersedia

| Pertanyaan | Inti jawaban yang aman dan jujur |
|---|---|
| Mengapa tepat 2.048 bit, radius 2, atau 30 positif? | “Itu keputusan representasi/operasional yang dipakai konsisten dan mempunyai pijakan metode, tetapi belum saya buktikan optimal melalui ablasi.” |
| Deskriptor mana paling berpengaruh? | “Eksperimen saya menguji paket delapan fitur. Pengaruh satu per satu belum diisolasi.” |
| Mengapa skor rendah? | “Data tidak seimbang, anotasi tidak lengkap, dan representasi mempunyai keterbatasan. Kontribusi masing-masing penyebab belum saya kuantifikasi.” |
| Apakah beda model signifikan? | “Belum ada uji signifikansi. Saya melaporkan perbedaan deskriptif pada split yang diperiksa.” |
| Seberapa cepat di HP? | “Inferensi berlangsung di komputer. Pengukuran latency dan memori yang sistematis tidak menjadi hasil penelitian yang dilaporkan.” |
| Sudah diuji pengguna? | “Belum. Bukti tersedia adalah pengujian teknis dan contoh perangkat yang terdokumentasi.” |

## Demonstrasi Essenza

Gunakan setup lokal yang sudah ada. Jangan memasang ulang dependensi atau mengganti artefak tepat sebelum latihan. Buka panduan lokal pada repo aktif jika koneksi perlu diperiksa.

1. Pastikan komputer menjalankan layanan lokal, model v7 termuat, HP terhubung, dan adb reverse tersedia.
2. Cari C2H6O dan jelaskan mengapa harus memilih etanol atau dimetil eter.
3. Pilih satu struktur, jalankan prediksi, jelaskan makna skor per label dan ambang 0,5.
4. Perlihatkan Riwayat dan Koleksi, lalu jelaskan penyimpanan hasil terjadi pada HP.
5. Jika layanan tidak aktif, jelaskan bahwa prediksi baru bergantung komputer dan riwayat lama tetap bisa dibuka. Tidak perlu menyamarkan kegagalan koneksi sebagai prediksi.
6. Screenshot di slide adalah bukti antarmuka tersimpan, bukan tanda bahwa layanan pasti sedang aktif saat presentasi.

## Rencana tiga sesi latihan

| Sesi | Fokus | Hasil yang dicatat |
|---|---|---|
| 1 | Presentasi penuh dan pertanyaan mudah kedua penguji | Istilah yang tertukar, alur terlalu panjang, serta kesalahan angka pokok |
| 2 | Metode dan hasil tingkat menengah | Keputusan yang belum dapat dijustifikasi dan ketidakjelasan sumber |
| 3 | Pertanyaan sulit serta follow-up bercabang | Overclaim, respons saat tidak tahu, dan konsistensi jawaban dengan slide |

Sebelum sidang resmi, cocokkan kembali identitas, tanggal, format kampus, formulir bimbingan/kemiripan, dan aturan presentasi terbaru. Ini pemeriksaan administrasi yang terpisah dari mutu metodologi penelitian.

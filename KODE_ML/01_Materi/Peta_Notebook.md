# Peta notebook per bagian materi

Penanda sel mengikuti pemeriksaan **17 November 2026**. Nomor halaman mengikuti panduan versi bahasa sederhana, **63 halaman**. Semua notebook dibaca sebagai JSON tanpa menjalankan sel.

**Cara membaca sel:** hitung dari atas mulai 1, termasuk Markdown dan kode. Nomor ini bukan angka eksekusi `In [ ]`. Rentang mencakup judul dan sel kode tepat sesudahnya. Gunakan Ctrl+F untuk judul; ID sel dicantumkan sebagai penanda yang tetap dapat dicocokkan bila tampilan editor berbeda.

**Urutan:** baca materi → buka bagian notebook yang ditandai → periksa source/output tersimpan → jelaskan hubungan dan batasnya. Tidak perlu Run All. Gerbang `JALANKAN_EKSPERIMEN_BARU = False` tetap dipertahankan.

**Cakupan:** threshold utama 0,5. Bagian analisis threshold tambahan dalam arsip notebook tidak menjadi jalur belajar aktif. Nama berkas notebook tetap dipertahankan.

| Bagian PDF | Halaman | Notebook pendamping |
|---|---|---|
| Cara memakai panduan ini | 3 | Konsep / sumber pendamping; lihat petunjuk bagian |
| 1. Masalah, tujuan, dan posisi penelitian | 4-6 | Konsep / sumber pendamping; lihat petunjuk bagian |
| 2. Sumber data dan cleaning | 7-10 | [NB01: 01_Sumber_Data.ipynb](../01_Sumber_Data.ipynb); [NB02: 02_Preprocessing_dan_Audit_Label.ipynb](../02_Preprocessing_dan_Audit_Label.ipynb) |
| 3. Kamus, pemetaan, dan 109 label | 11-14 | [NB02: 02_Preprocessing_dan_Audit_Label.ipynb](../02_Preprocessing_dan_Audit_Label.ipynb); [NB04: 04_Grup_Split_dan_Fold.ipynb](../04_Grup_Split_dan_Fold.ipynb) |
| 4. Struktur molekul menjadi fitur | 15-18 | [NB01: 01_Sumber_Data.ipynb](../01_Sumber_Data.ipynb); [NB03: 03_Dataset_dan_Fitur.ipynb](../03_Dataset_dan_Fitur.ipynb) |
| 5. Kelompok, split, fold, dan seed | 19-22 | [NB04: 04_Grup_Split_dan_Fold.ipynb](../04_Grup_Split_dan_Fold.ipynb); [NB06: 06_Optuna_CV_dan_OOF.ipynb](../06_Optuna_CV_dan_OOF.ipynb); [NB07: 07_Evaluasi_dan_Pemilihan.ipynb](../07_Evaluasi_dan_Pemilihan.ipynb) |
| 6. Cara model belajar dan bobot kelas | 23-26 | [NB05: 05_Model_dan_Bobot.ipynb](../05_Model_dan_Bobot.ipynb) |
| 7. Desain A-D, parameter, dan Optuna | 27-31 | [NB05: 05_Model_dan_Bobot.ipynb](../05_Model_dan_Bobot.ipynb); [NB06: 06_Optuna_CV_dan_OOF.ipynb](../06_Optuna_CV_dan_OOF.ipynb) |
| 8. Dari skor hingga hasil evaluasi | 32-39 | [NB05: 05_Model_dan_Bobot.ipynb](../05_Model_dan_Bobot.ipynb); [NB06: 06_Optuna_CV_dan_OOF.ipynb](../06_Optuna_CV_dan_OOF.ipynb); [NB07: 07_Evaluasi_dan_Pemilihan.ipynb](../07_Evaluasi_dan_Pemilihan.ipynb); [NB08: 08_Prediksi_Molekul.ipynb](../08_Prediksi_Molekul.ipynb) |
| 9. Membaca hasil dan pembanding AP | 40-44 | [NB03: 03_Dataset_dan_Fitur.ipynb](../03_Dataset_dan_Fitur.ipynb); [NB07: 07_Evaluasi_dan_Pemilihan.ipynb](../07_Evaluasi_dan_Pemilihan.ipynb) |
| 10. Dari model penelitian ke Essenza | 45-48 | [NB08: 08_Prediksi_Molekul.ipynb](../08_Prediksi_Molekul.ipynb) |
| 11. Menyusun kesimpulan yang bisa dipertahankan | 49-52 | [NB02: 02_Preprocessing_dan_Audit_Label.ipynb](../02_Preprocessing_dan_Audit_Label.ipynb); [NB04: 04_Grup_Split_dan_Fold.ipynb](../04_Grup_Split_dan_Fold.ipynb); [NB07: 07_Evaluasi_dan_Pemilihan.ipynb](../07_Evaluasi_dan_Pemilihan.ipynb); [NB08: 08_Prediksi_Molekul.ipynb](../08_Prediksi_Molekul.ipynb) |
| 12. Latihan menjelaskan penelitian dari awal sampai akhir | 53-55 | [NB02: 02_Preprocessing_dan_Audit_Label.ipynb](../02_Preprocessing_dan_Audit_Label.ipynb); [NB03: 03_Dataset_dan_Fitur.ipynb](../03_Dataset_dan_Fitur.ipynb); [NB05: 05_Model_dan_Bobot.ipynb](../05_Model_dan_Bobot.ipynb); [NB06: 06_Optuna_CV_dan_OOF.ipynb](../06_Optuna_CV_dan_OOF.ipynb); [NB07: 07_Evaluasi_dan_Pemilihan.ipynb](../07_Evaluasi_dan_Pemilihan.ipynb); [NB08: 08_Prediksi_Molekul.ipynb](../08_Prediksi_Molekul.ipynb) |
| Lampiran A. Parameter, istilah, dan peta bukti | 56-58 | [NB03: 03_Dataset_dan_Fitur.ipynb](../03_Dataset_dan_Fitur.ipynb); [NB04: 04_Grup_Split_dan_Fold.ipynb](../04_Grup_Split_dan_Fold.ipynb); [NB05: 05_Model_dan_Bobot.ipynb](../05_Model_dan_Bobot.ipynb); [NB06: 06_Optuna_CV_dan_OOF.ipynb](../06_Optuna_CV_dan_OOF.ipynb); [NB07: 07_Evaluasi_dan_Pemilihan.ipynb](../07_Evaluasi_dan_Pemilihan.ipynb) |
| Lampiran B. Dasar akademis dan batas dukungannya | 59-63 | Konsep / sumber pendamping; lihat petunjuk bagian |

## Cara memakai panduan ini

Halaman PDF **3**.

### Pegangan yang perlu tetap konsisten — PDF hlm. 3

Tidak ada sel notebook khusus untuk bagian ini.

**Target:** Bedakan molekul, fitur, label, model, dan skor.

Belum perlu notebook; mulai dari Fase 1.

### Urutan belajar yang disarankan — PDF hlm. 3

Tidak ada sel notebook khusus untuk bagian ini.

**Target:** Ikuti urutan materi, cari judul sel, baca source/output, lalu jelaskan hubungannya.

Sel dihitung mulai 1 termasuk Markdown dan kode; bukan In [ ]. Cari judul dengan Ctrl+F.

## 1. Masalah, tujuan, dan posisi penelitian

Halaman PDF **4-6**.

### Mulai dari masalah yang spesifik — PDF hlm. 4

Tidak ada sel notebook khusus untuk bagian ini.

**Target:** Jelaskan kebutuhan multi-label dan batas satu molekul sebelum membaca implementasi.

Bagian konseptual: baca Bab I serta penelitian terdahulu Bab II; tidak ada sel notebook khusus latar belakang.

### Pertanyaan dan kontribusi skripsi — PDF hlm. 4

Tidak ada sel notebook khusus untuk bagian ini.

**Target:** Hubungkan dua tujuan penelitian dengan rancangan A-D dan bukti hasil.

Baca rumusan masalah, tujuan, dan batasan Bab I. Kode rancangan mulai dipelajari pada Fase 7.

**Latihan sidang:** gunakan sel pada subbagian yang sesuai untuk menunjukkan bukti jawaban; pertanyaan konseptual tetap memerlukan penjelasan laporan dan sumber akademis.

## 2. Sumber data dan cleaning

Halaman PDF **7-10**.

### Apa sebenarnya satu baris data? — PDF hlm. 7

- [01_Sumber_Data.ipynb](../01_Sumber_Data.ipynb), **sel 4-5** — Konfigurasi sumber [Inti] — ID judul `7b22c11e`.
- [01_Sumber_Data.ipynb](../01_Sumber_Data.ipynb), **sel 10-11** — Baca snapshot dan ukur tabel [Inti] — ID judul `c8d1a6d8`.
- [01_Sumber_Data.ipynb](../01_Sumber_Data.ipynb), **sel 32-33** — Ikuti contoh join GoodScents [Inti] — ID judul `142cbf22`.

**Target:** Ikuti konfigurasi lima sumber, bentuk tabel snapshot, dan contoh penggabungan identitas. Bedakan baris sumber dari molekul unik.

### Urutan pemeriksaan yang dipakai — PDF hlm. 7

- [01_Sumber_Data.ipynb](../01_Sumber_Data.ipynb), **sel 16-17** — parse_molecule [Inti] — ID judul `bc27148f`.
- [01_Sumber_Data.ipynb](../01_Sumber_Data.ipynb), **sel 26-27** — _attach_smiles [Inti] — ID judul `1032ec95`.
- [02_Preprocessing_dan_Audit_Label.ipynb](../02_Preprocessing_dan_Audit_Label.ipynb), **sel 16-17** — merge_sources [Inti] — ID judul `f0749ad3`.
- [02_Preprocessing_dan_Audit_Label.ipynb](../02_Preprocessing_dan_Audit_Label.ipynb), **sel 30-31** — Rekonsiliasi jumlah baris dan token — ID judul `746d1177`.

**Target:** Telusuri validasi struktur, pencocokan identitas, merge_sources, lalu rekonsiliasi baris diterima dan ditolak.

**Latihan sidang:** gunakan sel pada subbagian yang sesuai untuk menunjukkan bukti jawaban; pertanyaan konseptual tetap memerlukan penjelasan laporan dan sumber akademis.

## 3. Kamus, pemetaan, dan 109 label

Halaman PDF **11-14**.

### Tiga jumlah yang jangan dicampur — PDF hlm. 11

- [02_Preprocessing_dan_Audit_Label.ipynb](../02_Preprocessing_dan_Audit_Label.ipynb), **sel 6-7** — normalize [Inti] — ID judul `b9fab512`.
- [02_Preprocessing_dan_Audit_Label.ipynb](../02_Preprocessing_dan_Audit_Label.ipynb), **sel 10-11** — taxonomy_from_ifra [Inti] — ID judul `730f76fa`.
- [02_Preprocessing_dan_Audit_Label.ipynb](../02_Preprocessing_dan_Audit_Label.ipynb), **sel 14-15** — map_labels [Inti] — ID judul `d994f08d`.
- [02_Preprocessing_dan_Audit_Label.ipynb](../02_Preprocessing_dan_Audit_Label.ipynb), **sel 27-28** — Lihat semua alias manual — ID judul `845de8bc`.

**Target:** Pisahkan normalisasi, pembentukan kamus, pemetaan istilah, dan daftar alias: 184 istilah bukan 109 target.

### Bagaimana 109 label diperoleh? — PDF hlm. 11

- [02_Preprocessing_dan_Audit_Label.ipynb](../02_Preprocessing_dan_Audit_Label.ipynb), **sel 24-25** — Buktikan asal angka 109 [Inti] — ID judul `a1e11fb1`.
- [04_Grup_Split_dan_Fold.ipynb](../04_Grup_Split_dan_Fold.ipynb), **sel 10-11** — encode_and_split [Inti] — ID judul `733c9dcb`.
- [02_Preprocessing_dan_Audit_Label.ipynb](../02_Preprocessing_dan_Audit_Label.ipynb), **sel 36-37** — Normalisasi dan baris seluruh target nol [Inti] — ID judul `c0e68c3e`.

**Target:** Baca dukungan training dan syarat positif/negatif pada encode_and_split; jelaskan mengapa target seluruhnya nol tetap dipertahankan.

### Hubungan dengan cleaning dan perbedaan jumlah label antarstudi — PDF hlm. 12

- [02_Preprocessing_dan_Audit_Label.ipynb](../02_Preprocessing_dan_Audit_Label.ipynb), **sel 16-17** — merge_sources [Inti] — ID judul `f0749ad3`.
- [02_Preprocessing_dan_Audit_Label.ipynb](../02_Preprocessing_dan_Audit_Label.ipynb), **sel 24-25** — Buktikan asal angka 109 [Inti] — ID judul `a1e11fb1`.
- [02_Preprocessing_dan_Audit_Label.ipynb](../02_Preprocessing_dan_Audit_Label.ipynb), **sel 30-31** — Rekonsiliasi jumlah baris dan token — ID judul `746d1177`.
- [02_Preprocessing_dan_Audit_Label.ipynb](../02_Preprocessing_dan_Audit_Label.ipynb), **sel 33-34** — Label gagal: tampilkan dan telusuri seluruhnya — ID judul `2312ea9a`.

**Target:** Hubungkan penggabungan molekul, kehilangan istilah, dan dukungan label. Perbandingan Suh dipelajari dari laporan/paper, bukan disimpulkan dari jumlah label notebook.

**Latihan sidang:** gunakan sel pada subbagian yang sesuai untuk menunjukkan bukti jawaban; pertanyaan konseptual tetap memerlukan penjelasan laporan dan sumber akademis.

## 4. Struktur molekul menjadi fitur

Halaman PDF **15-18**.

### SMILES bukan angka masukan langsung ke classifier — PDF hlm. 15

- [01_Sumber_Data.ipynb](../01_Sumber_Data.ipynb), **sel 16-17** — parse_molecule [Inti] — ID judul `bc27148f`.
- [01_Sumber_Data.ipynb](../01_Sumber_Data.ipynb), **sel 18-19** — canonical_smiles [Inti] — ID judul `0fd66ed0`.
- [03_Dataset_dan_Fitur.ipynb](../03_Dataset_dan_Fitur.ipynb), **sel 26-27** — Lihat satu molekul yang memang ada dalam data [Inti] — ID judul `061d433d`.

**Target:** Ikuti parsing dan kanonisasi lalu lihat contoh molekul beserta vektor fitur/targetnya.

### Morgan 2.048 bit dengan radius dua — PDF hlm. 15

- [03_Dataset_dan_Fitur.ipynb](../03_Dataset_dan_Fitur.ipynb), **sel 8-9** — calculate_morgan [Inti] — ID judul `0d539d68`.
- [03_Dataset_dan_Fitur.ipynb](../03_Dataset_dan_Fitur.ipynb), **sel 26-27** — Lihat satu molekul yang memang ada dalam data [Inti] — ID judul `061d433d`.

**Target:** Cocokkan radius, panjang fingerprint, chirality, dan pola bit contoh; bit tidak langsung menyatakan satu label aroma.

### Delapan deskriptor yang ditambahkan — PDF hlm. 16

- [03_Dataset_dan_Fitur.ipynb](../03_Dataset_dan_Fitur.ipynb), **sel 10-11** — calculate [Inti] — ID judul `552ffc24`.
- [03_Dataset_dan_Fitur.ipynb](../03_Dataset_dan_Fitur.ipynb), **sel 14-15** — features [Inti] — ID judul `6e50289a`.
- [03_Dataset_dan_Fitur.ipynb](../03_Dataset_dan_Fitur.ipynb), **sel 22-23** — encode_frozen_records [Inti] — ID judul `4a4a84b3`.

**Target:** Cocokkan urutan delapan deskriptor dan penggabungannya dengan Morgan, sehingga A/C memiliki 2.048 dan B/D 2.056 fitur.

**Latihan sidang:** gunakan sel pada subbagian yang sesuai untuk menunjukkan bukti jawaban; pertanyaan konseptual tetap memerlukan penjelasan laporan dan sumber akademis.

## 5. Kelompok, split, fold, dan seed

Halaman PDF **19-22**.

### Mengapa tidak cukup mengacak semua baris? — PDF hlm. 19

- [04_Grup_Split_dan_Fold.ipynb](../04_Grup_Split_dan_Fold.ipynb), **sel 4-5** — Bedakan pembentukan historis dengan pemakaian saat ini [Inti] — ID judul `eddbd621`.
- [04_Grup_Split_dan_Fold.ipynb](../04_Grup_Split_dan_Fold.ipynb), **sel 6-7** — structure_feature_groups [Inti] — ID judul `2748b344`.
- [04_Grup_Split_dan_Fold.ipynb](../04_Grup_Split_dan_Fold.ipynb), **sel 8-9** — outer_split [Inti] — ID judul `853483f8`.

**Target:** Bedakan pembentukan grup historis, aturan struktur/fingerprint, dan pemisahan grup pada outer split.

### Lima fold pada satu label dan satu seed — PDF hlm. 19

- [04_Grup_Split_dan_Fold.ipynb](../04_Grup_Split_dan_Fold.ipynb), **sel 12-13** — inner_folds [Inti] — ID judul `2bf8bef6`.
- [04_Grup_Split_dan_Fold.ipynb](../04_Grup_Split_dan_Fold.ipynb), **sel 19-20** — Contoh pembagian satu label [Inti] — ID judul `ac6131c9`.
- [06_Optuna_CV_dan_OOF.ipynb](../06_Optuna_CV_dan_OOF.ipynb), **sel 28-29** — `validation.cross_validate` — kode aktual [Inti] — ID judul `d1781212`.

**Target:** Ikuti inner_folds dan contoh satu label, lalu lihat bagian fitting/prediksi pada cross_validate.

### Lima seed bukan lima dataset baru — PDF hlm. 20

- [06_Optuna_CV_dan_OOF.ipynb](../06_Optuna_CV_dan_OOF.ipynb), **sel 4-5** — Baca kebijakan tuning [Inti] — ID judul `ca69d7db`.
- [06_Optuna_CV_dan_OOF.ipynb](../06_Optuna_CV_dan_OOF.ipynb), **sel 36-37** — `validation.repeated_grouped_cv` — kode aktual [Inti] — ID judul `6734cb85`.
- [07_Evaluasi_dan_Pemilihan.ipynb](../07_Evaluasi_dan_Pemilihan.ipynb), **sel 27-28** — Reproduksi pilihan dari CV tersimpan [Inti] — ID judul `8fcbd1e5`.

**Target:** Cocokkan daftar seed dan ringkasan CV tersimpan; bedakan pengulangan pembagian dengan lima dataset independen.

Pada repeated_grouped_cv, fokus pada pengulangan seed dan perataan AP; bagian threshold tambahan arsip tidak menjadi materi aktif.

**Latihan sidang:** gunakan sel pada subbagian yang sesuai untuk menunjukkan bukti jawaban; pertanyaan konseptual tetap memerlukan penjelasan laporan dan sumber akademis.

## 6. Cara model belajar dan bobot kelas

Halaman PDF **23-26**.

### 109 classifier tidak berarti 109 pohon — PDF hlm. 23

- [05_Model_dan_Bobot.ipynb](../05_Model_dan_Bobot.ipynb), **sel 9-10** — `training.make_model` — kode aktual [Inti] — ID judul `a0f9eb81`.
- [05_Model_dan_Bobot.ipynb](../05_Model_dan_Bobot.ipynb), **sel 19-20** — `training.fit_final_models` — kode aktual [Inti] — ID judul `c1ca634a`.
- [05_Model_dan_Bobot.ipynb](../05_Model_dan_Bobot.ipynb), **sel 21-22** — Periksa model final yang sudah ada [Inti] — ID judul `bb1c08ac`.

**Target:** Bedakan estimator per label, jumlah pohon setiap estimator, dan kumpulan model final.

### Pohon dan boosting, dengan contoh sederhana — PDF hlm. 23

- [05_Model_dan_Bobot.ipynb](../05_Model_dan_Bobot.ipynb), **sel 9-10** — `training.make_model` — kode aktual [Inti] — ID judul `a0f9eb81`.
- [05_Model_dan_Bobot.ipynb](../05_Model_dan_Bobot.ipynb), **sel 11-12** — Periksa delapan recipe aktual [Inti] — ID judul `0962d97e`.
- [05_Model_dan_Bobot.ipynb](../05_Model_dan_Bobot.ipynb), **sel 17-18** — `training.fit` — kode aktual [Inti] — ID judul `7a79f09b`.

**Target:** Hubungkan make_model, recipe, dan fit dengan algoritma XGBoost/LightGBM.

Notebook menampilkan pemanggilan pustaka, bukan implementasi internal pembentukan setiap pohon. Contoh pohon di materi adalah ilustrasi konsep.

### Mengapa bobot kelas dihitung pada bagian training saja? — PDF hlm. 24

- [05_Model_dan_Bobot.ipynb](../05_Model_dan_Bobot.ipynb), **sel 13-14** — `training.balanced_sample_weights` — kode aktual [Inti] — ID judul `b9e040ef`.
- [05_Model_dan_Bobot.ipynb](../05_Model_dan_Bobot.ipynb), **sel 15-16** — Buktikan rumus bobot pada label aktual [Inti] — ID judul `0908654c`.
- [05_Model_dan_Bobot.ipynb](../05_Model_dan_Bobot.ipynb), **sel 17-18** — `training.fit` — kode aktual [Inti] — ID judul `7a79f09b`.

**Target:** Cocokkan rumus bobot dengan label aktual dan bagian data yang diberikan ke fit; bedakan bobot fitting dari metrik evaluasi.

**Latihan sidang:** gunakan sel pada subbagian yang sesuai untuk menunjukkan bukti jawaban; pertanyaan konseptual tetap memerlukan penjelasan laporan dan sumber akademis.

## 7. Desain A-D, parameter, dan Optuna

Halaman PDF **27-31**.

### Baseline bukan berarti semua pengaturan identik — PDF hlm. 27

- [05_Model_dan_Bobot.ipynb](../05_Model_dan_Bobot.ipynb), **sel 9-10** — `training.make_model` — kode aktual [Inti] — ID judul `a0f9eb81`.
- [05_Model_dan_Bobot.ipynb](../05_Model_dan_Bobot.ipynb), **sel 11-12** — Periksa delapan recipe aktual [Inti] — ID judul `0962d97e`.
- [06_Optuna_CV_dan_OOF.ipynb](../06_Optuna_CV_dan_OOF.ipynb), **sel 4-5** — Baca kebijakan tuning [Inti] — ID judul `ca69d7db`.

**Target:** Periksa model default, delapan recipe, dan pengaturan baseline versus tuning pada protokol.

### Training, trial, study, dan objective — PDF hlm. 28

- [06_Optuna_CV_dan_OOF.ipynb](../06_Optuna_CV_dan_OOF.ipynb), **sel 8-9** — `tuning.suggest` — kode aktual [Inti] — ID judul `b93a3733`.
- [06_Optuna_CV_dan_OOF.ipynb](../06_Optuna_CV_dan_OOF.ipynb), **sel 16-17** — `tuning.initialize` — kode aktual [Inti] — ID judul `6b732a7b`.
- [06_Optuna_CV_dan_OOF.ipynb](../06_Optuna_CV_dan_OOF.ipynb), **sel 20-21** — `tuning.tune` — kode aktual [Inti] — ID judul `99189124`.
- [06_Optuna_CV_dan_OOF.ipynb](../06_Optuna_CV_dan_OOF.ipynb), **sel 28-29** — `validation.cross_validate` — kode aktual [Inti] — ID judul `d1781212`.

**Target:** Ikuti suggest, initialize, tune, dan pemanggilan cross_validate untuk mengerti satu trial dan nilai objektifnya.

### Mengapa delapan jam? — PDF hlm. 28

- [06_Optuna_CV_dan_OOF.ipynb](../06_Optuna_CV_dan_OOF.ipynb), **sel 4-5** — Baca kebijakan tuning [Inti] — ID judul `ca69d7db`.
- [06_Optuna_CV_dan_OOF.ipynb](../06_Optuna_CV_dan_OOF.ipynb), **sel 18-19** — `tuning.BudgetLimits` — kode aktual [Rujukan fungsi] — ID judul `4e8e6cb8`.
- [06_Optuna_CV_dan_OOF.ipynb](../06_Optuna_CV_dan_OOF.ipynb), **sel 22-23** — Baca hasil empat studi sebenarnya [Inti] — ID judul `6dbe3e00`.

**Target:** Cocokkan anggaran waktu, penjaga budget, serta hasil empat studi; bedakan batas operasional dari durasi optimal.

### Ruang pencarian yang benar-benar digunakan — PDF hlm. 29

- [06_Optuna_CV_dan_OOF.ipynb](../06_Optuna_CV_dan_OOF.ipynb), **sel 8-9** — `tuning.suggest` — kode aktual [Inti] — ID judul `b93a3733`.
- [05_Model_dan_Bobot.ipynb](../05_Model_dan_Bobot.ipynb), **sel 11-12** — Periksa delapan recipe aktual [Inti] — ID judul `0962d97e`.

**Target:** Baca batas parameter pada suggest lalu bandingkan dengan recipe aktual; rentang pencarian berbeda dari nilai terpilih.

### Hasil tuning asli dan batasnya — PDF hlm. 29

- [06_Optuna_CV_dan_OOF.ipynb](../06_Optuna_CV_dan_OOF.ipynb), **sel 22-23** — Baca hasil empat studi sebenarnya [Inti] — ID judul `6dbe3e00`.
- [06_Optuna_CV_dan_OOF.ipynb](../06_Optuna_CV_dan_OOF.ipynb), **sel 24-25** — Visualisasi perkembangan trial [Inti] — ID judul `105b4393`.
- [05_Model_dan_Bobot.ipynb](../05_Model_dan_Bobot.ipynb), **sel 11-12** — Periksa delapan recipe aktual [Inti] — ID judul `0962d97e`.

**Target:** Cocokkan trial selesai, nilai terbaik, grafik perkembangan, dan recipe yang akhirnya dipakai.

**Latihan sidang:** gunakan sel pada subbagian yang sesuai untuk menunjukkan bukti jawaban; pertanyaan konseptual tetap memerlukan penjelasan laporan dan sumber akademis.

## 8. Dari skor hingga hasil evaluasi

Halaman PDF **32-39**.

### Dua pertanyaan berbeda dari keluaran model — PDF hlm. 32

- [07_Evaluasi_dan_Pemilihan.ipynb](../07_Evaluasi_dan_Pemilihan.ipynb), **sel 8-9** — `metrics.binary_metrics` — kode aktual [Inti] — ID judul `c65c6cf5`.
- [06_Optuna_CV_dan_OOF.ipynb](../06_Optuna_CV_dan_OOF.ipynb), **sel 32-33** — `validation.prediction_diagnostics` — kode aktual [Inti] — ID judul `8b76d398`.
- [08_Prediksi_Molekul.ipynb](../08_Prediksi_Molekul.ipynb), **sel 16-17** — Lihat keputusan positif [Inti] — ID judul `02f47a33`.

**Target:** Pisahkan penilaian ranking skor dari keputusan threshold 0,5 dan daftar label positif.

### Satu label, satu fold: contoh lengkap — PDF hlm. 32

- [07_Evaluasi_dan_Pemilihan.ipynb](../07_Evaluasi_dan_Pemilihan.ipynb), **sel 8-9** — `metrics.binary_metrics` — kode aktual [Inti] — ID judul `c65c6cf5`.
- [06_Optuna_CV_dan_OOF.ipynb](../06_Optuna_CV_dan_OOF.ipynb), **sel 32-33** — `validation.prediction_diagnostics` — kode aktual [Inti] — ID judul `8b76d398`.
- [07_Evaluasi_dan_Pemilihan.ipynb](../07_Evaluasi_dan_Pemilihan.ipynb), **sel 14-15** — Hitung ulang metrik delapan kandidat [Inti] — ID judul `9477b0c9`.

**Target:** Hubungkan truth, probabilities, dan decisions dengan confusion counts, metrik per label, serta macro F1.

### Bagaimana AP dihitung dari urutan tadi? — PDF hlm. 33

- [07_Evaluasi_dan_Pemilihan.ipynb](../07_Evaluasi_dan_Pemilihan.ipynb), **sel 8-9** — `metrics.binary_metrics` — kode aktual [Inti] — ID judul `c65c6cf5`.

**Target:** Cari average_precision_score(y, p) dalam binary_metrics. Hitung contoh kecil di materi untuk memahami fungsi pustaka.

Notebook memanggil scikit-learn; contoh enam molekul dan penjumlahan manual AP tidak tersedia sebagai sel latihan khusus.

### Mengapa urutan tetap penting walaupun semua molekul diperiksa? — PDF hlm. 34

- [07_Evaluasi_dan_Pemilihan.ipynb](../07_Evaluasi_dan_Pemilihan.ipynb), **sel 8-9** — `metrics.binary_metrics` — kode aktual [Inti] — ID judul `c65c6cf5`.
- [07_Evaluasi_dan_Pemilihan.ipynb](../07_Evaluasi_dan_Pemilihan.ipynb), **sel 14-15** — Hitung ulang metrik delapan kandidat [Inti] — ID judul `9477b0c9`.

**Target:** Perhatikan bahwa AP memakai skor p, sedangkan precision/recall keputusan memakai d; urutan skor memengaruhi AP.

### Bagian mana yang dirata-ratakan pada penelitian sebenarnya? — PDF hlm. 34

- [06_Optuna_CV_dan_OOF.ipynb](../06_Optuna_CV_dan_OOF.ipynb), **sel 28-29** — `validation.cross_validate` — kode aktual [Inti] — ID judul `d1781212`.
- [07_Evaluasi_dan_Pemilihan.ipynb](../07_Evaluasi_dan_Pemilihan.ipynb), **sel 10-11** — `metrics.summarize` — kode aktual [Inti] — ID judul `3c21ff7b`.
- [06_Optuna_CV_dan_OOF.ipynb](../06_Optuna_CV_dan_OOF.ipynb), **sel 36-37** — `validation.repeated_grouped_cv` — kode aktual [Inti] — ID judul `6734cb85`.

**Target:** Ikuti rata-rata fold per label, rata-rata label, lalu rata-rata seed. Setiap metrik diringkas terpisah.

Fokus pada bagian mean-fold, summarize, dan mean seed; analisis threshold tambahan tidak menjadi materi aktif.

### Mengapa macro AP validasi menjadi dasar pemilihan? — PDF hlm. 35

- [07_Evaluasi_dan_Pemilihan.ipynb](../07_Evaluasi_dan_Pemilihan.ipynb), **sel 25-26** — `experiment.select_candidates` — kode aktual [Inti] — ID judul `a279b4c4`.
- [07_Evaluasi_dan_Pemilihan.ipynb](../07_Evaluasi_dan_Pemilihan.ipynb), **sel 27-28** — Reproduksi pilihan dari CV tersimpan [Inti] — ID judul `8fcbd1e5`.

**Target:** Temukan kriteria seleksi dan reproduksi pilihan dari ringkasan CV; alasan ilmiahnya dibaca bersama Bab II-III.

### Macro AP validasi dan macro AP test: rumus sama, peran berbeda — PDF hlm. 36

- [06_Optuna_CV_dan_OOF.ipynb](../06_Optuna_CV_dan_OOF.ipynb), **sel 28-29** — `validation.cross_validate` — kode aktual [Inti] — ID judul `d1781212`.
- [05_Model_dan_Bobot.ipynb](../05_Model_dan_Bobot.ipynb), **sel 19-20** — `training.fit_final_models` — kode aktual [Inti] — ID judul `c1ca634a`.
- [07_Evaluasi_dan_Pemilihan.ipynb](../07_Evaluasi_dan_Pemilihan.ipynb), **sel 29-30** — `experiment.evaluate_test` — kode aktual [Inti] — ID judul `13a758a1`.
- [07_Evaluasi_dan_Pemilihan.ipynb](../07_Evaluasi_dan_Pemilihan.ipynb), **sel 14-15** — Hitung ulang metrik delapan kandidat [Inti] — ID judul `9477b0c9`.

**Target:** Bedakan model/fold validasi, fitting akhir pada seluruh training, dan evaluasi test tanpa perataan ulang lima seed.

**Latihan sidang:** gunakan sel pada subbagian yang sesuai untuk menunjukkan bukti jawaban; pertanyaan konseptual tetap memerlukan penjelasan laporan dan sumber akademis.

## 9. Membaca hasil dan pembanding AP

Halaman PDF **40-44**.

### Delapan kandidat: angka asli hasil tersimpan — PDF hlm. 40

- [07_Evaluasi_dan_Pemilihan.ipynb](../07_Evaluasi_dan_Pemilihan.ipynb), **sel 4-5** — Baca delapan kandidat dan hasil utama [Inti] — ID judul `97c7a88f`.
- [07_Evaluasi_dan_Pemilihan.ipynb](../07_Evaluasi_dan_Pemilihan.ipynb), **sel 16-17** — Visualisasi AP validasi dan test [Inti] — ID judul `4334599d`.
- [07_Evaluasi_dan_Pemilihan.ipynb](../07_Evaluasi_dan_Pemilihan.ipynb), **sel 27-28** — Reproduksi pilihan dari CV tersimpan [Inti] — ID judul `8fcbd1e5`.

**Target:** Cocokkan tabel kandidat, grafik AP validasi/test, dan pilihan yang berasal dari CV, bukan skor test.

### AP 0,2 sekian: baik atau rendah dibanding apa? — PDF hlm. 41

- [07_Evaluasi_dan_Pemilihan.ipynb](../07_Evaluasi_dan_Pemilihan.ipynb), **sel 4-5** — Baca delapan kandidat dan hasil utama [Inti] — ID judul `97c7a88f`.
- [07_Evaluasi_dan_Pemilihan.ipynb](../07_Evaluasi_dan_Pemilihan.ipynb), **sel 14-15** — Hitung ulang metrik delapan kandidat [Inti] — ID judul `9477b0c9`.

**Target:** Gunakan skor asli sebagai konteks dan bedakan kualitas ranking dari persentase prediksi benar.

Pembanding AP konstan/acak bukan sel delapan notebook. Baca perhitungan pendamping pada output/baseline_ap_20261116/baseline_ap_analysis.json di workspace.

### Dua pembanding yang sering tertukar — PDF hlm. 41

Tidak ada sel notebook khusus untuk bagian ini.

**Target:** Bedakan AP skor konstan, prevalensi positif, dan ekspektasi peringkat acak.

Tidak ada sel notebook khusus pembanding ini. Latihan hitung ada di materi; bukti pendamping: output/baseline_ap_20261116/baseline_ap_analysis.json pada workspace.

### Label apa yang dihitung dan bagaimana membuatnya adil? — PDF hlm. 42

- [07_Evaluasi_dan_Pemilihan.ipynb](../07_Evaluasi_dan_Pemilihan.ipynb), **sel 10-11** — `metrics.summarize` — kode aktual [Inti] — ID judul `3c21ff7b`.
- [07_Evaluasi_dan_Pemilihan.ipynb](../07_Evaluasi_dan_Pemilihan.ipynb), **sel 12-13** — `metrics.compare` — kode aktual [Rujukan fungsi] — ID judul `22cb6958`.
- [07_Evaluasi_dan_Pemilihan.ipynb](../07_Evaluasi_dan_Pemilihan.ipynb), **sel 14-15** — Hitung ulang metrik delapan kandidat [Inti] — ID judul `9477b0c9`.
- [07_Evaluasi_dan_Pemilihan.ipynb](../07_Evaluasi_dan_Pemilihan.ipynb), **sel 35-36** — Baca delta dan cek kesamaan cakupan [Inti] — ID judul `c98174d3`.

**Target:** Periksa requested_labels dan valid_labels, kesamaan cakupan, serta delta yang dibandingkan.

Agregasi pembanding acak mengikuti perhitungan pendamping, bukan keluaran sel notebook baru.

### Selisih model, label langka, dan learning curve — PDF hlm. 42

- [07_Evaluasi_dan_Pemilihan.ipynb](../07_Evaluasi_dan_Pemilihan.ipynb), **sel 31-32** — `experiment.paired_cv` — kode aktual [Inti] — ID judul `b45d274a`.
- [07_Evaluasi_dan_Pemilihan.ipynb](../07_Evaluasi_dan_Pemilihan.ipynb), **sel 35-36** — Baca delta dan cek kesamaan cakupan [Inti] — ID judul `c98174d3`.
- [03_Dataset_dan_Fitur.ipynb](../03_Dataset_dan_Fitur.ipynb), **sel 28-29** — Sebaran dukungan label di training [Inti] — ID judul `b1e5f14b`.

**Target:** Hubungkan perbandingan berpasangan, delta, dan dukungan label dengan batas interpretasi.

Learning curve tidak mempunyai sel khusus pada delapan notebook. Baca hasil tersimpan Learning_Curve_Kampus/learning_curve_hasil/ dan skrip scripts/build_learning_curves.py pada laporan; tidak perlu menjalankan pelatihan diagnostik lagi.

**Latihan sidang:** gunakan sel pada subbagian yang sesuai untuk menunjukkan bukti jawaban; pertanyaan konseptual tetap memerlukan penjelasan laporan dan sumber akademis.

## 10. Dari model penelitian ke Essenza

Halaman PDF **45-48**.

### Alur prediksi yang benar-benar aktif — PDF hlm. 45

- [08_Prediksi_Molekul.ipynb](../08_Prediksi_Molekul.ipynb), **sel 4-5** — Temukan hasil utama dan kontrak model [Inti] — ID judul `97317541`.
- [08_Prediksi_Molekul.ipynb](../08_Prediksi_Molekul.ipynb), **sel 12-13** — `inference.predict` — kode aktual [Inti] — ID judul `23465d1b`.
- [08_Prediksi_Molekul.ipynb](../08_Prediksi_Molekul.ipynb), **sel 14-15** — Jalankan prediksi nyata [Inti] — ID judul `c55502f4`.

**Target:** Ikuti kontrak model, inference.predict, dan keluaran contoh tersimpan sebagai dasar jalur prediksi Python.

API Android berada di repo Essenza_Frontend: feature_api/app.py dan native_model.py. USB/ADB reverse tidak diimplementasikan oleh notebook 08.

### Apa yang dibuktikan pengujian aplikasi? — PDF hlm. 46

- [08_Prediksi_Molekul.ipynb](../08_Prediksi_Molekul.ipynb), **sel 4-5** — Temukan hasil utama dan kontrak model [Inti] — ID judul `97317541`.
- [08_Prediksi_Molekul.ipynb](../08_Prediksi_Molekul.ipynb), **sel 18-19** — Periksa input di luar kontrak [Inti] — ID judul `058b9e36`.

**Target:** Baca kontrak fitur/model serta contoh penolakan multifragmen, lalu pisahkan dari bukti pengujian API/Android.

Uji kesetaraan 34 masukan dan uji perangkat tidak berada pada sel notebook. Buka docs/MIGRATION_FULL_LOCAL_20261107.md di frontend aktif.

### Contoh penjelasan demo yang aman — PDF hlm. 46

- [08_Prediksi_Molekul.ipynb](../08_Prediksi_Molekul.ipynb), **sel 14-15** — Jalankan prediksi nyata [Inti] — ID judul `c55502f4`.
- [08_Prediksi_Molekul.ipynb](../08_Prediksi_Molekul.ipynb), **sel 16-17** — Lihat keputusan positif [Inti] — ID judul `02f47a33`.
- [08_Prediksi_Molekul.ipynb](../08_Prediksi_Molekul.ipynb), **sel 22** — Bekal sidang [Inti] — ID judul `4e7d6218`.

**Target:** Cocokkan skor, threshold, label positif, dan batas klaim; gunakan output tersimpan untuk belajar.

Menjalankan sel prediksi adalah inferensi model tersimpan, bukan training. Pada pekerjaan penandaan ini tidak ada sel yang dijalankan.

**Latihan sidang:** gunakan sel pada subbagian yang sesuai untuk menunjukkan bukti jawaban; pertanyaan konseptual tetap memerlukan penjelasan laporan dan sumber akademis.

## 11. Menyusun kesimpulan yang bisa dipertahankan

Halaman PDF **49-52**.

### Tiga tingkat pernyataan — PDF hlm. 49

- [07_Evaluasi_dan_Pemilihan.ipynb](../07_Evaluasi_dan_Pemilihan.ipynb), **sel 27-28** — Reproduksi pilihan dari CV tersimpan [Inti] — ID judul `8fcbd1e5`.
- [07_Evaluasi_dan_Pemilihan.ipynb](../07_Evaluasi_dan_Pemilihan.ipynb), **sel 35-36** — Baca delta dan cek kesamaan cakupan [Inti] — ID judul `c98174d3`.
- [07_Evaluasi_dan_Pemilihan.ipynb](../07_Evaluasi_dan_Pemilihan.ipynb), **sel 45** — Bekal sidang [Inti] — ID judul `552a4b2a`.

**Target:** Susun pernyataan hasil dari pilihan CV dan delta; bedakan interpretasi dengan klaim yang belum diuji.

### Ancaman validitas dan konsekuensinya — PDF hlm. 50

- [02_Preprocessing_dan_Audit_Label.ipynb](../02_Preprocessing_dan_Audit_Label.ipynb), **sel 39** — Kesimpulan dan pertanyaan sidang [Inti] — ID judul `0c23eef5`.
- [04_Grup_Split_dan_Fold.ipynb](../04_Grup_Split_dan_Fold.ipynb), **sel 22** — Batas kesimpulan [Inti] — ID judul `d3132077`.
- [08_Prediksi_Molekul.ipynb](../08_Prediksi_Molekul.ipynb), **sel 22** — Bekal sidang [Inti] — ID judul `4e7d6218`.

**Target:** Hubungkan anotasi, batas pemisahan kelompok, dan makna skor dengan keterbatasan Bab IV-V.

Riwayat akses test dan validasi non-nested dibaca dari laporan/protokol; bukan sesuatu yang terbukti selesai hanya dengan menjalankan notebook.

### Pola jawaban saat ditanya kelemahan — PDF hlm. 50

- [04_Grup_Split_dan_Fold.ipynb](../04_Grup_Split_dan_Fold.ipynb), **sel 22** — Batas kesimpulan [Inti] — ID judul `d3132077`.
- [07_Evaluasi_dan_Pemilihan.ipynb](../07_Evaluasi_dan_Pemilihan.ipynb), **sel 45** — Bekal sidang [Inti] — ID judul `552a4b2a`.

**Target:** Latih urutan keputusan, alasan, bukti, dan batas; notebook menjadi lokasi bukti, bukan pengganti argumentasi.

**Latihan sidang:** gunakan sel pada subbagian yang sesuai untuk menunjukkan bukti jawaban; pertanyaan konseptual tetap memerlukan penjelasan laporan dan sumber akademis.

## 12. Latihan menjelaskan penelitian dari awal sampai akhir

Halaman PDF **53-55**.

### Versi penjelasan sekitar tiga menit — PDF hlm. 53

- [02_Preprocessing_dan_Audit_Label.ipynb](../02_Preprocessing_dan_Audit_Label.ipynb), **sel 24-25** — Buktikan asal angka 109 [Inti] — ID judul `a1e11fb1`.
- [03_Dataset_dan_Fitur.ipynb](../03_Dataset_dan_Fitur.ipynb), **sel 26-27** — Lihat satu molekul yang memang ada dalam data [Inti] — ID judul `061d433d`.
- [07_Evaluasi_dan_Pemilihan.ipynb](../07_Evaluasi_dan_Pemilihan.ipynb), **sel 27-28** — Reproduksi pilihan dari CV tersimpan [Inti] — ID judul `8fcbd1e5`.
- [08_Prediksi_Molekul.ipynb](../08_Prediksi_Molekul.ipynb), **sel 16-17** — Lihat keputusan positif [Inti] — ID judul `02f47a33`.

**Target:** Sesudah latihan lisan, cocokkan angka label, bentuk fitur, pilihan kandidat, dan contoh keluaran.

### Latihan hitung yang perlu bisa dikerjakan — PDF hlm. 54

- [05_Model_dan_Bobot.ipynb](../05_Model_dan_Bobot.ipynb), **sel 15-16** — Buktikan rumus bobot pada label aktual [Inti] — ID judul `0908654c`.
- [07_Evaluasi_dan_Pemilihan.ipynb](../07_Evaluasi_dan_Pemilihan.ipynb), **sel 8-9** — `metrics.binary_metrics` — kode aktual [Inti] — ID judul `c65c6cf5`.
- [07_Evaluasi_dan_Pemilihan.ipynb](../07_Evaluasi_dan_Pemilihan.ipynb), **sel 10-11** — `metrics.summarize` — kode aktual [Inti] — ID judul `3c21ff7b`.
- [06_Optuna_CV_dan_OOF.ipynb](../06_Optuna_CV_dan_OOF.ipynb), **sel 28-29** — `validation.cross_validate` — kode aktual [Inti] — ID judul `d1781212`.

**Target:** Hitung bobot, keputusan, AP, macro dan mean fold/seed di kertas, lalu hubungkan ke fungsi terkait.

Contoh kecil AP dan baseline adalah ilustrasi materi; tidak semuanya mempunyai sel latihan mandiri.

### Pertanyaan lanjutan yang menghubungkan beberapa fase — PDF hlm. 54

- [02_Preprocessing_dan_Audit_Label.ipynb](../02_Preprocessing_dan_Audit_Label.ipynb), **sel 24-25** — Buktikan asal angka 109 [Inti] — ID judul `a1e11fb1`.
- [07_Evaluasi_dan_Pemilihan.ipynb](../07_Evaluasi_dan_Pemilihan.ipynb), **sel 27-28** — Reproduksi pilihan dari CV tersimpan [Inti] — ID judul `8fcbd1e5`.
- [07_Evaluasi_dan_Pemilihan.ipynb](../07_Evaluasi_dan_Pemilihan.ipynb), **sel 35-36** — Baca delta dan cek kesamaan cakupan [Inti] — ID judul `c98174d3`.

**Target:** Hubungkan dukungan label, kriteria seleksi, serta perubahan metrik tanpa mengubah eksperimen.

### Daftar pemeriksaan sebelum sidang — PDF hlm. 55

- [07_Evaluasi_dan_Pemilihan.ipynb](../07_Evaluasi_dan_Pemilihan.ipynb), **sel 4-5** — Baca delapan kandidat dan hasil utama [Inti] — ID judul `97c7a88f`.
- [07_Evaluasi_dan_Pemilihan.ipynb](../07_Evaluasi_dan_Pemilihan.ipynb), **sel 27-28** — Reproduksi pilihan dari CV tersimpan [Inti] — ID judul `8fcbd1e5`.
- [08_Prediksi_Molekul.ipynb](../08_Prediksi_Molekul.ipynb), **sel 4-5** — Temukan hasil utama dan kontrak model [Inti] — ID judul `97317541`.

**Target:** Siapkan tabel asli, pilihan model, dan kontrak inferensi. Cukup buka output notebook tersimpan.

Untuk demo Android, ikuti docs/LOCAL_DEVELOPMENT.md pada frontend aktif, bukan sel notebook.

## Lampiran A. Parameter, istilah, dan peta bukti

Halaman PDF **56-58**.

### Recipe tuning terbaik yang benar-benar dipakai — PDF hlm. 56

- [05_Model_dan_Bobot.ipynb](../05_Model_dan_Bobot.ipynb), **sel 11-12** — Periksa delapan recipe aktual [Inti] — ID judul `0962d97e`.
- [06_Optuna_CV_dan_OOF.ipynb](../06_Optuna_CV_dan_OOF.ipynb), **sel 8-9** — `tuning.suggest` — kode aktual [Inti] — ID judul `b93a3733`.
- [06_Optuna_CV_dan_OOF.ipynb](../06_Optuna_CV_dan_OOF.ipynb), **sel 22-23** — Baca hasil empat studi sebenarnya [Inti] — ID judul `6dbe3e00`.

**Target:** Cocokkan parameter hasil tuning dengan ruang pencarian dan hasil empat studi.

### Istilah yang sering tertukar — PDF hlm. 57

- [03_Dataset_dan_Fitur.ipynb](../03_Dataset_dan_Fitur.ipynb), **sel 26-27** — Lihat satu molekul yang memang ada dalam data [Inti] — ID judul `061d433d`.
- [04_Grup_Split_dan_Fold.ipynb](../04_Grup_Split_dan_Fold.ipynb), **sel 19-20** — Contoh pembagian satu label [Inti] — ID judul `ac6131c9`.
- [05_Model_dan_Bobot.ipynb](../05_Model_dan_Bobot.ipynb), **sel 21-22** — Periksa model final yang sudah ada [Inti] — ID judul `bb1c08ac`.
- [07_Evaluasi_dan_Pemilihan.ipynb](../07_Evaluasi_dan_Pemilihan.ipynb), **sel 10-11** — `metrics.summarize` — kode aktual [Inti] — ID judul `3c21ff7b`.

**Target:** Bedakan contoh molekul/fitur/target, satu fold, kumpulan classifier final, dan macro averaging.

### Peta belajar dan bukti lokal — PDF hlm. 57

Tidak ada sel notebook khusus untuk bagian ini.

**Target:** Gunakan nama notebook lengkap pada awal fase dan judul sel pada setiap penanda untuk menemukan kode yang sesuai.

Peta lengkap beserta ID sel tersedia pada 01_Materi/Peta_Notebook.md; penomoran mengacu ke notebook yang diperiksa 17 November 2026.

### Versi lingkungan yang tercatat — PDF hlm. 58

- [05_Model_dan_Bobot.ipynb](../05_Model_dan_Bobot.ipynb), **sel 2-3** — Persiapan: pastikan sumber berasal dari KODE_ML [Rujukan fungsi] — ID judul `b13237c9`.
- [07_Evaluasi_dan_Pemilihan.ipynb](../07_Evaluasi_dan_Pemilihan.ipynb), **sel 54-55** — runtime.environment [Rujukan fungsi] — ID judul `72e8b38c`.

**Target:** Bedakan persiapan kernel dari pemeriksaan versi runtime; cocokkan versi protokol pada tabel materi.

Tidak perlu memasang atau memperbarui paket untuk membaca output yang sudah tersimpan.

## Lampiran B. Dasar akademis dan batas dukungannya

Halaman PDF **59-63**.

# Peta Sumber dan Batas Pemeriksaan

Sumber aktif diperiksa pada **17 November 2026**. Nama bab/subbab digunakan sebagai locator, bukan nomor halaman PDF lama. Sumber asli dipertahankan. Referensi di sini menjadi dasar audit, bank pertanyaan, dan catatan pembicara.

## Sumber laporan

| Kode | Sumber | Cakupan |
|---|---|---|
| L1 | [Bab I](<C:/Users/ACER/Documents/Marvel/Skripsi/Laporan Skripsi/2521_skripsi_Marvel_Kevin_Nathanael/src/2.Isi/Bab1.tex>) | Masalah, tujuan, gap, batasan |
| L2 | [Bab II](<C:/Users/ACER/Documents/Marvel/Skripsi/Laporan Skripsi/2521_skripsi_Marvel_Kevin_Nathanael/src/2.Isi/Bab2.tex>) | Studi terdahulu, teori fitur, model, metrik |
| L3 | [Bab III](<C:/Users/ACER/Documents/Marvel/Skripsi/Laporan Skripsi/2521_skripsi_Marvel_Kevin_Nathanael/src/2.Isi/Bab3.tex>) | Metode, split, tuning, pemilihan, implementasi |
| L4 | [Bab IV](<C:/Users/ACER/Documents/Marvel/Skripsi/Laporan Skripsi/2521_skripsi_Marvel_Kevin_Nathanael/src/2.Isi/Bab4.tex>) | Kurasi, tabel hasil, learning curve, komparasi, pengujian, keterbatasan |
| L5 | [Bab V](<C:/Users/ACER/Documents/Marvel/Skripsi/Laporan Skripsi/2521_skripsi_Marvel_Kevin_Nathanael/src/2.Isi/Bab5.tex>) | Simpulan, kontribusi, saran |
| L6 | [Lampiran rincian evaluasi](<C:/Users/ACER/Documents/Marvel/Skripsi/Laporan Skripsi/2521_skripsi_Marvel_Kevin_Nathanael/src/3.Akhir/rincian_evaluasi.tex>) | AP tiap seed dan seluruh label |
| L7 | [Bibliografi aktif](<C:/Users/ACER/Documents/Marvel/Skripsi/Laporan Skripsi/2521_skripsi_Marvel_Kevin_Nathanael/pustaka.bib>) | Metadata 33 referensi aktif |
| L8 | [Pengaturan dokumen](<C:/Users/ACER/Documents/Marvel/Skripsi/Laporan Skripsi/2521_skripsi_Marvel_Kevin_Nathanael/settings.tex>) | Judul, identitas, pembimbing |
| L9 | [Lampiran dan formulir AI](<C:/Users/ACER/Documents/Marvel/Skripsi/Laporan Skripsi/2521_skripsi_Marvel_Kevin_Nathanael/src/3.Akhir/lampiran.tex>) | Kelengkapan administratif dan sumber lampiran |

## Kode dan artefak penelitian

| Kode | Sumber | Cakupan |
|---|---|---|
| K1 | [Dataset beku](<C:/Users/ACER/Documents/Marvel/Skripsi/Project Skripsi/Perfume-MultiLabel-Classifier/data/builds/perfume-five-grouped-v2>) | audit.json, records.csv, groups.csv, label_selection.csv, train/test, dan splits |
| K2 | [Fitur v7](<C:/Users/ACER/Documents/Marvel/Skripsi/Project Skripsi/Perfume-MultiLabel-Classifier/data/builds/perfume-m2048-d8-v7/features.npz>) | Morgan 2.048 dan delapan deskriptor aktual |
| K3 | [Hasil delapan kandidat](<C:/Users/ACER/Documents/Marvel/Skripsi/Project Skripsi/Perfume-MultiLabel-Classifier/KODE_ML/04_Hasil>) | comparison_all.csv, selection_frozen.json, test_predictions dan test_per_label |
| K4 | [Validasi dan split](<C:/Users/ACER/Documents/Marvel/Skripsi/Project Skripsi/Perfume-MultiLabel-Classifier/KODE_ML/03_Kode/validation.py>) | Rata-rata per fold/label/seed, OOF historis, dan pembagian |
| K5 | [Pelatihan](<C:/Users/ACER/Documents/Marvel/Skripsi/Project Skripsi/Perfume-MultiLabel-Classifier/KODE_ML/03_Kode/training.py>) | Model biner, parameter tetap, bobot fold-local |
| K6 | [Konfigurasi eksperimen](<C:/Users/ACER/Documents/Marvel/Skripsi/Project Skripsi/Perfume-MultiLabel-Classifier/KODE_ML/03_Kode/config/experiment.json>) | Search space, anggaran, sampler, seeds, seleksi |
| K7 | [Implementasi metrik](<C:/Users/ACER/Documents/Marvel/Skripsi/Project Skripsi/Perfume-MultiLabel-Classifier/KODE_ML/03_Kode/metrics.py>) | AP dari skor, eligibility, dan macro averaging |

Folder KODE_ML/04_Hasil berisi artefak hasil yang dibaca, sedangkan `KODE_ML/03_Kode/results.py` menjelaskan pemetaan ke run utama. Beberapa nama file/kolom menggunakan `auprc` untuk hasil `average_precision_score`; makna metrik pada materi mengikuti implementasinya sebagai AP.

## Sumber titik learning curve

[Ringkasan diagnostik asli](<C:/Users/ACER/Documents/ChatGPT/Project Skripsi/Learning_Curve_Kampus/learning_curve_hasil/learning_curve_hasil/learning_curve_summary.json>) menyediakan titik yang digunakan grafik laporan. Grafik slide memakai titik aktual dari sumber ini. Endpoint delapan kandidat dicocokkan dengan AP validasi seed 42. Grafik merupakan diagnostik tersimpan, bukan training baru.

## Bukti aplikasi

| Kode | Sumber | Cakupan |
|---|---|---|
| A1 | [Petunjuk repo dan arsitektur lokal](<C:/Users/ACER/Documents/Marvel/Skripsi/Project Skripsi/Essenza_Frontend/AGENTS.md>) | Model aktif, lokasi inferensi, kontrak fitur dan label |
| A2 | [Dokumen migrasi lokal](<C:/Users/ACER/Documents/Marvel/Skripsi/Project Skripsi/Essenza_Frontend/docs/MIGRATION_FULL_LOCAL_20261107.md>) | Lokasi bukti tes otomatis, parity, dan contoh Android |
| A3 | [Bukti parity tersimpan](<C:/Users/ACER/Documents/ChatGPT/Project Skripsi/output/full_local_20261106/native-parity.json>) | 34 input, kesamaan fitur/skor/keputusan terhadap model sumber |

## Sumber eksternal yang dipakai

- [Suh, Hong, dan Park (2025)](https://www.nature.com/articles/s42004-025-01651-7): konteks data, representasi terpisah, dan ringkasan hasil test. Penggunaan hanya sebagai komparasi kontekstual sesuai batas Bab II/IV.
- [scikit-learn 1.6.1 — average_precision_score](https://scikit-learn.org/1.6/modules/generated/sklearn.metrics.average_precision_score.html): definisi AP dan perbedaannya dari interpolasi trapesium.
- [Optuna 4.5.0 — TPESampler](https://optuna.readthedocs.io/en/v4.5.0/reference/samplers/generated/optuna.samplers.TPESampler.html): makna startup random dan parameter sampler.
- Referensi algoritma, representasi molekul, kebocoran/seleksi, serta implementasi lain mengikuti entri aktif dan penggunaannya pada Bab II/III. Audit ini tidak menyatakan seluruh isi semua artikel telah diperiksa ulang melalui full text.

## Pemeriksaan yang benar-benar dilakukan

- Membaca sumber Bab I–V, abstrak, pengaturan judul/identitas, bibliografi, diagram LaTeX aktif, struktur lampiran, dan formulir AI yang relevan.
- Merekonstruksi **56 nilai ringkasan metrik**: tujuh metrik untuk masing-masing dari delapan kandidat, langsung dari truth, scores, dan decisions tersimpan tanpa memanggil helper metrik proyek. Untuk AP/AUROC digunakan implementasi resmi scikit-learn.
- Memeriksa ulang mean/SD lima seed delapan kandidat dari ringkasan per seed, serta **AP 218 baris lampiran** dalam toleransi lima desimal. Mean CV ini bukan rekonstruksi ulang seluruh fitting atau seluruh fold dari awal.
- Mencocokkan jumlah sumber, seleksi 184/109, bentuk matriks, overlap grup dan Morgan identik antarpartisi, serta konflik fitur gabungan identik terhadap target.
- Memeriksa grafik kurasi, distribusi label, budget, AP kandidat, kontras AP/F1, dua learning curve, dan dua screenshot aktif secara visual. Grafik lama nonaktif ditandai.
- Membaca kode fitur, pelatihan, metrik, validasi, konfigurasi, dokumentasi frontend, dan bukti parity tersimpan. Pengujian HP/API tidak dijalankan ulang pada pekerjaan ini.
- Memeriksa struktur kunci sitasi terhadap bibliografi. Ini berbeda dari audit kebenaran semua klaim di seluruh literatur.

## Hal yang tidak dapat disimpulkan dari pemeriksaan ini

Tidak ada fitting, tuning, perubahan split, penilaian sensori, pengujian pengguna, klaim signifikansi baru, atau evaluasi test baru. Tidak ada audit ulang penuh seluruh tabel mentah eksternal, semua rekaman percakapan AI, seluruh skenario aplikasi, atau layout PDF laporan terkini. Compiler LaTeX tidak ditemukan pada PATH, sehingga naskah sumber menjadi acuan isi mutakhir. PPTX diperiksa melalui render slide dan struktur berkas, bukan dianggap telah diuji pada semua versi PowerPoint.

Jejak perhitungan, hash sumber, dan angka presisi penuh tersimpan dalam folder build paket kerja. Berkas ini merupakan catatan reproduksi audit, bukan bukti pengujian eksperimen baru.

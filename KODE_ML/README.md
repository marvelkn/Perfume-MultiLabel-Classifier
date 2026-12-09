# Mulai dari PDF ini

**Buka [PANDUAN_BELAJAR_DARI_NOL_REVISI_SIDANG.pdf](PANDUAN_BELAJAR_DARI_NOL_REVISI_SIDANG.pdf), lalu ikuti urutan belajar di dalamnya.**
Versi bahasa sederhana untuk latihan sidang berisi **63 halaman**, 11 fase penelitian, simulasi penjelasan, **106 latihan tanya jawab sidang**, contoh hitung, dan **34 referensi**. Ada petunjuk notebook di seluruh 15 bagian utama dan **49 subbagian**, berisi judul, rentang sel, dan target belajar. Penjelasan dan contoh jawaban memakai bahasa yang lebih mudah diucapkan saat sidang.

**Cara mengikuti:** baca bagian materi, buka notebook yang ditandai, cari judul dengan Ctrl+F, lalu baca source/output tersimpan. NB01-NB08 adalah singkatan nama notebook lengkap yang dicetak pada awal fase. Nomor sel dihitung mulai 1 termasuk sel Markdown dan kode; bukan nomor eksekusi `In [ ]`.

| Tahap | Halaman PDF | Notebook / bukti pendamping |
|---|---|---|
| Cara memakai panduan ini | 3 | Konsep / sumber pendamping |
| 1. Masalah, tujuan, dan posisi penelitian | 4-6 | Konsep / sumber pendamping |
| 2. Sumber data dan cleaning | 7-9 | NB01; NB02 |
| 3. Kamus, pemetaan, dan 109 label | 10-12 | NB02; NB04 |
| 4. Struktur molekul menjadi fitur | 13-15 | NB01; NB03 |
| 5. Kelompok, split, fold, dan seed | 16-18 | NB04; NB06; NB07 |
| 6. Cara model belajar dan bobot kelas | 19-21 | NB05 |
| 7. Desain A-D, parameter, dan Optuna | 22-25 | NB05; NB06 |
| 8. Dari skor hingga hasil evaluasi | 26-33 | NB05; NB06; NB07; NB08 |
| 9. Membaca hasil dan pembanding AP | 34-38 | NB03; NB07 |
| 10. Dari model penelitian ke Essenza | 39-41 | NB08 |
| 11. Menyusun kesimpulan yang bisa dipertahankan | 42-44 | NB02; NB04; NB07; NB08 |
| 12. Latihan menjelaskan penelitian dari awal sampai akhir | 45-47 | NB02; NB03; NB05; NB06; NB07; NB08 |
| Lampiran A. Parameter, istilah, dan peta bukti | 48-50 | NB03; NB04; NB05; NB06; NB07 |
| Lampiran B. Dasar akademis dan batas dukungannya | 51-55 | Konsep / sumber pendamping |

**Cakupan aktif:** threshold tetap **0,5**. Nama notebook arsip tetap; analisis threshold tambahan tidak diajarkan kembali. Gerbang eksperimen tetap mati.

**Bagian tanpa sel khusus:** pembanding AP menggunakan perhitungan pendamping tersimpan; learning curve menggunakan hasil diagnostik tersimpan; API/Android menggunakan kode dan dokumen frontend aktif. Petunjuk pada tiap bagian membedakan bukti tersebut dari isi notebook.

**Peta rinci:** [01_Materi/Peta_Notebook.md](01_Materi/Peta_Notebook.md) memuat nama notebook, judul bagian, rentang dan ID sel, halaman PDF, serta target pemahaman.

**Mau langsung ke bagian kode tertentu?** Lihat [Peta_Notebook.md](01_Materi/Peta_Notebook.md).


Untuk belajar dari output tersimpan, ikuti **Prioritas membaca** di awal setiap notebook dan bagian bertanda **Inti**. Jika akan menjalankan sel, baca **Persiapan** lebih dulu. Bagian campuran menjelaskan temuan yang tetap inti serta rincian yang cukup dirujuk.





**Latihan inti:** bobot kelas, keputusan threshold, TP/FP/FN/TN, precision/recall/F1, AP, macro AP, dan mean fold/seed. **Pendalaman hitung:** akar SD serta enumerasi banyak pasangan AUROC. Makna SD/AUROC tetap perlu dipahami; lima seed bukan lima dataset independen dan SD bukan interval kepercayaan.





## Isi folder





| Folder | Kapan diperlukan |


|---|---|


| [01_Materi](01_Materi/README.md) | Peta bagian notebook yang dirujuk PDF |


| [02_Data](02_Data/README.md) | Melihat data mentah, bersih, dan siap training |


| [03_Kode](03_Kode/README.md) | Implementasi aktif yang ditampilkan notebook |


| [04_Hasil](04_Hasil/README.md) | Memeriksa angka asli, parameter, dan hasil audit |


| [05_Referensi](05_Referensi/README.md) | Paper, snapshot laporan, dan arsip dokumentasi lama |


| [06_Audit_Label](06_Audit_Label/README.md) | Menelusuri pemetaan istilah aroma |





`belajar.py`, `audit_labels.py`, dan `asal_kohor.py` adalah helper yang dipakai notebook; jangan dihapus. Folder fisik source adalah **03_Kode**, sedangkan nama import tetap **research** melalui penghubung di root backend.





## Saat perlu menjalankan notebook





Gunakan kernel `.venv` penelitian proyek. Versi ML mengikuti `requirements_research.txt` di root backend. `requirements_belajar.txt` hanya berisi alat notebook. Bila alat tersebut belum terpasang, ikuti file requirements itu pada pekerjaan setup tersendiri.





Notebook boleh dibuka sendiri dengan kernel baru. **Run All bukan training penelitian secara default**: ada pembacaan hasil, audit, perhitungan fitur/metrik, serta inferensi model tersimpan. Pada notebook 07, biarkan **JALANKAN_EKSPERIMEN_BARU = False**. Tidak perlu training ulang untuk belajar.





## Pegangan hasil dan sumber





Hasil utama dikunci: lima sumber, 6.686 molekul, 109 label, Morgan 2.048 bit + delapan deskriptor untuk B/D. **LightGBM D dipilih dari mean macro AP validasi 0,299731; AP test 0,310531.** Angka AP bukan accuracy. Target nol berarti anotasi tidak tercatat; hasil eksploratori karena test pernah diakses dan CV bukan nested CV.





Laporan utama berada di `C:\Users\ACER\Documents\Marvel\Skripsi\Laporan Skripsi\2521_skripsi_Marvel_Kevin_Nathanael`; `SKRIPSI.tex` menyertakan Bab1-Bab5. **05_Referensi/Laporan adalah snapshot lama**, bukan naskah aktif. Rujukan implementasi terbaru mengikuti laporan utama dan dokumentasi aplikasi lokal; snapshot tersebut tidak menjadi acuan arsitektur aktif.





**Arsitektur aplikasi per 7 November 2026:** Android mengirim SMILES ke komputer melalui USB; RDKit menghitung 2.056 fitur dan **109 model LightGBM D asli (joblib)** menjalankan inferensi pada komputer yang sama. Android menerima skor, menampilkan label, dan menyimpan Riwayat/Koleksi. Prediksi baru tetap memerlukan komputer, tetapi tidak membutuhkan hosting/internet setelah setup lokal selesai. Notebook 08 memperlihatkan inferensi Python; pengujian Android harus dibaca dari bukti aplikasi. Gunakan [panduan aplikasi lokal](../../Essenza_Frontend/docs/LOCAL_DEVELOPMENT.md) untuk implementasi terbaru. Dokumen audit lama adalah bukti bertanggal, bukan spesifikasi runtime saat ini. Pengujian teknis belum membuktikan validitas sensori, manfaat pengguna, atau kesiapan produksi.





Panduan masuk lama yang tumpang tindih sudah digabung ke PDF ini. Bukti audit dan materi lama yang masih berguna disimpan di **05_Referensi**, terpisah dari jalur belajar aktif. [Catatan penataan](05_Referensi/Arsip_Penataan_20261103/README.md) mencatat apa yang dipindah/dihapus. Penataan 3 November tersebut tidak mengubah kode, notebook, data, hasil eksperimen, atau model. Revisi 6 November hanya menambahkan prioritas baca pada narasi notebook; sel kode dan output tersimpannya tetap sama.





Pembaruan arsitektur 7 November ini hanya mengoreksi narasi implementasi. Sel kode dan output notebook, data, model, angka eksperimen, serta protokol tetap dipertahankan.



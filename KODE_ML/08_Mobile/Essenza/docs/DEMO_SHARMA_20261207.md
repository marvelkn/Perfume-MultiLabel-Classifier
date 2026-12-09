# Katalog demo Sharma 2021a

Daftar demo Essenza memakai **162 molekul berlabel** dari Sharma 2021a. Seleksi dilakukan sebelum mengambil skor model.

## Asal data

Sharma, Kumar, Ranjta, dan Varadwaj, *SMILES to Smell* (2021). Baris diambil dari salinan arsip Suh dkk. (2025), `Dataset1_data_preparation.xlsx` versi 1, lembar `2. pyrfume`, `reference=sharma_a`. Istilah asli berasal dari sel `Label1`–`Label54`. SHA-256 workbook cocok dengan manifest arsip di repo ML. Arsip OSF mencantumkan lisensi CC BY 4.0. Adaptasi ini menyeleksi baris, mengubah penulisan SMILES menjadi kanonik, dan menambahkan pemetaan dan skor model. [Publikasi Sharma](https://doi.org/10.1021/acs.jcim.0c01288) · [Arsip Suh](https://osf.io/vfru6/) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

Data latih/uji final v7 berasal dari GoodScents/TGSC, IFRA 2019, Leffingwell, Arctander 1960, dan Sigma 2014. Lima sumber lain dalam inventaris diperiksa dengan aturan yang sama.

| Sumber | Baris asli | Unik dan memenuhi guard API | Lolos cek kelompok dan punya label sumber | Punya label model | Label model berbeda |
| --- | ---: | ---: | ---: | ---: | ---: |
| AromaDB | 1.649 | 1.025 | 76 | 43 | 20 |
| FlavorDB (odor) | 525 | 435 | 88 | 11 | 6 |
| Flavornet | 716 | 716 | 33 | 14 | 13 |
| Sharma 2021a | 4.006 | 3.955 | 162 | 120 | 79 |
| Sharma 2021b | 5.089 | 4.617 | 797 | 117 | 74 |

Sharma 2021a memberi jumlah dan cakupan label model terbanyak pada daftar yang lolos, dengan proporsi pemetaan 120/162. Sharma 2021b menyediakan lebih banyak molekul, tetapi hanya 117/797 yang punya label model dan banyak catatan di luar skema seperti *Odorless*. Flavornet pernah dipakai dalam versi pengembangan lebih awal.

## Penyaringan dan label

- 4.006 baris awal. Sebanyak 44 struktur multikomponen dan tujuh struktur yang gagal guard dasar API dikeluarkan. 3.955 struktur tersisa valid dan unik menurut canonical SMILES/InChIKey.
- 3.556 struktur dikeluarkan karena identik dengan data final v7, yakni 2.849 di latih dan 707 di uji. Pemeriksaan tambahan terhadap struktur tanpa stereo atau fingerprint Morgan historis 1.024 bit menyaring 230 struktur, sehingga tersisa 169.
- Tujuh molekul tanpa istilah sumber dikeluarkan. Dari 162 molekul di katalog, 120 punya minimal satu label yang dapat dipetakan, dan 42 belum punya padanan label model. Ada 92 ejaan istilah asli berbeda yang tidak dipetakan. Istilah asli dipertahankan di CSV.
- Normalisasi teks dan alias eksplisit mengikuti kode proyek. Pemetaan diterima hanya jika label hasilnya ada di daftar 109 label model. Deskriptor sumber menunjukkan anotasi yang tercatat. Label yang absen tidak diperlakukan sebagai bukti negatif.

## Penggunaan

`POST /resolve` dan pemilih senyawa Android membaca daftar demo yang sama. `POST /predict` memakai LightGBM D v7 pada PC dengan 2.056 fitur, 109 skor, dan threshold 0,5. CSV perbandingan dan audit istilah disimpan di `KODE_ML/04_Hasil/demo_essenza_20261207` pada repo ML. Demo ini dipakai untuk membandingkan keluaran dengan catatan sumber. Validitas eksternal model belum diukur melalui rancangan uji ini.

## Verifikasi 7 Desember 2026

- ESLint dan 88 tes React Native lulus. Seluruh 18 tes API dan integritas paket v7 lulus, termasuk pemeriksaan kesetaraan dengan skor referensi yang tersimpan.
- API lokal mengembalikan 162 respons prediksi valid. CSV dibaca ulang dan berisi 162 SMILES unik serta 17.658 skor dalam urutan label model.
- Gradle `:app:assembleLocal` berhasil untuk `arm64-v8a`. APK SHA-256 `2b4ea6d3055c0443bd8bd27c517d4632c0b8d2b30e680a678094c9d1bc769b74`. ADB memasang APK sebagai update di Samsung SM-G990E, membuka aplikasi, dan mencatat reverse USB port 8000.
- Uji perangkat fisik mengirim (2s)-2-methylheptanoate dari katalog demo melalui USB. Delapan label positif dan skor yang ditampilkan sama dengan CSV setelah pembulatan antarmuka. Skor teratas `cheesy` tampil sebagai 81%.


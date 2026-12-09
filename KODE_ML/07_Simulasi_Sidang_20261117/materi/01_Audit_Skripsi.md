# Audit Skripsi untuk Persiapan Sidang

## Ringkasan penilaian

**Layak dipakai untuk simulasi dengan batas interpretasi yang jelas.** Penelitian memberi bukti perbandingan pada data dan konfigurasi yang diperiksa. Temuan utamanya adalah **peningkatan AP setelah tambahan deskriptor dan optimasi, dengan manfaat yang tidak merata pada metrik keputusan maupun label**. Model terpilih adalah **LightGBM D berdasarkan validasi**. Hasil belum menjadi bukti generalisasi konfirmatori pada data yang sepenuhnya baru.

Audit ini mempertahankan naskah sumber. Pemeriksaan mencakup Bab I–V, abstrak, konfigurasi identitas, diagram aktif LaTeX, aset grafik hasil, lampiran evaluasi, daftar pustaka aktif, kode inti, prediksi tersimpan, dan bukti pengujian aplikasi yang tersedia. Detail sumber dan keterbatasan pemeriksaan ada pada Peta Sumber.

## 1. Pemahaman penelitian

| Unsur | Isi yang dapat dipertahankan di sidang |
|---|---|
| Latar belakang | Satu molekul dapat mempunyai beberapa karakter aroma. Data multi-sumber berbeda format, istilah, dan kelengkapannya, serta sangat tidak seimbang. |
| Masalah utama | Bagaimana mengimplementasikan serta membandingkan kedua algoritma dengan perubahan representasi dan optimasi pada evaluasi yang sama. |
| Gap operasional | Suh menguji Morgan dan delapan deskriptor secara terpisah. Penelitian ini menguji tambahan deskriptor pada Morgan serta baseline dan Optuna. Ini posisi terhadap studi yang dibahas, bukan klaim kebaruan global. |
| Kontribusi empiris | Delapan kandidat memakai kohort, target, dan split yang sama. Kontras menunjukkan perbaikan rata-rata AP serta trade-off dengan precision, recall, dan F1. |
| Kontribusi teknis | Essenza menghubungkan Android dengan layanan lokal yang mempertahankan fitur dan model asli, disertai verifikasi kesesuaian. |
| Unit prediksi | Satu molekul terhubung yang strukturnya diketahui dalam SMILES. |
| Di luar cakupan | Aroma campuran, konsentrasi/intensitas, keamanan, stabilitas formula, identifikasi komposisi parfum, validasi sensori, manfaat pengguna, dan kesiapan produksi. |

## 2. Rantai data dan preprocessing

| Tahap | Hasil | Makna dan alasan |
|---|---:|---|
| Data lima sumber | 13.337 baris | Baris dari sumber berbeda dapat merujuk molekul yang sama. |
| Penolakan | 1.560 baris | 482 gagal identitas, 313 beberapa fragmen, 213 catatan aroma kosong, 552 tanpa istilah terpetakan. Kategori adalah alasan penolakan pertama. |
| Diterima | 11.777 baris | Struktur valid dan sedikitnya satu label cocok, bukan jaminan seluruh anotasi terpelihara. |
| Penggabungan | 6.686 molekul | 5.091 rekaman berulang digabung berdasarkan SMILES kanonik identik dengan union label dan provenance. |
| Pengelompokan | 5.363 kelompok | Struktur tanpa stereokimia atau Morgan historis 1.024 identik membentuk komponen kelompok. Kelompok terbesar 38 molekul. |
| Split | 5.353 training; 1.333 test | GroupShuffleSplit seed 42 dengan test 20% kelompok, sehingga persentase molekul tidak harus tepat 20%. |
| Seleksi label | 184 istilah menjadi 109 | Minimal 30 positif dan dua negatif hanya pada training. Seluruh 75 istilah tidak terpilih mempunyai kurang dari 30 positif training. |
| Target | 6.686 × 109 | 1 berarti tercatat, 0 berarti tidak tercatat. Ada 11 training dan empat test yang menjadi seluruhnya nol setelah seleksi kolom. |

Identitas dihubungkan melalui Stimulus/CID/CAS, bukan posisi baris. Struktur kosong tidak diimputasi. Kanonisasi tidak berarti penyeragaman tautomer, protonasi, netralisasi, atau pengambilan fragmen terbesar. Stereokimia tetap ada pada SMILES, tetapi fitur Morgan tidak memasukkan kiralitas.

Kamus berisi **184 istilah yang ditemukan pada arsip IFRA 2019**, bukan seluruh istilah resmi IFRA. Terdapat **31 aturan alias**. Dari 45.689 kemunculan istilah pada tahap pemetaan, 37.940 cocok langsung, 1.255 melalui alias, dan 6.494 tidak terpetakan. Sebanyak 3.898 baris diterima masih kehilangan sebagian istilah. Pemetaan belum ditinjau pakar aroma. Contoh tropical menjadi tropical fruit mempersempit makna dan perlu dijelaskan sebagai keterbatasan.

## 3. Rancangan metode dan justifikasinya

| Keputusan | Alasan yang didukung | Batas alasan |
|---|---|---|
| XGBoost dan LightGBM | Boosting pohon relevan dengan representasi numerik dan penelitian terdahulu. Memiliki kendali pertumbuhan/kompleksitas berbeda. | Belum membuktikan lebih baik dari semua keluarga model. |
| Binary Relevance | Satu klasifier biner per label memudahkan komparasi dan pemeriksaan label. | Dependensi antarlabel tidak dipelajari eksplisit. Classifier Chains tidak dibandingkan. |
| Morgan radius 2, 2.048 bit | Menggambarkan pola atom lokal dengan dimensi tetap, konsisten pada seluruh kandidat. | Radius/panjang bukan hasil ablasi. Collision dan pengabaian kiralitas membatasi representasi. |
| Tambahan delapan deskriptor | Merangkum sifat global pelengkap Morgan, mengikuti jenis deskriptor yang dibahas pada Suh. | Tidak mengisolasi setiap deskriptor atau membuktikan tepat delapan adalah optimum. |
| Tanpa scaling | Pohon memisahkan tiap fitur memakai ambang, sehingga perbedaan skala tidak otomatis mendominasi seperti pada metode berbasis jarak. | Tidak ada eksperimen pembanding scaling. |
| Bobot kelas seimbang | w_c = N/(2N_c), dihitung dari bagian training untuk tiap label. | Tanpa kontrol tidak berbobot, sehingga efek pembobotan tidak terisolasi. Skor belum terkalibrasi. |
| Grouped split | Mengurangi overlap struktur tanpa stereokimia/fitur identik. | Bukan scaffold split dan tidak memisahkan seluruh kemiripan parsial. |
| Lima fold × lima seed | Memeriksa variasi pembagian dengan biaya yang dapat dijalankan. Fold per label sama antarkandidat pada seed yang sama. | Bukan lima dataset independen, bukan nested CV, dan bukan pengulangan lima pencarian tuning. |
| Optuna TPE, 8 jam/studi | Pencarian konfigurasi di bawah batas waktu operasional yang sama. | Jumlah trial, kapasitas, dan cakupan pencarian tidak sama. Tidak dibandingkan random/grid search. |
| Seleksi memakai mean macro AP validasi | Menilai ranking positif pada semua label dengan bobot sama tanpa bergantung satu threshold. | Sasaran belum langsung mengoptimalkan mutu label yang tampil pada threshold 0,5. |
| Threshold tetap 0,5 | Menyamakan aturan keputusan untuk pelaporan delapan kandidat. | Bukan threshold F1 optimal atau peluang sensori 50%. |

Delapan deskriptor berurutan adalah **MolWt, MolLogP, NumHDonors, NumHAcceptors, TPSA, NumRotatableBonds, HeavyAtomCount, RingCount**. A/C menggunakan 2.048 fitur, B/D menggunakan 2.056 fitur, semuanya float32 pada input model.

Baseline kedua algoritma menggunakan 100 pohon tetapi parameter efektif lain mengikuti versi library. Artinya kapasitas belum disamakan. Ruang pencarian tidak seluruhnya mencakup baseline: learning_rate XGBoost 0,3 lebih besar dari batas 0,20, sedangkan LightGBM baseline depth tidak terbatas dan reg_lambda 0 berbeda dari ruang tuning. Trial awal 300 pohon juga bukan baseline 100 pohon.

## 4. Hasil utama yang wajib dibaca dengan benar

Tabel berikut diisi langsung dari artefak hasil yang dicocokkan kembali dengan prediksi tersimpan. Semua nilai pada skala 0–1. **F1 memakai threshold 0,5.**

| Kandidat | Mean AP validasi | SD | AP test | AUROC test | Macro F1 0,5 |
|---|---:|---:|---:|---:|---:|
| XGBoost A | 0,249589 | 0,002441 | 0,249043 | 0,809232 | 0,274899 |
| XGBoost B | 0,277412 | 0,001425 | 0,288125 | 0,822636 | 0,311835 |
| XGBoost C | 0,267049 | 0,001463 | 0,273029 | 0,825034 | 0,270369 |
| XGBoost D | 0,296959 | 0,001128 | 0,308827 | 0,838546 | 0,305902 |
| LightGBM A | 0,251681 | 0,003295 | 0,252837 | 0,809417 | 0,277184 |
| LightGBM B | 0,283211 | 0,001496 | 0,296380 | 0,825813 | 0,320721 |
| LightGBM C | 0,269114 | 0,002343 | 0,276461 | 0,827912 | 0,252220 |
| LightGBM D | 0,299731 | 0,001360 | 0,310531 | 0,842985 | 0,293156 |

**Pemilihan:** LightGBM D mempunyai mean AP validasi 0,299731 dengan SD 0,001360. XGBoost D sebesar 0,296959, selisih 0,002772. Arah selisih positif pada lima seed yang diperiksa, tetapi tidak ada uji signifikansi.

**Ranking vs keputusan:** LightGBM D mempunyai AP test 0,310531 dan AUROC 0,842985. LightGBM B justru mempunyai macro F1 lebih tinggi, 0,320721 dibanding D 0,293156. D mempunyai recall lebih tinggi tetapi precision lebih rendah. Ini konsisten dengan tuning yang mengoptimalkan AP, bukan bukti seluruh metrik membaik.

**Accuracy:** LightGBM D menghasilkan 0,923660. Seluruh label negatif menghasilkan 0,960970 tetapi recall/F1 nol. Jadi AP 0,310531 tidak sama dengan accuracy 31,0531%, dan accuracy tinggi sendiri tidak cukup untuk menyatakan berhasil menemukan label aroma.

**Kontras fitur:** B–A menaikkan AP validasi dan test pada kedua algoritma dengan parameter baseline tetap. D–C juga positif, tetapi LightGBM C/D memakai parameter berbeda. XGBoost C/D kebetulan memperoleh recipe sama. Tidak ada bukti bahwa setiap deskriptor atau setiap label membaik. Recall XGBoost B menurun terhadap A dan recall D menurun terhadap C pada kedua algoritma.

**Kontras tuning:** C–A dan D–B menaikkan AP tetapi menurunkan macro F1 pada seluruh perbandingan. Pada LightGBM D–B, ΔAP test +0,014152 dan ΔF1 −0,027565. Selisih skor bukan persen perubahan relatif.

**Biaya pencarian:** XGBoost C/D menyelesaikan 12/12 trial dengan best trial indeks 2, masih pada fase awal sampler. LightGBM C/D menyelesaikan 104/74 dengan best trial 56/73. Masing-masing mempunyai satu trial terputus. Karena itu hasil XGBoost tidak membuktikan fase adaptif TPE menemukan konfigurasi terbaiknya. Titik 4 vs 8 jam berasal dari jejak studi sama. Hanya LightGBM D mendapat kenaikan best AP tuning sebesar 0,001164, tanpa eksperimen test independen 4 vs 8 jam.

**Learning curve:** sumbu mendatar adalah jumlah pohon. Kurva mencakup 109 label dan lima fold seed 42. Baseline menunjukkan gap training–validation dan penurunan validation pada tahap akhir. Tuning belum menghilangkan gap. Puncak kurva tidak dipakai memilih ulang jumlah pohon, dan kurva tidak memakai test. Istilah “learning curve” di sini berbeda dari kurva kinerja terhadap jumlah sampel training.

**Variasi label:** fruity AP 0,794976 dengan 511 positif test, tea AP 0,029003 dengan 13 positif, popcorn AP 0,916667 hanya dengan tiga positif. Angka tinggi pada sampel kecil belum menjamin kestabilan. Macro memberi bobot label sama, tetapi ketidakpastian label tidak sama.

## 5. Perbandingan penelitian terdahulu

Suh menggunakan 8.681 molekul dari sepuluh sumber, dengan 100 label terpilih dari 200 kandidat. Penelitian ini menggunakan lima sumber, 6.686 molekul, serta 109 label dari 184 istilah dengan seleksi berbasis training. Suh melaporkan AUPRC sedangkan implementasi ini menghitung Average Precision nontrapesium. Kesetaraan integrasi dan averaging belum dipastikan. Komparasi angka hanya kontekstual, bukan benchmark setara atau bukti superioritas. [Artikel Suh](https://www.nature.com/articles/s42004-025-01651-7).

Saini menggunakan sasaran multi-label dan melaporkan micro-F1. Nilai itu tidak langsung setara dengan macro-F1. Tyagi membahas tujuh target aroma dasar pada cakupan data berbeda. Dalam materi ini, rincian kedua studi mengikuti batas yang dinyatakan pada Bab II; tidak ada asumsi parameter yang tidak dilaporkan. Angka rinci dari dua studi tersebut tidak dijadikan benchmark hasil penelitian ini.

## 6. Implementasi dan kekuatan bukti

Android memilih satu struktur lalu mengirim SMILES melalui USB. **Komputer lokal menjalankan RDKit, FastAPI, dan 109 model LightGBM asli.** Android memeriksa kontrak model/skema/urutan label, menampilkan skor, dan menyimpan Riwayat atau Koleksi. Prediksi baru memerlukan komputer, layanan aktif, dan koneksi yang benar. Aplikasi tidak menjalankan model di HP.

| Bukti yang tersedia | Apa yang didukung | Yang belum dibuktikan |
|---|---|---|
| 109 model asli dan checksum | Identitas artefak penerapan sesuai sumber | Kualitas generalisasi atau keamanan molekul |
| 34 input × 109 = 3.706 skor, maksimum selisih 0, keputusan berbeda 0 | Kesamaan fitur dan prediksi pada sampel uji integrasi | Kesamaan pada semua kemungkinan struktur atau akurasi 100% |
| 82 tes JavaScript | Logika dan alur antarmuka dalam skenario uji, memakai layanan tiruan pada tes UI | Validasi model melalui sensoris |
| 18 tes API/integritas | Endpoint, validasi, dan integritas yang diuji | Bebas bug pada semua kondisi operasional |
| Contoh Android Samsung SM-G990E | Pemilihan struktur, prediksi contoh, penyimpanan, penolakan input, gangguan/pemulihan layanan pada pengujian terdokumentasi | Hasil uji pengguna umum, iOS, latency/memori, kesiapan produksi |

Bukti aplikasi tersebut merupakan **bukti tersimpan dari pengujian sebelumnya**, bukan pengujian ulang HP dalam pekerjaan ini. Vanilin menghasilkan 16 label dengan Vanilla 99,4%, etanol tujuh label dengan Ethereal 95,3%. Persen adalah skor per label yang belum terkalibrasi, bukan intensitas atau komposisi.

## 7. Titik rawan dan respons yang defensibel

| Prioritas | Titik rawan | Konsekuensi | Sikap saat sidang |
|---|---|---|---|
| Tinggi | Test pernah diakses saat pengembangan | Hasil akhir bukan evaluasi independen yang benar-benar baru | Akui eksploratori. Pembekuan akhir tidak menghapus akses terdahulu. Usulkan kohort eksternal baru. |
| Tinggi | Repeated CV belum nested | Seleksi parameter dan penilaian masih terkait | Jelaskan inner/outer CV dan jangan menyebut estimasi generalisasi tidak bias. |
| Tinggi | Nol bukan negatif sensori terverifikasi, alias belum divalidasi ahli | Error model bercampur dengan keterbatasan target | Batasi interpretasi pada catatan aroma. Prioritaskan tinjauan anotasi. |
| Tinggi | Model terbaik AP bukan terbaik F1 | Tujuan ranking berbeda dari keluaran label pada ambang aplikasi | Nyatakan alasan seleksi dan laporkan trade-off, tanpa mengganti model berdasarkan test. |
| Tinggi | Fitur identik dengan target berbeda | 616 kelompok/1.474 molekul tidak sepenuhnya dapat dibedakan oleh fitur | Bedakan keterbatasan informasi dari kesalahan sensori yang sudah terbukti. |
| Menengah | Grouped split belum scaffold split | Generalisasi ke kerangka baru belum terukur | Jangan mengklaim semua kemiripan molekul sudah terpisah. |
| Menengah | Tuning terbatas dan best XGBoost berasal dari startup | Efek adaptasi TPE dan keunggulan strategi pencarian belum terisolasi | Sebut “hasil Optuna dalam anggaran”, bukan optimum global. |
| Menengah | Tanpa uji signifikansi | Selisih kecil tidak boleh disebut signifikan | Gunakan bahasa deskriptif dan jelaskan sumber variasi yang tercakup SD. |
| Menengah | Belum ada evaluasi manfaat pengguna | Fungsi teknis tidak membuktikan manfaat praktis | Klaim implementasi pendukung dan kebutuhan evaluasi lanjutan. |

## 8. Temuan konsistensi, arsip, dan kelengkapan

1. **Angka hasil inti konsisten.** Perhitungan ulang tujuh metrik ringkasan dari target, skor, dan keputusan tiap kandidat cocok dengan tabel hasil tersimpan, perbedaan numerik maksimum sekitar 5,6 × 10⁻¹⁷. AP pada 218 baris lampiran (109 × dua algoritma) cocok dalam toleransi pembulatan. Pemeriksaan ini tidak menghapus bias desain.
2. **Peran fitur historis harus dibedakan.** `data/builds/perfume-five-grouped-v2/train.npz` masih memuat Morgan 1.024 dan lima deskriptor historis, sedangkan loader aktif memakai fitur v7 pada `data/builds/perfume-m2048-d8-v7/features.npz`. Ini bukan bukti model aktif memakai 1.029 fitur.
3. **Ada aset lama yang tidak aktif.** `assets/pdf/alur_penelitian_lima_sumber.pdf` masih menyebut grouped-v6 dan 1.024+5. Bab III aktif menginput `assets/tex/alur_penelitian_lima_sumber_terperinci.tex`, yang sudah sesuai 2.048+8. Aset lama tidak dipakai dalam slide. Folder `v7_reference/manifest.json` juga menyatakan konteks historis v6; hasil utama memakai jalur KODE_ML/04_Hasil dan pemetaan results.py. Jangan memilih sumber hanya dari nama folder.
4. **Analisis ambang alternatif masih tersimpan pada kode/hasil.** Konfigurasi memuat threshold_selection dan CSV menyimpan kolom macro_f1_validation_threshold. Naskah aktif serta implementasi memakai threshold utama 0,5. Materi tidak memasukkan hasil ambang alternatif sebagai hasil utama atau mengklaim file lama sudah dihapus.
5. **Administrasi belum final.** `settings.tex` masih memuat penanda tanggal sidang/pengesahan, dan lampiran menyatakan dokumen pemeriksaan kemiripan serta riwayat bimbingan yang disahkan belum dilampirkan. Ini status dokumen lokal, bukan kesimpulan tentang administrasi kampus yang sebenarnya.
6. **Formulir AI perlu dibaca sesuai labelnya.** Prompt pada lampiran diberi penanda “Contoh prompt terkait”, sehingga tidak otomatis menjadi transkrip historis yang terverifikasi. Persiapkan penjelasan kontribusi sendiri dan verifikasi bantuan AI berdasarkan catatan yang benar-benar tersedia.
7. **Batas pemeriksaan bibliografi dan PDF.** Kunci sitasi aktif yang diperiksa mempunyai entri pada pustaka.bib. Ini pemeriksaan struktur, bukan sertifikasi seluruh klaim 33 referensi melalui full text. Artikel Suh dan dokumentasi resmi AP/TPE yang relevan ditelaah. PDF laporan mutakhir tidak dikompilasi pada pekerjaan ini karena compiler LaTeX tidak tersedia pada PATH; tidak ada klaim pemeriksaan layout seluruh PDF terbaru. Grafik hasil dan screenshot yang digunakan diperiksa secara visual.

## 9. Kelebihan yang layak dipertahankan

- Satuan data, alasan pengecualian, provenance, dan seleksi label dapat ditelusuri.
- Perbandingan internal menjaga kohort, daftar label, dan fold antarkandidat.
- Metrik ranking dan keputusan dilaporkan bersama, termasuk pembanding seluruh label negatif dan hasil yang tidak menguntungkan model terpilih.
- Hasil per label dilengkapi support, sehingga agregat tidak menutupi seluruh variasi.
- Integrasi mempertahankan artefak model asli dan memisahkan bukti teknis dari kualitas prediksi.
- Batas akses test, nonnested CV, anotasi tidak lengkap, dan kebutuhan evaluasi pengguna dinyatakan eksplisit.

Penjelasan terkuat di sidang adalah menunjukkan keputusan, bukti, dan batasnya secara runtut. Keterbatasan yang diakui tetap harus diikuti konsekuensi serta rancangan perbaikannya.

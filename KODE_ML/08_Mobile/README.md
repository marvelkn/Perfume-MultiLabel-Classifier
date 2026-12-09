# 08_Mobile — Essenza

Folder ini berisi salinan implementasi Essenza B2B aktif untuk belajar dan menjalankan demo sidang. Jalankan perintah dari folder [Essenza](Essenza/).

| Jalur di dalam Essenza | Isi |
| --- | --- |
| index.js, App.js, src/App.js | Titik masuk, navigasi, dan layar utama React Native |
| src/screens/, src/components/, src/ui/ | Layar analisis, hasil, riwayat, koleksi, panduan, dan komponen UI |
| src/services/, src/storage/, src/domain/ | Klien API, penyimpanan lokal, dan logika aplikasi |
| src/assets/, assets/ | Katalog demo, manifest urutan 109 label dan fitur, serta gambar aplikasi |
| android/, ios/ | Proyek native, termasuk konfigurasi Gradle dan Xcode. Demo penelitian memakai Android. |
| package.json, package-lock.json | Dependensi JavaScript dan versi yang dikunci |
| feature_api/app.py, feature_api/native_model.py | API FastAPI, validasi dan fitur RDKit, serta pemuatan dan inferensi LightGBM |
| feature_api/models/v7/ | 109 model .joblib asli pada PC, total 250.210.606 byte |
| scripts/, __tests__/ | Script build/start dan tes aplikasi |

## Menjalankan demo di Windows

Siapkan Node.js ≥22.11, Python 3.12, JDK 17/21, Android SDK (Platform 36, Build Tools 36.0.0, NDK 27.1.12297006), dan ADB. Android minimum 7.0 (API 24). Aktifkan USB debugging, sambungkan HP dengan kabel data, lalu izinkan komputer di HP. Atur JAVA_HOME dan ANDROID_HOME bila instalasinya di lokasi lain.

Dari folder **08_Mobile**, buka terminal PowerShell pertama:

```powershell
Set-Location -LiteralPath '.\Essenza'
npm ci
.\scripts\start-local-api.ps1
```

Biarkan API berjalan. Script memasang dependensi Python, memeriksa checksum model yang sudah disertakan, lalu menyalakan FastAPI di http://127.0.0.1:8000. Instalasi awal bisa memerlukan internet untuk dependensi yang belum ada di cache.

Di terminal PowerShell kedua, dari folder **08_Mobile**:

```powershell
Set-Location -LiteralPath '.\Essenza'
Invoke-RestMethod -Uri 'http://127.0.0.1:8000/health'
.\scripts\run-local-android.ps1
```

Pastikan health check menampilkan model_ready = true. Script meneruskan port lewat ADB reverse, membangun APK varian local, memasang APK, lalu membuka aplikasi. Di HP pilih **Panduan → Gunakan koneksi USB → Simpan & tes koneksi**. Coba satu molekul katalog untuk melihat skor dan Riwayat.

Model yang disertakan sudah cukup untuk prediksi dan verifikasi paket. Jalur otomatis pencarian frozen run di dokumentasi repo asal mengikuti letak checkout asal. Kalau perlu menyiapkan ulang paket dari hasil riset, berikan lokasi frozen run v7 secara eksplisit melalui -SourceRun pada start-local-api.ps1 atau --source-run pada script Python. Audit opsional verify-local-predictions.py juga memerlukan artefak penelitian tersebut.

Dokumentasi sumber tersedia di [panduan lokal](Essenza/docs/LOCAL_DEVELOPMENT.md), [roadmap](Essenza/PRODUCT_ROADMAP.md), dan [catatan demo](Essenza/docs/DEMO_SHARMA_20261207.md). Ganti langkah Set-Location yang menunjuk checkout asal dengan folder Essenza di sini.

## Peta kode untuk sidang

Cari komentar dengan pola ` A |` sampai ` G |`. Huruf ini menandai alur aplikasi.

| Tanda | Bagian yang bisa ditunjukkan | File utama |
| --- | --- | --- |
| A | Android membuka React Native, lalu menyiapkan navigasi | [index.js](Essenza/index.js), [src/App.js](Essenza/src/App.js) |
| B | Pemilihan molekul, pencarian nama/rumus, dan input SMILES | [AnalysisScreen.js](Essenza/src/screens/AnalysisScreen.js), [CompoundPicker.js](Essenza/src/components/CompoundPicker.js) |
| C | URL lokal, ADB reverse, health check, dan permintaan HTTP | [featureApiConfig.js](Essenza/src/services/featureApiConfig.js), [v7Prediction.js](Essenza/src/services/v7Prediction.js), [GuideScreen.js](Essenza/src/screens/GuideScreen.js) |
| D | RDKit memvalidasi struktur dan membentuk fitur | [feature_api/app.py](Essenza/feature_api/app.py), fungsi `calculate` |
| E | Startup memuat model dan inferensi menghasilkan skor | [feature_api/app.py](Essenza/feature_api/app.py), [native_model.py](Essenza/feature_api/native_model.py) |
| F | Threshold, tampilan hasil, Riwayat, dan Koleksi | [v7Prediction.js](Essenza/src/services/v7Prediction.js), [ResultScreen.js](Essenza/src/screens/ResultScreen.js), [LabProvider.js](Essenza/src/storage/LabProvider.js) |
| G | Startup API, build, dan pemasangan APK | [start-local-api.ps1](Essenza/scripts/start-local-api.ps1), [run-local-android.ps1](Essenza/scripts/run-local-android.ps1), [app/build.gradle](Essenza/android/app/build.gradle) |

## Latihan tanya-jawab sidang mobile

1. **Bagaimana aplikasi bekerja lewat API lokal?** Saya menyalakan FastAPI di PC. ADB reverse meneruskan port 8000 di Android ke port 8000 di PC melalui USB. Aplikasi mengirim SMILES dan ID skema serta paket ke `POST /predict`. RDKit di PC membuat 2.056 fitur, lalu LightGBM mengembalikan 109 skor label dalam JSON. Android memeriksa respons, menampilkan hasil, dan menyimpannya ke Riwayat.

2. **Model dijalankan dari NPZ atau file apa?** Model aktif berupa 109 file `.joblib`, masing-masing berisi satu LGBMClassifier terlatih. Saat API mulai, PC memeriksa checksum dan versi paket lalu memuat model dengan `joblib.load`. File `.npz` menyimpan kumpulan array NumPy untuk eksperimen. Contohnya, `train_2048_8.npz` menyimpan fitur dan target latih, sedangkan `test_predictions.npz` menyimpan skor, keputusan biner, dan target test. Untuk prediksi baru, RDKit menghitung fitur dari input saat itu.

3. **Kenapa model dijalankan di PC?** Pilihan ini memungkinkan saya memakai RDKit dan LightGBM asli dengan skema fitur yang sama seperti penelitian. Paket model sekitar 250 MB berada di PC dan dimuat sekali saat startup. Konsekuensinya, prediksi baru memerlukan PC dan koneksi ke API. Pengecekan ini belum mengukur waktu respons dari tombol Analisis sampai hasil tampil.

4. **Bagaimana aplikasi menangani input salah atau koneksi putus?** Untuk nama atau rumus yang cocok dengan beberapa struktur, pengguna memilih satu dulu. API memeriksa SMILES dan menolak struktur yang gagal dibaca atau terdiri dari beberapa fragmen. Jika koneksi gagal, aplikasi menampilkan pesan dan pengguna bisa mencoba lagi. Riwayat dan Koleksi yang sudah tersimpan tetap bisa dibuka di HP.

5. **Bagaimana aplikasi tahu API menjalankan model yang tepat?** Endpoint `GET /health` melaporkan kesiapan dan identitas model. Saat menerima prediksi, Android juga mencocokkan ID paket, skema fitur, ambang, jumlah dan urutan label, serta rentang skor dengan manifest yang dibawa APK.

6. **Siapa yang menentukan label positif dan apa arti angka 80%?** PC mengirim seluruh skor. Android menandai label dengan skor minimal 0,5. Angka 80% adalah skor 0,8 setelah diformat untuk tampilan. Skor itu belum dikalibrasi terhadap peluang persepsi manusia dan tidak mengukur intensitas aroma.

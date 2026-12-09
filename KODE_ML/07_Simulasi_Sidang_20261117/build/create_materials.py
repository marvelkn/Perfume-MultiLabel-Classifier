from pathlib import Path
import json, html, re

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'materi'
OUT.mkdir(exist_ok=True)
facts=json.loads((ROOT/'build/facts.json').read_text(encoding='utf-8'))
Q1=[]; Q2=[]
def q(dst,level,title,ideal,why,follow,source):
    dst.append(dict(id=f'P{1 if dst is Q1 else 2}-{len(dst)+1:02}',level=level,question=title,ideal=ideal,explanation=why,followup=follow,source=source))

q(Q1,'Mudah','Jelaskan penelitian Anda dalam satu menit. Apa input, proses, dan keluarannya?',[
'Saya membandingkan XGBoost dan LightGBM pada delapan kandidat, dengan Morgan 2.048 bit, tambahan delapan deskriptor, serta baseline dan Optuna.',
'Inputnya struktur satu molekul dalam SMILES. Targetnya 109 label aroma dari 6.686 molekul hasil kurasi lima sumber Pyrfume.',
'LightGBM D terpilih berdasarkan macro AP validasi. Essenza menampilkan hasil melalui API lokal pada komputer.'],
'Penguji mengecek apakah kamu bisa merangkum masalah, rancangan, hasil, dan implementasi tanpa tenggelam di detail parameter.',
'Jika hanya menjelaskan aplikasi: “Apa pertanyaan ilmiah yang Anda jawab melalui eksperimen?”','L1, L3, L4, L5')
q(Q1,'Mudah','Mengapa aroma satu molekul dirumuskan sebagai klasifikasi multi-label?',[
'Satu molekul bisa mempunyai beberapa catatan aroma sekaligus, misalnya fruity dan sweet.',
'Setiap label menjadi target biner tersendiri. Label tidak saling meniadakan.',
'Keluaran berupa 109 skor dan keputusan per label, bukan satu kelas tunggal.'],
'Multi-label mengikuti sifat anotasi data. Mengubahnya menjadi satu kelas akan membuang sebagian catatan aroma.',
'Jika menjawab “karena kelasnya banyak”: “Apa bedanya dengan multiclass yang juga mempunyai banyak kelas?”','L2: Klasifikasi Multi-Label')
q(Q1,'Mudah','Masalah apa yang mendorong penelitian ini?',[
'Struktur molekul dapat dipakai untuk mempelajari catatan aroma, tetapi data sumber berbeda format, istilah, dan kelengkapannya.',
'Label sangat tidak seimbang. Accuracy tinggi belum menjamin model menemukan label positif.',
'Saya menguji manfaat gabungan Morgan dan delapan deskriptor serta konfigurasi hasil optimasi pada pembagian data yang sama.'],
'Konteks parfum menjelaskan kegunaan topiknya, sedangkan masalah yang benar-benar diuji adalah klasifikasi aroma berbasis struktur.',
'Jika mengklaim menggantikan perfumer: “Di mana evaluasi sensori atau manfaat pengguna yang mendukung klaim itu?”','L1: Latar Belakang; L4: Dataset')
q(Q1,'Mudah','Apa research gap dan kontribusi penelitian Anda dibandingkan Suh?',[
'Suh menguji Morgan dan delapan deskriptor sebagai representasi terpisah. Saya menguji tambahan deskriptor pada Morgan serta baseline dan hasil Optuna.',
'Kontribusi empirisnya perbandingan delapan kandidat pada kohort dan split yang sama, termasuk temuan AP naik tetapi sebagian metrik keputusan menurun.',
'Kontribusi teknisnya integrasi model asli dengan Essenza serta pemeriksaan kesesuaian keluaran. Tidak ada klaim algoritma baru atau superioritas lintas studi.'],
'Gap harus spesifik terhadap rancangan pembanding. Jangan mengatakan gabungan fitur atau Optuna belum pernah digunakan oleh siapa pun.',
'Jika menjawab “lebih akurat daripada Suh”: “Apakah dataset, label, dan perhitungan AUPRC-nya identik?”','L1, L2: Penelitian Terdahulu; L5: Kontribusi')
q(Q1,'Mudah','Apa rumusan masalah dan tujuan penelitian Anda?',[
'Pertama, bagaimana mengimplementasikan kedua algoritma dengan Morgan, tambahan delapan deskriptor, dan optimasi Optuna.',
'Kedua, bagaimana kinerja algoritma pada setiap kondisi fitur dan optimasi berdasarkan validasi dan test.',
'Tujuan implementasi dijawab oleh pipeline dan integrasi. Tujuan evaluasi dijawab oleh hasil delapan kandidat dan kontras antar-kondisi.'],
'Penguji ingin melihat bahwa kesimpulan menjawab pertanyaan awal, bukan bergeser menjadi sekadar pembangunan aplikasi.',
'Jika hanya menyebut “mencari model terbaik”: “Terbaik menurut metrik dan prosedur apa?”','L1: Rumusan Masalah dan Tujuan; L5')
q(Q1,'Mudah','Sumber data Anda apa, dan mengapa memilih lima sumber tersebut?',[
'GoodScents, IFRA 2019, Leffingwell, Arctander 1960, dan Sigma-Aldrich 2014 melalui arsip tetap Pyrfume.',
'Sumber menyediakan catatan aroma serta pengenal yang dapat dihubungkan dengan struktur molekul.',
'Ini batas sumber operasional penelitian. Saya belum membuktikan lima sumber paling lengkap atau paling representatif, dan belum memverifikasi semua molekul dipakai dalam parfum.'],
'Ketersediaan struktur dan anotasi membuat sumber dapat diproses ulang. Alasan itu berbeda dari pembuktian mutu sensori.',
'Jika menganggap Pyrfume satu dataset homogen: “Format dan cara penghubungan identitas antar-sumber sama atau berbeda?”','L3: Pemilihan Lima Sumber; K1')
q(Q1,'Mudah','Berapa data dan label akhir, serta bagaimana pembagiannya?',[
'13.337 baris awal menjadi 11.777 baris diterima, lalu 6.686 molekul unik setelah penggabungan struktur yang sama.',
'Terdapat 5.363 kelompok. Split menghasilkan 5.353 molekul training dan 1.333 molekul test.',
'Dari 184 istilah kamus, 109 lolos seleksi berdasarkan training. Baris sumber, molekul, kelompok, dan label merupakan satuan yang berbeda.'],
'Rantai angka menunjukkan kamu memahami asal dataset, bukan hanya hafal angka abstrak.',
'Jika menyebut 13.337 molekul unik: “Mengapa jumlahnya berkurang 5.091 setelah 11.777 baris diterima?”','L4: Dataset dan Penyiapan Fitur; K1')
q(Q1,'Mudah','Apa yang dimaksud SMILES, dan mengapa rumus C2H6O belum cukup untuk prediksi?',[
'SMILES menyatakan struktur, termasuk atom, ikatan, percabangan, dan cincin.',
'C2H6O bisa merujuk etanol dengan CCO atau dimetil eter dengan COC.',
'Essenza meminta konfirmasi satu struktur sebelum menghitung fitur dan prediksi.'],
'Model membutuhkan struktur yang menentukan fitur. Jumlah atom saja tidak menentukan hubungan ikatan.',
'Jika langsung memilih etanol: “Bagaimana mencegah aplikasi memprediksi struktur yang salah ketika rumusnya ambigu?”','L2: SMILES; L4: Implementasi; A1')
q(Q1,'Mudah','Apa arti kondisi A, B, C, dan D?',[
'A: Morgan 2.048 bit, baseline 100 pohon. B: Morgan ditambah delapan deskriptor, baseline 100 pohon.',
'C: Morgan dengan Optuna. D: Morgan ditambah delapan deskriptor dengan Optuna.',
'Empat kondisi diterapkan pada dua algoritma, sehingga ada delapan kandidat. A/C tetap menggunakan RDKit untuk menghitung Morgan.'],
'Kode kondisi harus dikuasai karena hampir seluruh tabel hasil dan pertanyaan lanjutan menggunakannya.',
'Jika mengatakan A tanpa RDKit: “Pustaka apa yang menghitung Morgan pada kondisi A?”','L3: Rancangan Penelitian; K2')
q(Q1,'Mudah','Model mana yang dipilih, dan apa hasil utamanya?',[
'LightGBM D terpilih dengan mean macro AP validasi 0,299731 dan SD sampel 0,001360.',
'Macro AP test 0,310531 dan macro AUROC test 0,842985.',
'Macro F1 pada ambang 0,5 sebesar 0,293156. LightGBM B mempunyai F1 lebih tinggi, 0,320721. Pemilihan tetap mengikuti AP validasi.'],
'Sebutkan metrik, bagian data, dan ambangnya. AP validasi dan AP test mempunyai fungsi berbeda.',
'Jika menyebut akurasi 31%: “Apakah macro AP sama dengan proporsi keputusan yang benar?”','L4: Perbandingan Delapan Kandidat; K3')

q(Q1,'Menengah','Jelaskan preprocessing dari catatan sumber sampai target multi-hot.',[
'Hubungkan catatan aroma dengan struktur memakai Stimulus, CID, atau CAS sesuai sumber. Jangan menggabungkan berdasarkan posisi baris.',
'Periksa kelengkapan dan SMILES satu fragmen, kanonisasi, normalisasi istilah dan alias, lalu keluarkan baris tanpa label yang terpetakan.',
'Gabungkan SMILES kanonik sama dengan union label dan simpan provenance. Bentuk kelompok dan split, kemudian seleksi kolom label dari training.'],
'Urutan penting: dukungan label harus menghitung molekul unik pada training, bukan banyaknya rekaman mentah.',
'Jika mengisi SMILES kosong dengan dugaan: “Apa bukti bahwa struktur hasil pengisian masih merupakan molekul yang sama?”','L3: Pengumpulan dan Penyiapan Data; K1')
q(Q1,'Menengah','Bagaimana 184 istilah menjadi 109 label? Mengapa memakai batas 30?',[
'Kamus berisi 184 istilah yang ditemukan pada tiga kolom IFRA 2019. Seleksi sesudah split mensyaratkan minimal 30 positif dan dua negatif pada training.',
'Semua yang memenuhi syarat digunakan. Sebanyak 75 istilah gugur karena dukungan positif training kurang dari 30.',
'Batas 30 mempunyai preseden di Suh tetapi merupakan keputusan operasional. Saya tidak menguji beberapa batas atau membuktikannya optimal. Kelayakan fold diperiksa tersendiri.'],
'184 adalah ruang pemetaan istilah, sedangkan 109 adalah target yang cukup didukung menurut aturan penelitian.',
'Jika mengatakan 109 mengikuti Saini: “Apakah jumlah itu ditetapkan sebelum membaca frekuensi training?”','L3: Seleksi Label; L4: Tahap Seleksi; K1')
q(Q1,'Menengah','Bagaimana Morgan radius 2 dengan 2.048 bit merepresentasikan molekul?',[
'Lingkungan atom hingga dua ikatan diproses menjadi pengenal pola, lalu hashing memetakan pola ke posisi bit.',
'Bit 1 menunjukkan ada pola yang mengaktifkan posisi itu. Satu posisi dapat menampung pola berbeda akibat collision.',
'Vanilin pada contoh laporan mempunyai 25 bit aktif dan 2.023 bit nol. Bit bukan label aroma, jumlah atom, atau probabilitas.'],
'Vektornya jarang terisi karena jumlah pola satu molekul jauh lebih sedikit daripada 2.048 posisi yang tersedia.',
'Jika menganggap satu bit satu gugus unik: “Bagaimana hash collision memengaruhi penafsiran bit tersebut?”','L2: Representasi; L3: Ekstraksi Fitur; K2')
q(Q1,'Menengah','Delapan deskriptor apa yang ditambahkan dan apa informasi tambahannya?',[
'MolWt, MolLogP, NumHDonors, NumHAcceptors, TPSA, NumRotatableBonds, HeavyAtomCount, dan RingCount.',
'Fitur merangkum ukuran, polaritas, kecenderungan partisi, ikatan hidrogen, fleksibilitas, dan cincin sebagai pelengkap pola lokal Morgan.',
'Kondisi B/D mempunyai 2.056 fitur float32. Manfaat dinilai untuk paket delapan fitur, belum untuk setiap deskriptor secara terpisah.'],
'Jelaskan peran tiap fitur dengan bahasa biasa. Hubungan biologis yang masuk akal belum membuktikan sebab peningkatan AP.',
'Jika menunjuk MolLogP sebagai penyebab utama: “Di mana ablasi atau analisis yang mengisolasi pengaruh MolLogP?”','L2: Makna Deskriptor; L3: Ekstraksi Fitur; K2')
q(Q1,'Menengah','Mengapa fitur tidak distandardisasi?',[
'Model pohon memisahkan sampel memakai ambang pada fitur masing-masing, sehingga perbedaan skala tidak otomatis membuat fitur bernilai besar lebih dominan.',
'Morgan dipakai sebagai bit dan delapan deskriptor sebagai angka asli, semuanya disimpan float32.',
'Saya tidak melakukan eksperimen penskalaan, sehingga alasannya sifat pemisahan model pohon, bukan bukti hasil perbandingan standardisasi.'],
'Jangan menjawab semua algoritma bebas dari masalah skala. Alasan ini khusus pilihan model dan transformasi pada penelitianmu.',
'Jika mengatakan scaling pasti tidak pernah mengubah hasil: “Apakah pendekatan histogram, presisi numerik, dan transformasi nonmonoton selalu identik?”','L3: Ekstraksi Fitur; K2')
q(Q1,'Menengah','Mengapa menggunakan Binary Relevance?',[
'Binary Relevance memungkinkan kedua algoritma biner dipakai secara konsisten untuk 109 label.',
'Setiap label mendapat model sendiri, bobot kelas sendiri, serta validasi berkelompok per label.',
'Pendekatan ini tidak mempelajari dependensi antarlabel secara eksplisit. Classifier Chains merupakan alternatif, tetapi tidak dibandingkan dalam eksperimen ini.'],
'Ini alasan rancangan yang mudah ditelusuri, bukan bukti Binary Relevance paling unggul untuk semua data aroma.',
'Jika mengklaim independensi aroma secara biologis: “Apakah independensi model membuktikan label fruity dan sweet tidak berkaitan?”','L2: Klasifikasi Multi-Label; L3: Model')
q(Q1,'Menengah','Mengapa memakai pembagian kelompok, bukan random split per molekul?',[
'Struktur tanpa stereokimia sama atau fingerprint Morgan historis 1.024 bit identik masuk komponen kelompok yang sama, termasuk hubungan berantai.',
'GroupShuffleSplit memisahkan seluruh kelompok. Tidak ditemukan overlap kelompok atau Morgan 2.048 identik pada train dan test.',
'Aturan ini mengurangi kebocoran identitas atau fitur identik. Molekul dengan scaffold sama atau kemiripan parsial masih dapat melintasi split.'],
'Kelompok menjaga contoh yang praktis sulit dibedakan oleh representasi agar tidak tersebar pada dua partisi.',
'Jika mengatakan sudah bebas seluruh leakage: “Apakah scaffold dan seluruh pasangan struktur mirip juga dipisahkan?”','L3: Pembagian Data; K1, K4')
q(Q1,'Menengah','Bagaimana ketidakseimbangan label ditangani?',[
'Setiap klasifier memakai bobot sampel seimbang, w_c = N/(2N_c), dari bagian pelatihan label tersebut.',
'Bobot dihitung ulang pada training setiap fold dan seluruh training untuk model final. Validasi dan test tidak dipakai menghitung bobot.',
'Macro AP memberi bobot yang sama kepada tiap label saat evaluasi. Tidak ada eksperimen tanpa bobot, sehingga manfaat kausal pembobotan belum diuji.'],
'Pembobotan memengaruhi pelatihan, sedangkan macro averaging memengaruhi cara merangkum evaluasi. Keduanya berbeda tahap.',
'Jika hanya mengatakan “pakai macro”: “Apa yang berubah dalam loss saat fitting model?”','L2: Pembobotan; L3: Model; K5')
q(Q1,'Menengah','Apa yang dilakukan Optuna dalam satu trial?',[
'Satu kombinasi hiperparameter dipakai bersama oleh seluruh model label pada studi algoritma dan representasi tersebut.',
'Trial menilai 109 label dengan lima fold, berarti 545 fitting biner jika trial selesai, lalu merata-ratakan AP fold dan label.',
'Empat studi C/D dibatasi delapan jam per studi, memakai TPESampler seed 42, tanpa early stopping dan pruning.'],
'Optuna memilih konfigurasi dari evaluasi validasi, bukan memberi 109 parameter unik sekaligus atau langsung mengoptimalkan test.',
'Jika menjawab 109 studi terpisah: “Apakah recipe.json berbeda untuk setiap label atau satu recipe per kandidat?”','L3: Model dan Optuna; K6')
q(Q1,'Menengah','Apa fungsi Essenza dalam penelitian dan di mana model dijalankan?',[
'Essenza adalah implementasi pendukung untuk memilih struktur, mengirim SMILES, menampilkan skor/label, dan menyimpan hasil.',
'Komputer menjalankan FastAPI, RDKit, dan 109 model LightGBM asli. Android memakai koneksi USB melalui adb reverse.',
'Prediksi baru memerlukan PC dan layanan aktif. Riwayat tersimpan dapat dibuka pada HP. Pengujian teknis belum membuktikan manfaat bagi pengguna.'],
'Pisahkan antarmuka mobile dari lokasi komputasi. Implementasi aktif tidak menjalankan ONNX/TFLite di Android.',
'Jika menyebut aplikasi offline mandiri: “Apa yang terjadi saat layanan komputer dihentikan?”','L3: Essenza; L4: Implementasi; A1, A2')

q(Q1,'Sulit','Tunjukkan urutan perhitungan skor validasi 0,299731. Apa yang dirata-ratakan?',[
'Untuk satu kandidat pada satu seed, AP dihitung pada validasi tiap fold untuk tiap label.',
'Rata-rata lima AP fold menghasilkan skor satu label, lalu rata-rata 109 label menghasilkan macro AP satu seed.',
'Rata-rata skor lima seed menjadi nilai seleksi. SD memakai ddof=1. Skor ini berbeda dari AP setelah seluruh prediksi OOF digabung.'],
'AP bukan operasi linear terhadap penggabungan sampel. Rata-rata AP fold bisa berbeda dari AP atas prediksi gabungan.',
'Jika menyebut satu AP untuk semua pasangan molekul-label: “Apakah itu masih macro per label? Mengapa pooling memberi hasil berbeda?”','L3: Objektif dan Evaluasi; K4, K6')
q(Q1,'Sulit','Mengapa macro AP test bisa lebih tinggi daripada macro AP validasi?',[
'Validasi menilai banyak model fold yang dilatih pada sebagian training. Test menilai model final yang dilatih ulang pada seluruh 5.353 training.',
'Molekul dan distribusi anotasi penilaian berbeda. Test tidak memakai pengulangan lima seed/fold.',
'Selisih itu tidak otomatis membuktikan leakage atau membuktikan model membaik secara umum. Riwayat akses test tetap menjadi ancaman validitas.'],
'Nilai validasi dan test bukan pengukuran ulang objek yang persis sama. Hindari mengarang satu penyebab pasti dari dua skor agregat.',
'Jika menjawab karena test lebih mudah: “Analisis kesulitan atau distribusi apa yang sudah Anda lakukan untuk membuktikan itu?”','L3: Pemilihan Model; L4: Validasi dan Test')
q(Q1,'Sulit','Mengapa AP dapat naik sementara F1 pada ambang 0,5 turun?',[
'AP menilai urutan skor pada berbagai ambang, sedangkan F1 menilai keputusan pada satu ambang.',
'LightGBM D vs B: AP test 0,310531 vs 0,296380. F1 0,293156 vs 0,320721. D mempunyai recall lebih tinggi dan precision lebih rendah.',
'Tuning mengoptimalkan AP validasi. Ambang 0,5 sama untuk perbandingan, belum tentu optimal atau terkalibrasi.'],
'Kemampuan mengurutkan molekul positif dan ketepatan label yang tampil pada satu aturan keputusan merupakan sasaran berbeda.',
'Jika ingin memperbaiki threshold memakai test: “Data mana yang semestinya dipakai menentukan threshold tanpa menyesuaikan diri pada test?”','L4: Hasil Utama dan Kontras; K3')
q(Q1,'Sulit','Apa perbedaan teknis XGBoost dan LightGBM yang relevan untuk rancangan ini?',[
'Keduanya menambahkan pohon bertahap untuk memperbaiki loss. XGBoost memakai tree_method=hist pada penelitian ini. LightGBM memakai gbdt dan pertumbuhan leaf-wise.',
'Kendali kompleksitas LightGBM mencakup num_leaves, max_depth, dan min_child_samples. Pada XGBoost, min_child_weight membatasi jumlah Hessian dan gamma mensyaratkan perbaikan split.',
'Saya tidak mengasumsikan kapasitas setara hanya karena sama-sama 100 pohon. Versi, parameter efektif, dan anggaran dicatat.'],
'Jangan berhenti pada “LightGBM lebih cepat”. Penguji ingin mekanisme yang memengaruhi bentuk pohon dan ruang parameter.',
'Jika mengatakan min_child_weight sama dengan jumlah sampel: “Besaran matematis apa yang dijumlahkan di parameter XGBoost itu?”','L2: Algoritma; L3: Baseline dan Ruang Pencarian; K5, K6')
q(Q1,'Sulit','Apa arti nol dalam target, dan bagaimana hal itu membatasi confusion matrix?',[
'Satu berarti label tercatat. Nol berarti tidak tercatat, bukan hasil sensori yang memastikan aroma tidak ada.',
'FP berarti prediksi positif yang tidak didukung anotasi, sehingga belum otomatis kesalahan persepsi yang terbukti.',
'FN berarti label tercatat yang tidak terpilih. Seluruh precision, recall, dan AP mengukur kesesuaian terhadap catatan yang tersedia.'],
'Dataset memberi target operasional untuk belajar, tetapi anotasinya belum menjadi ground truth sensori lengkap.',
'Jika mengatakan semua negatif pasti bukan aroma: “Bagaimana Anda memverifikasi seluruh nol melalui panel penciuman?”','L3: Target Aroma; L4: Confusion dan Keterbatasan')
q(Q1,'Sulit','Bagaimana membaca learning curve Anda?',[
'Sumbu mendatar adalah jumlah pohon, bukan ukuran dataset. Kurva berasal dari lima fold seed 42 untuk 109 label.',
'Baseline menunjukkan AP training terus naik ketika validation mulai turun atau mendatar, sebagai indikasi overfitting.',
'Kurva tambahan tidak memakai test dan tidak memilih ulang jumlah pohon. Tuning belum membuktikan overfitting hilang.'],
'Istilah learning curve dalam laporan dipakai untuk kinerja terhadap iterasi boosting. Jelaskan sumbunya agar tidak disalahartikan sebagai kurva ukuran sampel.',
'Jika menunjuk puncak 850 pohon LightGBM D: “Mengapa model final tetap 1.100 pohon, dan apakah Anda melakukan early stopping?”','L3: Visualisasi; L4: Learning Curve')
q(Q1,'Sulit','Apa bukti model pada layanan sama dengan model penelitian?',[
'Integritas 109 model dan kontrak urutan fitur serta label diperiksa. Model asli disalin tanpa fitting atau perubahan pohon.',
'Bukti tersimpan mencakup 32 vektor training tetap dan dua molekul, total 34 input × 109 = 3.706 skor.',
'Selisih absolut maksimum 0 dan perbedaan keputusan 0 pada pengujian tersebut. Ini bukti kesesuaian implementasi pada cakupan uji, bukan akurasi 100%.'],
'Identik dengan sumber artinya jalur implementasi mempertahankan hasil sumber. Kebenaran prediktif tetap dinilai pada dataset.',
'Jika menyebut semua senyawa pasti identik: “Apakah 34 input membuktikan seluruh kemungkinan SMILES dan versi pustaka?”','L4: Verifikasi; A2, A3')
q(Q1,'Sulit','Apakah kenaikan setelah penambahan fitur berlaku untuk seluruh label?',[
'Rata-rata AP meningkat, dan kontras AP validasi tambahan deskriptor positif pada seluruh lima seed yang diperiksa.',
'Tabel AP per label memuat kenaikan dan penurunan. Peningkatan macro tidak menjamin peningkatan setiap label atau metrik.',
'Contoh ekstrem perlu dibaca bersama support. Popcorn AP 0,916667 hanya didukung tiga positif test.'],
'Agregat dapat membaik meskipun sebagian komponen memburuk. Hindari mengganti klaim rata-rata menjadi klaim universal.',
'Jika mengatakan semua label membaik: “Bagaimana menjelaskan baris label dengan delta negatif di lampiran?”','L4: Pengaruh dan Variasi Label; L6; K3')
q(Q1,'Sulit','Bagaimana Anda menjawab jika penguji menilai kontribusinya hanya membandingkan dua library?',[
'Eksperimen bukan hanya pemanggilan model. Saya menyusun kurasi multi-sumber yang dapat ditelusuri, seleksi label training, pemisahan kelompok, dan delapan kondisi terkontrol.',
'Hasil menunjukkan trade-off yang spesifik: tambahan fitur dan tuning meningkatkan AP, sementara tuning menurunkan F1 pada ambang tetap.',
'Kontribusi berada pada bukti empiris dan integrasi teknis yang terverifikasi. Saya tidak mengklaim metode boosting atau optimasi baru.'],
'Jawaban yang defensibel menunjukkan keputusan dan bukti penelitian tanpa membesar-besarkan kebaruan.',
'Jika menekankan aplikasi saja: “Apa temuan ilmiah yang masih bernilai ketika aplikasi tidak dibahas?”','L5: Kontribusi; L3, L4')
q(Q1,'Sulit','Jika penelitian dilanjutkan, apa prioritas pertama dan mengapa?',[
'Prioritas metodologis adalah evaluasi pada data eksternal yang belum pernah diperiksa, dengan perbaikan validasi pemilihan parameter, misalnya nested CV.',
'Tinjauan pakar terhadap alias dan anotasi diperlukan untuk memperbaiki keandalan target. Scaffold split menjawab jenis generalisasi struktur yang berbeda.',
'Pengembangan aplikasi berikutnya memerlukan evaluasi pengguna dan operasional. Prioritas ini usulan, belum hasil eksperimen yang dikerjakan.'],
'Pilih perbaikan yang menjawab ancaman terbesar pada kesimpulan, bukan langsung menambah kompleksitas model.',
'Jika menjawab langsung pakai deep learning: “Masalah riwayat akses test dan anotasi akan selesai hanya dengan model lebih besar?”','L4: Keterbatasan; L5: Saran')

q(Q2,'Mudah','Judul menyebut parfum. Apakah model Anda bisa meramalkan aroma satu botol parfum?',[
'Cakupan yang diuji adalah label aroma satu molekul terhubung dengan struktur diketahui.',
'Interaksi campuran, konsentrasi, volatilitas dinamis, stabilitas, serta keamanan formula tidak dievaluasi.',
'Konteks parfum memberi arah penggunaan potensial bahan pewangi. Model belum membuktikan prediksi aroma produk parfum.'],
'Ini jebakan batas cakupan. Jangan memperluas klaim molekul tunggal menjadi campuran hanya karena aplikasi bertema parfum.',
'Jika mengatakan bisa menggabungkan dua SMILES: “Apakah daftar dua fragmen merupakan satu molekul baru? Di mana data campurannya?”','L1: Batasan; L3: Validasi Masukan')
q(Q2,'Mudah','Jika semuanya diprediksi negatif dan accuracy lebih tinggi, mengapa model Anda masih berguna?',[
'Pembanding seluruh label negatif mendapat accuracy 0,960970 tetapi recall dan macro F1 nol.',
'LightGBM D accuracy 0,923660 tetapi menemukan sebagian anotasi positif. Tugas penelitian memprioritaskan pemeringkatan label positif.',
'Accuracy sendiri tidak menilai kemampuan menemukan aroma yang jarang tercatat. Nilai praktis bagi pengguna tetap belum diukur.'],
'Banyak nol membuat strategi pasif tampak baik pada accuracy. Itu alasan membaca beberapa metrik dengan fungsi yang jelas.',
'Jika menganggap accuracy negatif tinggi bukti gagal total: “Metrik apa yang menghukum kegagalan menemukan semua contoh positif?”','L4: Hasil Utama; K3')
q(Q2,'Mudah','Di aplikasi ada Ethereal 95,3%. Apakah orang pasti mencium Ethereal dengan peluang 95,3%?',[
'Angka itu skor keluaran model label Ethereal yang ditampilkan sebagai persen.',
'Model belum dikalibrasi sebagai peluang persepsi manusia. Skor juga bukan intensitas atau kadar bahan.',
'Setiap label dinilai sendiri. Jumlah seluruh skor tidak harus 100%.'],
'Format persen mudah membuat pengguna mengira itu peluang pasti atau komposisi parfum. Jelaskan unit maknanya.',
'Jika menjawab peluang terkalibrasi: “Apa data kalibrasi dan hasil reliability atau evaluasi kalibrasinya?”','L4: Implementasi; A1')
q(Q2,'Mudah','Mengapa sampel lebih sedikit daripada Suh tetapi labelnya justru 109, bukan 100?',[
'Jumlah label mengikuti kamus, aturan pemetaan, dan frekuensi training, bukan perbandingan lurus dengan jumlah molekul.',
'Suh melaporkan 200 kandidat dan 100 memenuhi batas frekuensi. Penelitian ini mulai dari 184 istilah dan memperoleh 109 dari training.',
'Perbedaannya tidak membuktikan anotasi lebih baik atau cakupan aroma lebih lengkap. Pengaruh tiap aturan kurasi terhadap selisih jumlah belum dikuantifikasi.'],
'Satu molekul dapat mendukung beberapa label. Kamus dan definisi label yang berbeda menghasilkan banyak label berbeda.',
'Jika mengklaim 109 otomatis lebih lengkap: “Apakah Anda sudah mencocokkan daftar istilah dan definisinya satu per satu?”','L2: Penelitian Terdahulu; L3: Seleksi')
q(Q2,'Mudah','Anda menyebut model terbaik. Apakah LightGBM selalu lebih baik daripada XGBoost?',[
'Terbaik berarti rata-rata macro AP validasi tertinggi di antara delapan kandidat yang diuji.',
'LightGBM D mengungguli XGBoost D sebesar 0,002772 pada mean AP validasi dalam eksperimen ini.',
'Belum ada uji signifikansi, data eksternal, atau pembandingan seluruh konfigurasi. Kesimpulan tidak berlaku universal.'],
'Penguji menguji batas generalisasi klaim “terbaik”, bukan meminta kamu menyangkal hasil yang benar-benar diamati.',
'Jika menjawab selalu: “Mengapa Suh menonjolkan Morgan-XGBoost pada rancangannya?”','L4: Validasi; L5: Simpulan')
q(Q2,'Mudah','Apakah lima seed berarti Anda mempunyai lima dataset independen?',[
'Tidak. Molekul training dan test tetap. Seed 7, 21, 42, 84, dan 100 mengubah pembagian fold training.',
'random_state model tetap 42. Studi tuning juga tidak diulang lima kali dari awal.',
'SD menggambarkan variasi split yang diperiksa, bukan interval kepercayaan independen atau seluruh variasi pipeline.'],
'Kelima pengulangan berbagi banyak sampel, sehingga tidak boleh diperlakukan sebagai lima eksperimen independen sepenuhnya.',
'Jika mengklaim kepastian statistik dari SD kecil: “Variasi seed model, pencarian, dan kohort sudah masuk di SD itu?”','L3: Pembagian Data; L4: Validasi; K4')
q(Q2,'Mudah','Apakah kanonisasi SMILES menyelesaikan seluruh persoalan kimia pada data?',[
'Kanonisasi menyeragamkan penulisan struktur menurut RDKit.',
'Penelitian tidak menetralkan muatan, menyeragamkan tautomer/protonasi, atau mengambil fragmen terbesar secara otomatis.',
'Stereokimia disimpan pada SMILES, tetapi Morgan model tidak memasukkan kiralitas. Validitas sintaks struktur belum membuktikan kelayakan domain aroma.'],
'Tulisan yang konsisten dan standardisasi kimia menyeluruh merupakan operasi berbeda dengan konsekuensi yang berbeda.',
'Jika mengklaim semua struktur ekuivalen sudah digabung: “Bagaimana perlakuan tautomer dan stereoisomer?”','L3: Pencocokan Identitas dan Struktur; K1, K2')
q(Q2,'Mudah','Apakah 82 tes frontend berarti prediksi aromanya benar?',[
'Tes frontend menilai logika dan alur antarmuka, sebagian menggunakan layanan prediksi tiruan.',
'Tes API dan integritas serta parity model memberi bukti kesesuaian teknis yang berbeda.',
'Kualitas prediktif berasal dari evaluasi dataset. Validasi sensori dan manfaat pengguna belum tersedia.'],
'Lulus pengujian perangkat lunak menjawab apakah program bekerja sesuai kontrak, bukan apakah labelnya benar secara sensori.',
'Jika menyamakan keduanya: “Tes mana yang membandingkan prediksi dengan panel penciuman independen?”','L4: Hasil Pengujian Fungsional; A2, A3')
q(Q2,'Mudah','Mengapa memilih XGBoost dan LightGBM, bukan langsung neural network?',[
'Keduanya model boosting pohon yang relevan dengan fitur tabular/fingerprint dan menjadi pijakan studi terdahulu yang dipakai.',
'Rancangan menguji perbedaan algoritma, representasi, dan optimasi pada protokol yang sama.',
'Penelitian tidak membandingkan neural network, GNN, atau seluruh keluarga model. Pilihan ini pembatasan ruang eksperimen, bukan bukti model lain tidak cocok.'],
'Alasan metode boleh menggabungkan kecocokan representasi dan fokus komparasi. Hindari alasan hasil yang belum diuji.',
'Jika menjawab neural network pasti butuh jutaan data: “Apakah ada eksperimen atau sumber pada skripsi yang mendukung batas itu?”','L1: Latar Belakang; L2: Penelitian Terdahulu')
q(Q2,'Mudah','Apa satu klaim yang sengaja Anda batasi walaupun angkanya terlihat meyakinkan?',[
'Saya tidak menyatakan lebih unggul dari Suh karena kohort, label, split, konfigurasi, dan definisi AUPRC/AP berbeda.',
'Saya tidak mengubah skor AP menjadi persen akurasi atau skor aplikasi menjadi intensitas aroma.',
'Saya juga menyatakan hasil eksploratori karena akses test terdahulu dan validasi belum nested.'],
'Penguji ingin melihat kemampuan menilai bukti secara jujur. Pilih satu klaim lalu jelaskan alasan pembatasannya.',
'Jika hanya berkata “semua penelitian ada keterbatasan”: “Keterbatasan mana yang paling langsung memengaruhi simpulan Anda?”','L4: Komparasi dan Keterbatasan; L5')

q(Q2,'Menengah','Model dipilih sebelum test, tetapi test pernah diakses sebelumnya. Apakah pembekuan keputusan menghapus bias?',[
'Pembekuan mencegah pemilihan ulang berdasarkan test pada tahap akhir yang dicatat.',
'Pembekuan tidak menghapus informasi test yang mungkin memengaruhi keputusan pengembangan sebelumnya.',
'Karena itu hasil bersifat eksploratori. Evaluasi konfirmatori memerlukan data baru yang belum pernah diperiksa dan protokol yang ditetapkan sebelumnya.'],
'Jangan memakai timestamp selection_frozen sebagai bukti test benar-benar belum pernah dilihat sepanjang sejarah penelitian.',
'Jika menjawab sudah aman 100%: “Apakah protokol sebelum pembekuan juga belum dipengaruhi evaluasi pada test?”','L1: Batasan; L3: Pemilihan; L4: Keterbatasan; K3')
q(Q2,'Menengah','Mengapa tetap memakai LightGBM D untuk aplikasi jika B menghasilkan F1 test lebih baik?',[
'Pilihan utama sudah ditentukan berdasarkan macro AP validasi, bukan F1 test.',
'Mengganti pilihan setelah membaca F1 test berarti menyesuaikan keputusan pada data penilaian akhir.',
'Jika sasaran produk adalah label positif yang tampil pada ambang tertentu, penelitian lanjutan perlu menetapkan sasaran itu sejak awal lalu memilih model/threshold melalui validasi terpisah.'],
'Hasil F1 B menunjukkan sasaran ranking dan keputusan aplikasi perlu dibedakan. Itu keterbatasan desain objektif, bukan alasan menyembunyikan skor B.',
'Jika berkata F1 tidak penting: “Aplikasi menampilkan label berdasarkan threshold. Bagaimana Anda menilai kecocokan objektif ranking dengan kebutuhan tersebut?”','L4: Hasil Utama; L5: Simpulan')
q(Q2,'Menengah','Apakah tambahan deskriptor membuktikan bahwa sifat fisikokimia tertentu menyebabkan aroma?',[
'Eksperimen membandingkan kualitas prediksi dengan paket deskriptor tambahan.',
'B–A menjaga parameter baseline tetap, sehingga lebih jelas menilai tambahan paket fitur pada kondisi itu.',
'Belum ada ablasi per fitur, intervensi kimia, atau uji sensori yang mengisolasi mekanisme sebab-akibat. Hubungan prediktif tidak membuktikan penyebab aroma tertentu.'],
'Perbaikan prediksi dapat terjadi karena berbagai informasi yang saling berkorelasi. Jangan mengubahnya menjadi klaim mekanisme kimia.',
'Jika menonjolkan satu fitur: “Bagaimana memisahkan informasinya dari ukuran molekul atau fitur lain yang berkorelasi?”','L3: Kontras Kondisi; L4: Pengaruh Deskriptor')
q(Q2,'Menengah','Seberapa adil delapan jam tuning ketika jumlah trial LightGBM jauh lebih banyak?',[
'Adil menurut kendala waktu operasional yang sama pada mesin dan prosedur yang dicatat, bukan jumlah evaluasi yang sama.',
'XGBoost C/D menyelesaikan 12/12 trial, LightGBM C/D 104/74. Durasi trial tergantung konfigurasi dan algoritma.',
'Hasil menilai pipeline dalam anggaran tersebut. Rancangan tidak mengisolasi kualitas algoritma dari efisiensi pencarian atau menjamin kapasitas setara.'],
'Keadilan eksperimen harus menyebut sumber daya yang disetarakan. Waktu sama dan trial sama menjawab pertanyaan berbeda.',
'Jika mengatakan sepenuhnya setara: “Bagaimana hasilnya mungkin berubah jika jumlah trial atau biaya komputasi per label disamakan?”','L3: Optuna; L4: Hasil Optimasi; K6')
q(Q2,'Menengah','Mengapa delapan jam? Apa bukti tambahan empat jam bermanfaat?',[
'Delapan jam adalah batas operasional penelitian, bukan angka optimal dari teori.',
'Dalam jejak studi yang sama, hanya LightGBM D membaik dari AP tuning 0,300815 pada empat jam menjadi 0,301979 pada delapan jam, selisih 0,001164.',
'Tiga studi lain mempertahankan best score. Ini analisis retrospektif satu jejak, bukan eksperimen independen 4 vs 8 jam atau bukti peningkatan AP test.'],
'Bedakan “lebih banyak kesempatan mencari” dari “terbukti efisien dan menghasilkan generalisasi lebih baik”.',
'Jika mengklaim delapan jam selalu perlu: “Mengapa tiga studi lain tidak mendapat kenaikan best score?”','L4: Perbandingan Titik Empat dan Delapan Jam')
q(Q2,'Menengah','Apakah threshold 0,5 sama adilnya bagi semua model berbobot kelas?',[
'Ambang itu menyamakan aturan keputusan untuk pelaporan, bukan menyamakan kalibrasi atau memaksimalkan F1 tiap model.',
'Pembobotan kelas dan konfigurasi dapat mengubah distribusi skor, sehingga titik 0,5 memiliki perilaku precision-recall berbeda.',
'Perbandingan AP tetap tidak bergantung pada ambang tersebut. Skor 0,5 belum berarti peluang nyata 50%.'],
'Kesamaan aturan tidak menjamin kesamaan titik operasi. Itulah sebabnya laporan menyajikan ranking dan keputusan secara terpisah.',
'Jika menolak semua perbandingan threshold tetap: “Informasi apa yang tetap sah dibandingkan, dan apa yang harus dibatasi?”','L3: Evaluasi Akhir; L4: Hasil Utama')
q(Q2,'Menengah','Apakah aturan alias dapat mengubah arti target penelitian?',[
'Ya. Normalisasi ejaan lebih sempit daripada penyamaan makna aroma.',
'Contoh jasmine ke jasmin terutama varian penulisan, tetapi tropical ke tropical fruit menambah kekhususan. Animal ke animal like dan musk ke musk like juga perlu tinjauan.',
'Ada 31 aturan alias dan belum divalidasi pakar aroma. Audit kesesuaian kode belum membuktikan kesetaraan maknanya.'],
'Ini ancaman pada definisi target: program yang konsisten tetap dapat menjalankan aturan semantik yang kurang tepat.',
'Jika menjawab aturan benar karena tidak error: “Bagaimana pakar akan menilai apakah pasangan itu sinonim atau kategori berbeda?”','L3: Penyeragaman Istilah; L4: Audit Token; K1')
q(Q2,'Menengah','Ada 6.494 istilah tidak terpetakan. Apakah berarti 6.494 molekul dibuang?',[
'Angka itu jumlah kemunculan token, berasal dari 498 istilah berbeda setelah normalisasi.',
'Sebanyak 3.898 baris tetap diterima karena mempunyai label lain yang cocok. Sebanyak 552 baris ditolak karena tidak ada label terpetakan.',
'Baris diterima tidak berarti semua catatan aromanya masuk target. Kehilangan sebagian anotasi menambah keterbatasan kelengkapan label.'],
'Penguji menguji grain data: token, baris, dan molekul tidak boleh dipertukarkan.',
'Jika menganggap semua anotasi diterima utuh: “Apa target model untuk istilah yang tidak masuk kamus?”','L4: Hasil Pemetaan Istilah; K1')
q(Q2,'Menengah','Mengapa masih mempertahankan molekul yang seluruh 109 targetnya nol?',[
'Sebelum seleksi, molekul mempunyai sedikitnya satu label yang terpetakan. Label itu bisa gugur karena dukungan training kurang dari 30.',
'Seleksi mengurangi kolom target dan mempertahankan kohort. Ada 11 baris training dan empat test yang menjadi seluruhnya nol.',
'Baris tersebut bukan molekul yang terbukti tidak beraroma. Evaluasi mengikuti definisi label tidak tercatat pada target terpilih.'],
'Menghapus baris berdasarkan hasil seleksi label akan mengubah populasi eksperimen. Mempertahankannya juga harus dijelaskan secara ilmiah.',
'Jika menyebutnya odorless: “Apakah sumber benar-benar mencatat label odorless, atau hanya semua target terpilih menjadi nol?”','L3: Seleksi Label; L4: Kelompok, Label, dan Fitur')
q(Q2,'Menengah','Apa arti 616 kelompok fitur identik tetapi kombinasi label berbeda?',[
'Pada fitur gabungan, 616 kelompok mencakup 1.474 molekul dengan fitur persis sama tetapi target berbeda.',
'Model deterministik dengan masukan sama menghasilkan skor sama, sehingga representasi itu tidak dapat membedakan seluruh target dalam kelompok tersebut.',
'Penyebabnya dapat berkaitan dengan representasi yang mengabaikan stereokimia dan perbedaan anotasi, tetapi peran masing-masing kasus belum dipastikan secara sensori.'],
'Ini batas informasi masukan. Menambah kapasitas model tidak menciptakan informasi yang tidak tersedia dalam fitur.',
'Jika menganggap semua pasti salah: “Apakah targetnya berbeda pada semua label? Apa yang benar-benar bisa disimpulkan dari konflik sebagian label?”','L4: Pembagian Kelompok, Label, dan Fitur; K1, K2')

q(Q2,'Sulit','Apakah Anda benar-benar membuktikan TPE menemukan parameter terbaik XGBoost?',[
'Konfigurasi terbaik XGBoost C dan D muncul pada trial indeks 2, masih dalam 10 trial awal.',
'Setelah trial awal, sampler memanfaatkan hasil terdahulu. Namun best XGBoost pada run ini berasal dari fase awal pencarian, bukan bukti keberhasilan fase adaptif TPE.',
'Tidak ada kontrol random/grid search dan hanya 12 trial selesai per studi XGBoost. Klaim sahnya adalah konfigurasi hasil proses Optuna terbaik di antara trial selesai.'],
'Penguji menguji apakah label “optimasi Bayesian” dipakai terlalu luas untuk menjelaskan hasil yang sebenarnya ditemukan saat inisialisasi.',
'Jika menyebut seluruh trial dikendalikan TPE adaptif: “Apa arti n_startup_trials=10 menurut konfigurasi dan dokumentasi yang digunakan?”','L3: Model dan Optuna; L4: Hasil Optimasi; K6')
q(Q2,'Sulit','Apakah D–C mengisolasi pengaruh delapan deskriptor?',[
'D–C membandingkan representasi tambahan pada anggaran tuning yang sama, tetapi studi terpisah dapat menghasilkan parameter berbeda.',
'LightGBM C dan D memang memiliki parameter berbeda. Karena itu selisihnya mencakup fitur dan konfigurasi hasil pencarian.',
'XGBoost C/D kebetulan memperoleh recipe yang sama pada run ini. B–A pada baseline menjadi kontras yang lebih langsung untuk paket fitur dengan parameter tetap.'],
'“Sama anggaran” bukan “sama parameter”. Jelaskan apa yang benar-benar dikendalikan di setiap kontras.',
'Jika mengatakan desain faktorial murni memisahkan semua efek: “Bagaimana Anda memisahkan interaksi fitur dengan hasil tuning?”','L3: Rancangan; L4: Parameter Terpilih dan Kontras')
q(Q2,'Sulit','Mengapa repeated CV Anda bukan nested CV? Seperti apa perbaikannya?',[
'Parameter dipilih dengan CV pengembangan seed 42, lalu dinilai ulang pada lima seed dengan kohort training yang sama. Salah satunya tetap seed 42.',
'Tidak ada loop luar yang seluruh data penilaiannya terpisah dari pencarian parameter dalam loop tersebut.',
'Pada nested CV, setiap outer training menjalankan pemilihan parameter melalui inner CV, lalu parameter terpilih dinilai pada outer validation yang tidak digunakan pencarian. Kelompok harus dijaga pada dua tingkat.'],
'Mengganti seed menambah pandangan terhadap split, tetapi bukan pengganti pemisahan tugas seleksi dan estimasi generalisasi.',
'Jika menganggap lima seed sudah outer loop: “Apakah parameter dituning ulang tanpa melihat outer validation untuk setiap seed atau fold luar?”','L2: Optimasi dan Pemisahan; L3: Validasi; K4, K6')
q(Q2,'Sulit','Selisih AP validasi D hanya 0,002772 dan positif pada lima seed. Apakah signifikan?',[
'Data menunjukkan arah selisih konsisten pada pembagian yang diperiksa.',
'Penelitian tidak menjalankan uji signifikansi. Lima skor memakai kohort yang sama dan saling bergantung, sehingga tidak boleh langsung diperlakukan sebagai lima sampel independen.',
'Saya menyimpulkan ranking deskriptif berdasarkan kriteria seleksi, bukan signifikansi atau efek praktis yang sudah dibuktikan.'],
'SD kecil dan lima tanda positif memberi informasi variasi yang terbatas. Keduanya tidak otomatis menghasilkan p-value yang sah.',
'Jika langsung mengusulkan t-test biasa: “Apa unit independensi dan bagaimana dependensi fold atau kelompok akan ditangani?”','L4: Validasi; L5: Batas Simpulan')
q(Q2,'Sulit','Bagaimana membedakan macro F1, micro F1, dan F1 dari mean precision-recall?',[
'Macro F1 menghitung F1 tiap label lalu merata-ratakannya dengan bobot sama.',
'Micro F1 menjumlahkan TP, FP, dan FN seluruh label sebelum menghitung F1.',
'Rumus F1 bersifat nonlinear. Memasukkan mean precision dan mean recall ke rumus F1 umumnya tidak menghasilkan macro F1 yang dilaporkan.'],
'Tabel confusion gabungan adalah bahan untuk micro. Ringkasan macro memerlukan hitungan atau metrik tiap label.',
'Jika menghitung dari TP=3.525, FP=8.946, FN=2.146: “Angka F1 yang Anda dapat merupakan micro atau macro, dan mengapa?”','L2: Macro F1; L4: Confusion Matrix; K3, K7')
q(Q2,'Sulit','Jelaskan AP tanpa menyebutnya sekadar luas di bawah kurva.',[
'AP satu label menjumlahkan precision pada setiap titik perubahan skor, dibobot oleh kenaikan recall: Σ ΔR × P.',
'AP penelitian menggunakan average_precision_score. Ini berbeda dari luas PR dengan pendekatan trapesium.',
'Macro AP merata-ratakan AP per label. Frekuensi positif memengaruhi nilai dan kestabilan AP, sehingga AP lintas dataset tidak otomatis sebanding.'],
'Penjelasan ini membuktikan kamu memahami operasi evaluasi. AP menilai posisi contoh positif dalam urutan skor, bukan keputusan pada 0,5.',
'Jika menyamakan AUPRC Suh dan AP: “Apa bukti bahwa metode integrasi dan averaging yang digunakan kedua studi sama?”','L2: Average Precision; L4: Komparasi; K7')
q(Q2,'Sulit','Mengapa memakai fingerprint 1.024 untuk kelompok ketika model memakai 2.048? Apakah itu kontradiksi?',[
'Aturan kelompok berasal dari split historis yang dibekukan dan dipertahankan agar kohort serta pembagian konsisten.',
'Fitur aktual v7 untuk model adalah Morgan 2.048 ditambah delapan deskriptor sesuai kondisi. Matriks 1.024+5 lama bukan fitur model aktif.',
'Pemisahan kelompok mencegah fingerprint identik melintasi split pada artefak aktual. Aturan belum menguji seluruh kemiripan scaffold, dan tidak dibuktikan optimal.'],
'Dua angka itu mempunyai peran berbeda: pembentukan kelompok dan representasi model. Sumber kode/artefak harus ditunjuk dengan benar.',
'Jika membuka train.npz lama dan menyimpulkan fitur model 1.029: “Di mana loader mengambil matriks fitur v7 dan memeriksa kesamaan indeks baris?”','L3: Pembagian dan Ekstraksi; K1, K2, K4')
q(Q2,'Sulit','Jika baseline berada di luar search space, apakah tuning dijamin tidak lebih buruk?',[
'Tidak. XGBoost baseline learning_rate 0,3 di luar batas tuning 0,20. LightGBM baseline depth tidak terbatas dan reg_lambda 0 juga tidak sama dengan ruang pencarian.',
'C–A dan D–B membandingkan konfigurasi hasil pencarian terhadap baseline yang ditetapkan. Best trial bukan jaminan mengalahkan baseline, apalagi pada test atau semua metrik.',
'Hasil aktual AP meningkat, tetapi macro F1 0,5 turun pada seluruh kontras tuning. Kenaikan AP adalah hasil observasi, bukan sifat pasti Optuna.'],
'Optimasi mencari nilai terbaik pada ruang dan evaluasi tertentu. Ia tidak menjamin semua konfigurasi awal tersedia atau generalisasi ikut naik.',
'Jika berkata Optuna selalu memasukkan default: “Apakah trial awal 300 pohon dan learning_rate 0,05 sama dengan baseline 100 pohon?”','L3: Baseline, Ruang Pencarian dan Trial Awal; L4: Kontras')
q(Q2,'Sulit','Bisakah model menerima setiap SMILES organik yang lolos validasi?',[
'Validasi struktur yang sah dan satu fragmen menjaga format masukan. Guard senyawa menolak beberapa contoh yang tidak didukung.',
'Guard belum menjadi applicability-domain test untuk memastikan seluruh molekul organik mirip cakupan training atau relevan sebagai bahan pewangi.',
'Model dapat menghasilkan angka pada masukan yang jauh dari data, tetapi keandalannya belum dibuktikan. Perlu evaluasi domain dan data eksternal tersendiri.'],
'Program bisa memproses masukan yang belum layak dipercayai secara prediktif. Kemampuan menghitung dan validitas ilmiah bukan hal yang sama.',
'Jika mengatakan lolos RDKit berarti prediksi valid: “Apa bukti bahwa representasi dan distribusinya tercakup oleh training?”','L3: Validasi Masukan; L4: Keterbatasan; A1')
q(Q2,'Sulit','Jika dosen mengatakan “hasilnya masih rendah, jadi penelitian Anda gagal”, apa jawaban Anda?',[
'Tujuan penelitian adalah implementasi dan perbandingan yang terukur. Hasil memperlihatkan kondisi mana yang lebih baik menurut AP serta trade-off pada F1.',
'Saya mengakui AP test 0,310531 dan F1 0,293156 belum membuktikan kesiapan penggunaan nyata, terlebih dengan anotasi tidak lengkap dan bias evaluasi.',
'Nilai penelitiannya adalah bukti dan batas yang dapat ditelusuri, termasuk temuan negatif. Saya tidak menetapkan ambang keberhasilan praktis yang belum didukung evaluasi pengguna atau sensori.'],
'Jawab dengan tujuan, bukti, dan batas. Jangan membela skor dengan klaim dataset sulit yang dianggap sudah menjelaskan semua penyebab.',
'Jika mengklaim sudah cukup untuk industri: “Siapa yang menguji kecukupan itu, dengan tugas dan kriteria keberhasilan apa?”','L1: Tujuan; L4: Hasil dan Keterbatasan; L5')

assert len(Q1)==len(Q2)==30
assert all(sum(x['level']==level for x in Q)==10 for Q in [Q1,Q2] for level in ['Mudah','Menengah','Sulit'])
(ROOT/'build/questions.json').write_text(json.dumps({'penguji1':Q1,'penguji2':Q2},ensure_ascii=False,indent=2),encoding='utf-8')

intro='''# Petunjuk Simulasi Sidang

Materi disusun dari sumber aktif yang diperiksa pada **17 November 2026**. Rujukan bagian memakai nama bab, subbab, dan tabel karena nomor halaman PDF dapat berubah.

## Pembagian peran

1. **Mahasiswa:** presentasikan slide utama selama sekitar 18–22 menit. Ini alokasi latihan, bukan ketentuan resmi kampus.
2. **Orang 1:** mulai dari masalah dan konsep, lalu uji alur implementasi serta hasil. Pilih 12–15 dari 30 pertanyaan untuk satu sesi.
3. **Orang 2:** gali justifikasi, batas kesimpulan, dan konsistensi bukti. Pilih 12–15 pertanyaan berbeda dari 30 pertanyaan yang tersedia.
4. Sisihkan 10 menit untuk umpan balik. Tukar pilihan pertanyaan pada sesi berikutnya agar seluruh bank terlatih.

Jawaban awal cukup **30–60 detik**. Untuk pertanyaan sulit, gunakan sekitar 60–90 detik lalu beri ruang pertanyaan lanjutan. Penguji membaca pertanyaan utama, bukan poin jawaban ideal. Pada panduan HTML, jawaban tersembunyi sampai dibuka.

## Pola jawaban natural

**Keputusan → alasan → bukti penelitian → batas klaim.** Contoh: “Saya memilih LightGBM D berdasarkan rata-rata macro AP validasi. Kriteria ini menilai pemeringkatan label positif pada data tidak seimbang. Mean-nya 0,299731. Saya tetap melaporkan bahwa F1 pada ambang 0,5 lebih rendah daripada LightGBM B.”

Poin ideal adalah arah jawaban, bukan paragraf hafalan. Jika fakta tidak tersedia, katakan batas yang sebenarnya, lalu jelaskan data atau eksperimen yang dibutuhkan. Jangan mengarang alasan historis pemilihan parameter yang tidak tercatat.

## Penilaian latihan

| Aspek | 0 | 1 | 2 |
|---|---|---|---|
| Ketepatan | Salah atau mengarang | Inti benar, rincian salah | Sesuai laporan dan bukti |
| Alasan | Hanya mengulang pilihan | Alasan umum | Alasan terkait tujuan dan alternatif |
| Bukti | Tanpa bukti | Menyebut hasil tanpa konteks | Menyebut metrik, data, dan pembanding |
| Batas klaim | Klaim terlalu luas | Batas muncul setelah dipancing | Batas penting disebut sendiri |
| Kejelasan | Berputar-putar | Dapat dipahami | Langsung, runtut, dan ringkas |

Skor ini hanya alat umpan balik teman, bukan rubrik resmi sidang. Catat bagian salah dan ulangi dengan pertanyaan lanjutan, bukan mengulang teks yang sama.

## Berkas

- **01_Audit_Skripsi.md:** pemahaman penelitian dan titik rawan.
- **02_Simulasi_Orang_1.md:** 30 pertanyaan berjenjang beserta inti jawaban.
- **03_Simulasi_Orang_2.md:** 30 pertanyaan berbeda yang lebih kritis.
- **04_Catatan_Persiapan.md:** konsep, angka acuan, dan latihan wajib.
- **05_Peta_Sumber.md:** alamat sumber aktif dan batas pemeriksaan.
- **06_Alur_Presentasi.md:** alur dan catatan pembicara untuk 26 slide utama serta tujuh slide cadangan.
- **Panduan_Simulasi.html:** pembaca mandiri untuk seluruh materi, dengan jawaban yang bisa dibuka/tutup dan pencarian pertanyaan. Buka melalui browser lokal.

Laporan sumber, kode, dataset, model, dan hasil eksperimen tidak diubah. Paket ini tidak menjalankan fitting atau tuning ulang.
'''
(OUT/'00_Mulai_di_Sini.md').write_text(intro,encoding='utf-8')

audit='''# Audit Skripsi untuk Persiapan Sidang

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

__RESULT_TABLE__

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
'''
rows=['| Kandidat | Mean AP validasi | SD | AP test | AUROC test | Macro F1 0,5 |','|---|---:|---:|---:|---:|---:|']
fmt=lambda x:f'{x:.6f}'.replace('.',',')
for c in facts['candidates']:
    name=c['key'].replace('xgb_','XGBoost ').replace('lgbm_','LightGBM ')
    rows.append('| '+name+' | '+' | '.join(fmt(c[k]) for k in ['cv_ap_mean','cv_ap_sd','auprc','auroc','macro_f1_0_5'])+' |')
audit=audit.replace('__RESULT_TABLE__','\n'.join(rows))
(OUT/'01_Audit_Skripsi.md').write_text(audit,encoding='utf-8')

for number,questions in [(1,Q1),(2,Q2)]:
    title=f'# Simulasi Orang {number} — '+('Pemahaman dan Alur Penelitian' if number==1 else 'Justifikasi dan Kritik Metodologis')
    content=[title,'\n30 pertanyaan: 10 mudah, 10 menengah, 10 sulit. Pilih sebagian untuk satu sesi, lalu rotasi. Baca pertanyaan utama terlebih dahulu. Gunakan pertanyaan lanjutan sesuai jawaban mahasiswa.\n']
    for level in ['Mudah','Menengah','Sulit']:
        content.append(f'## Tingkat {level}\n')
        for x in [a for a in questions if a['level']==level]:
            content.extend([f"### {x['id']}. {x['question']}\n",'**Poin jawaban ideal:**\n',*['- '+v for v in x['ideal']],f"\n**Penjelasan sederhana:** {x['explanation']}\n",f"**Lanjutan penguji:** {x['followup']}\n",f"**Dasar:** {x['source']}. Lihat 05_Peta_Sumber.md.\n"])
    (OUT/f'0{number+1}_Simulasi_Orang_{number}.md').write_text('\n'.join(content),encoding='utf-8')

notes='''# Catatan Persiapan Sidang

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
'''
(OUT/'04_Catatan_Persiapan.md').write_text(notes,encoding='utf-8')

base_report=r'C:/Users/ACER/Documents/Marvel/Skripsi/Laporan Skripsi/2521_skripsi_Marvel_Kevin_Nathanael'
base_ml=r'C:/Users/ACER/Documents/Marvel/Skripsi/Project Skripsi/Perfume-MultiLabel-Classifier'
base_app=r'C:/Users/ACER/Documents/Marvel/Skripsi/Project Skripsi/Essenza_Frontend'
sources='''# Peta Sumber dan Batas Pemeriksaan

Sumber aktif diperiksa pada **17 November 2026**. Nama bab/subbab digunakan sebagai locator, bukan nomor halaman PDF lama. Sumber asli dipertahankan. Referensi di sini menjadi dasar audit, bank pertanyaan, dan catatan pembicara.

## Sumber laporan

| Kode | Sumber | Cakupan |
|---|---|---|
'''
for code,name,rel,scope in [('L1','Bab I','src/2.Isi/Bab1.tex','Masalah, tujuan, gap, batasan'),('L2','Bab II','src/2.Isi/Bab2.tex','Studi terdahulu, teori fitur, model, metrik'),('L3','Bab III','src/2.Isi/Bab3.tex','Metode, split, tuning, pemilihan, implementasi'),('L4','Bab IV','src/2.Isi/Bab4.tex','Kurasi, tabel hasil, learning curve, komparasi, pengujian, keterbatasan'),('L5','Bab V','src/2.Isi/Bab5.tex','Simpulan, kontribusi, saran'),('L6','Lampiran rincian evaluasi','src/3.Akhir/rincian_evaluasi.tex','AP tiap seed dan seluruh label'),('L7','Bibliografi aktif','pustaka.bib','Metadata 33 referensi aktif'),('L8','Pengaturan dokumen','settings.tex','Judul, identitas, pembimbing'),('L9','Lampiran dan formulir AI','src/3.Akhir/lampiran.tex','Kelengkapan administratif dan sumber lampiran')]:
    sources+=f'| {code} | [{name}](<{base_report}/{rel}>) | {scope} |\n'
sources+='''
## Kode dan artefak penelitian

| Kode | Sumber | Cakupan |
|---|---|---|
'''
for code,name,rel,scope in [('K1','Dataset beku','data/builds/perfume-five-grouped-v2','audit.json, records.csv, groups.csv, label_selection.csv, train/test, dan splits'),('K2','Fitur v7','data/builds/perfume-m2048-d8-v7/features.npz','Morgan 2.048 dan delapan deskriptor aktual'),('K3','Hasil delapan kandidat','KODE_ML/04_Hasil','comparison_all.csv, selection_frozen.json, test_predictions dan test_per_label'),('K4','Validasi dan split','KODE_ML/03_Kode/validation.py','Rata-rata per fold/label/seed, OOF historis, dan pembagian'),('K5','Pelatihan','KODE_ML/03_Kode/training.py','Model biner, parameter tetap, bobot fold-local'),('K6','Konfigurasi eksperimen','KODE_ML/03_Kode/config/experiment.json','Search space, anggaran, sampler, seeds, seleksi'),('K7','Implementasi metrik','KODE_ML/03_Kode/metrics.py','AP dari skor, eligibility, dan macro averaging')]:
    sources+=f'| {code} | [{name}](<{base_ml}/{rel}>) | {scope} |\n'
sources+='''
Folder KODE_ML/04_Hasil berisi artefak hasil yang dibaca, sedangkan `KODE_ML/03_Kode/results.py` menjelaskan pemetaan ke run utama. Beberapa nama file/kolom menggunakan `auprc` untuk hasil `average_precision_score`; makna metrik pada materi mengikuti implementasinya sebagai AP.

## Bukti aplikasi

| Kode | Sumber | Cakupan |
|---|---|---|
'''
for code,name,rel,scope in [('A1','Petunjuk repo dan arsitektur lokal','AGENTS.md','Model aktif, lokasi inferensi, kontrak fitur dan label'),('A2','Dokumen migrasi lokal','docs/MIGRATION_FULL_LOCAL_20261107.md','Lokasi bukti tes otomatis, parity, dan contoh Android')]:
    sources+=f'| {code} | [{name}](<{base_app}/{rel}>) | {scope} |\n'
sources+='| A3 | [Bukti parity tersimpan](<C:/Users/ACER/Documents/ChatGPT/Project Skripsi/output/full_local_20261106/native-parity.json>) | 34 input, kesamaan fitur/skor/keputusan terhadap model sumber |\n'
sources+='''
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
'''
(OUT/'05_Peta_Sumber.md').write_text(sources,encoding='utf-8')

def inline(s):
    s=html.escape(s)
    s=re.sub(r'\[([^\]]+)\]\(&lt;([^&]+)&gt;\)',r'<a href="\2">\1</a>',s)
    s=re.sub(r'\[([^\]]+)\]\((https?[^)]+)\)',r'<a href="\2">\1</a>',s)
    s=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',s)
    s=re.sub(r'`([^`]+)`',r'<code>\1</code>',s)
    return s
def mdhtml(md):
    out=[]; table=[]; items=[]; para=[]
    def flush():
        if para:out.append('<p>'+inline(' '.join(para))+'</p>');para.clear()
        if items:out.append('<ul>'+''.join('<li>'+inline(x)+'</li>' for x in items)+'</ul>');items.clear()
        if table:
            rows=[]
            for i,line in enumerate(table):
                if re.fullmatch(r'[| :\-]+',line):continue
                tag='th' if i==0 else 'td'
                rows.append('<tr>'+''.join(f'<{tag}>'+inline(c.strip())+f'</{tag}>' for c in line.strip('|').split('|'))+'</tr>')
            out.append('<div class="scroll"><table>'+''.join(rows)+'</table></div>');table.clear()
    for line in md.splitlines()+['']:
        if not line.strip():flush();continue
        if line.startswith('|'):table.append(line);continue
        if table:flush()
        if line.startswith('#'):
            flush();n=len(line)-len(line.lstrip('#'));out.append(f'<h{n}>'+inline(line[n:].strip())+f'</h{n}>')
        elif re.match(r'^(- |\d+\. )',line):
            if para:flush()
            items.append(re.sub(r'^(- |\d+\. )','',line))
        else:para.append(line)
    return '\n'.join(out)
sections=[]
for sid,name,content in [('mulai','Mulai',intro),('audit','Audit',audit),('persiapan','Persiapan',notes),('sumber','Sumber',sources),('alur','Alur slide',(OUT/'06_Alur_Presentasi.md').read_text(encoding='utf-8'))]:
    sections.append(f'<section id="{sid}" class="chapter">'+mdhtml(content)+'</section>')
for num,qs in [(1,Q1),(2,Q2)]:
    sec=f'<section id="penguji{num}" class="chapter"><h1>Penguji {num}</h1><p>30 pertanyaan, 10 per tingkat. Jawab dahulu sebelum membuka inti jawaban.</p>'
    for x in qs:
        sec+=f'<article class="question" data-level="{x["level"]}"><div class="level">{x["id"]} · {x["level"]}</div><h2>{html.escape(x["question"])}</h2><details><summary>Buka poin jawaban dan pertanyaan lanjutan</summary><h3>Inti jawaban</h3><ul>'+''.join('<li>'+inline(a)+'</li>' for a in x['ideal'])+f'</ul><h3>Maksud pertanyaan</h3><p>{inline(x["explanation"])}</p><h3>Lanjutan penguji</h3><p>{inline(x["followup"])}</p><p class="source">Dasar: {inline(x["source"])}</p></details></article>'
    sections.append(sec+'</section>')
css='''*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:#f5f4ee;color:#18372f;font:17px/1.65 "Segoe UI",Arial,sans-serif}header{background:#173b32;color:#fff;padding:36px max(24px,calc((100% - 1080px)/2))}header h1{font-size:34px;line-height:1.2}header p{color:#d4e2da}nav{display:flex;flex-wrap:wrap;gap:16px;position:sticky;top:0;background:#fff;border-bottom:1px solid #d5ded8;padding:14px max(24px,calc((100% - 1080px)/2));z-index:5}a{color:#176b54}nav a{font-weight:600;text-decoration:none}.controls{max-width:1080px;margin:24px auto;display:flex;gap:12px;flex-wrap:wrap;padding:0 24px}input,select,button{font:inherit;border:1px solid #aabbb3;border-radius:4px;padding:9px 12px;background:white;color:#18372f}input{flex:1;min-width:240px}button{cursor:pointer}main{max-width:1080px;margin:auto;padding:0 24px 80px}.chapter{padding-top:36px;scroll-margin-top:70px}h1{font-size:32px;line-height:1.3}h2{font-size:24px;line-height:1.4;margin-top:32px}h3{font-size:18px;margin-top:22px}p,li{max-width:95ch}li{margin:7px 0}.scroll{overflow-x:auto}table{border-collapse:collapse;width:100%;font-size:15px;margin:20px 0}th,td{border-bottom:1px solid #cbd6cf;padding:12px;text-align:left;vertical-align:top}th{background:#e2ebe4}code{background:#e4e9e3;padding:2px 4px;overflow-wrap:anywhere}.question{background:white;border-top:3px solid #b58d45;padding:22px 28px;margin:22px 0}.question h2{margin:8px 0 20px}.level,.source{font-size:14px;color:#5a6f64}summary{color:#176b54;font-weight:600;cursor:pointer}details[open]{padding-bottom:8px}.hidden{display:none!important}.small{font-size:14px}@media(max-width:600px){header h1{font-size:28px}nav{gap:12px;padding:12px 18px}body{font-size:16px}.question{padding:18px}main{padding:0 16px 50px}}@media print{nav,.controls,summary{display:none}body{background:white;color:black;font-size:11pt}.chapter{break-before:page}.question{break-inside:avoid;border-top:1px solid #999}details{display:block}header{background:white;color:black}header p{color:black}h1{font-size:22pt}h2{font-size:15pt}th{background:#eee}.hidden{display:block!important}}'''
script='''const search=document.querySelector('#search');const level=document.querySelector('#level');function filter(){const s=search.value.toLowerCase();document.querySelectorAll('.question').forEach(el=>el.classList.toggle('hidden',!(el.textContent.toLowerCase().includes(s)&&(level.value==='Semua'||el.dataset.level===level.value))));const visible=[...document.querySelectorAll('.question')].filter(x=>!x.classList.contains('hidden')).length;document.querySelector('#count').textContent=visible+' pertanyaan terlihat';}search.addEventListener('input',filter);level.addEventListener('change',filter);document.querySelector('#open').onclick=()=>document.querySelectorAll('.question:not(.hidden) details').forEach(x=>x.open=true);document.querySelector('#close').onclick=()=>document.querySelectorAll('details').forEach(x=>x.open=false);window.addEventListener('beforeprint',()=>document.querySelectorAll('details').forEach(x=>x.open=true));'''
doc='<!doctype html><html lang="id"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Simulasi Sidang Marvel — 17 November 2026</title><style>'+css+'</style><header><h1>Persiapan Sidang Skripsi</h1><p>Marvel Kevin Nathanael · Klasifikasi multi-label aroma molekul<br>Audit sumber aktif, dua penguji, dan catatan belajar · 17 November 2026</p><p class="small">60 pertanyaan. Poin jawaban tersembunyi agar latihan tidak berubah menjadi membaca hafalan.</p></header><nav><a href="#mulai">Mulai</a><a href="#audit">Audit</a><a href="#penguji1">Penguji 1</a><a href="#penguji2">Penguji 2</a><a href="#persiapan">Persiapan</a><a href="#sumber">Sumber</a></nav><div class="controls"><input id="search" placeholder="Cari pertanyaan: AP, leakage, Optuna…" aria-label="Cari pertanyaan"><select id="level" aria-label="Filter tingkat"><option>Semua</option><option>Mudah</option><option>Menengah</option><option>Sulit</option></select><button id="open">Buka jawaban</button><button id="close">Tutup jawaban</button><span id="count">60 pertanyaan terlihat</span></div><main>'+''.join(sections)+'</main><script>'+script+'</script></html>'
(OUT/'Panduan_Simulasi.html').write_text(doc,encoding='utf-8')
print(json.dumps({'files':[p.name for p in OUT.iterdir()],'questions':len(Q1)+len(Q2),'audit_words':len(audit.split())},ensure_ascii=False))

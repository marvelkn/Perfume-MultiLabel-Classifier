# Pemeriksaan dan pemindahan paket - 17 November 2026

## Isi dan analisis

- Paket terdiri dari audit, dua paket dengan 30 pertanyaan per penguji, jawaban inti, penjelasan, pertanyaan lanjutan, catatan persiapan, peta sumber, serta presentasi 33 slide.
- Penguji 1 menguji pemahaman/alur; Penguji 2 menguji alasan dan batas klaim. Beberapa tema sengaja beririsan dengan sudut pertanyaan berbeda agar jawaban tetap konsisten.
- Titik latihan paling penting: akses test sebelumnya, CV belum nested, AP vs F1 pada threshold 0,5, nol sebagai anotasi tidak tercatat, serta batas klaim skor dan implementasi PC lokal.
- Hitung ulang artefak tersimpan mengonfirmasi 56 metrik delapan kandidat dan AP 218 baris lampiran; selisih numerik maksimum 5,551115123125783e-17. Tidak melakukan fitting/tuning atau inferensi model.
- Hasil audit ulang identik dengan facts.json paket awal. Hash delapan sumber laporan yang dicatat juga identik. Ini pemeriksaan relevan untuk konversi/pemindahan, bukan klaim audit ulang semua referensi eksternal.

## Perubahan

- Menambahkan tiga PDF: panduan lengkap dan dua paket penguji. Sumber materi dan PPTX dipertahankan.
- Memperbarui petunjuk awal dan ZIP distribusi agar mengutamakan PDF.
- Menyimpan pemeriksaan PDF, skrip konversi portabel, hasil audit ulang dan render di build/pdf_conversion.
- Seluruh halaman ketiga PDF dirender; tidak ditemukan karakter di luar area halaman pada pemeriksaan batas. Tampilan halaman ditinjau untuk tabel, heading dan pertanyaan.
- Pemindahan diverifikasi berdasarkan daftar berkas dan SHA-256 seluruh berkas; manifest pemindahan berada di build/relocation-manifest.json.

Tidak ada perubahan pada laporan utama, model, data, kode penelitian, hasil eksperimen, atau aplikasi aktif.

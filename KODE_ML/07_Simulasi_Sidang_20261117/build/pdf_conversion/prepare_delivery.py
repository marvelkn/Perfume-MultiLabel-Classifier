from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
import json,hashlib,shutil

root=Path(r'C:\Users\ACER\Documents\ChatGPT\Project Skripsi\output\simulasi_sidang_20261117')
dest=Path(r'C:\Users\ACER\Documents\Marvel\Skripsi\Project Skripsi\Perfume-MultiLabel-Classifier\KODE_ML\07_Simulasi_Sidang_20261117')
qa=Path(__file__).parent
checks=json.loads((qa/'layout_checks.json').read_text())
assert all(not x['out_of_bounds_chars'] for x in checks)
assert json.loads((root/'build/facts.json').read_text(encoding='utf-8'))==json.loads((qa/'facts.json').read_text(encoding='utf-8'))

intro='''PAKET SIMULASI SIDANG SKRIPSI - Marvel Kevin Nathanael
Versi PDF: 17 November 2026

MULAI DARI PDF:
1. pdf/Panduan_Sidang_Lengkap.pdf
   Audit, 60 pertanyaan dan jawaban, catatan persiapan, peta sumber,
   serta alur presentasi/catatan pembicara.
2. pdf/Simulasi_Penguji_1.pdf - dibagikan ke teman pertama (30 pertanyaan).
3. pdf/Simulasi_Penguji_2.pdf - dibagikan ke teman kedua (30 pertanyaan).

PRESENTASI:
presentasi/Simulasi_Sidang_Marvel_20261117_v2.pptx
26 slide utama + 7 slide cadangan tersembunyi saat slide show.

Sumber Markdown/HTML disimpan pada materi untuk penyuntingan.
Jejak build dan pemeriksaan tersimpan pada build.
Beberapa skrip build lama mencatat lokasi workspace saat paket pertama dibuat;
itu jejak historis, bukan lokasi penyimpanan paket sekarang.
Skrip konversi PDF baru menggunakan lokasi relatif paket.

Paket ZIP pada folder ini sudah memuat ketiga PDF dan PowerPoint.
Laporan skripsi, kode/model/data serta angka eksperimen tidak diubah.
'''
(root/'MULAI_DI_SINI.txt').write_text(intro,encoding='utf-8')
note='''# Pemeriksaan dan pemindahan paket - 17 November 2026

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
'''
(root/'CATATAN_PEMINDAHAN_DAN_PDF.md').write_text(note,encoding='utf-8')
zpath=root/'Paket_Simulasi_Sidang_Marvel_20261117.zip'
shutil.copy2(zpath,root/'build/paket_sebelum_pdf.zip')
with ZipFile(zpath,'w',ZIP_DEFLATED) as z:
    for f in [root/'MULAI_DI_SINI.txt',root/'CATATAN_PEMINDAHAN_DAN_PDF.md',*sorted((root/'pdf').glob('*.pdf')),*sorted((root/'materi').glob('*')),*sorted((root/'presentasi').glob('*.pptx'))]:
        if f.is_file():z.write(f,f.relative_to(root))
with ZipFile(zpath) as z: assert z.testzip() is None
for name in ['make_pdfs.py','review_pdfs.py']:
    p=qa/name;s=p.read_text(encoding='utf-8')
    if name=='make_pdfs.py':s=s.replace("ROOT = Path(r'C:\\Users\\ACER\\Documents\\ChatGPT\\Project Skripsi\\output\\simulasi_sidang_20261117')","ROOT = Path(__file__).resolve().parents[2]")
    else:s=s.replace("root=Path(r'C:\\Users\\ACER\\Documents\\ChatGPT\\Project Skripsi\\output\\simulasi_sidang_20261117\\pdf')","root=Path(__file__).resolve().parents[2]/'pdf'")
    p.write_text(s,encoding='utf-8')
print('Prepared PDF distribution and portable conversion scripts.')

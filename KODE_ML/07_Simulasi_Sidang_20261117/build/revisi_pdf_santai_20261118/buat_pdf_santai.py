from pathlib import Path
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle, Flowable
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.pagesizes import A4
from pypdf import PdfReader
import json, re, html, hashlib

HERE=Path(__file__).resolve().parent
PROJECT=Path(r'C:\Users\ACER\Documents\Marvel\Skripsi\Project Skripsi\Perfume-MultiLabel-Classifier\KODE_ML\07_Simulasi_Sidang_20261117')
OUT=HERE/'hasil';OUT.mkdir(exist_ok=True)
old=json.loads((PROJECT/'build/questions.json').read_text(encoding='utf-8'))
lookup={q['id']:q for group in old.values() for q in group}
questions=[]
for line in (HERE/'pertanyaan_santai.txt').read_text(encoding='utf-8').splitlines():
    if not line.strip():continue
    ident,q,checks,hint,when,follow,answer=line.split('|')
    questions.append(dict(id=ident,level=lookup[ident]['level'],question=q,ideal=checks.split('~'),explanation=hint,when=when,followup=follow,followup_ideal=answer,source=lookup[ident]['source']))
assert len(questions)==len({q['id'] for q in questions})==60
assert all(len(q['ideal'])==3 for q in questions)
(OUT/'questions_santai.json').write_text(json.dumps(questions,ensure_ascii=False,indent=2),encoding='utf-8')
for name,file in [('Arial','arial.ttf'),('Arial-Bold','arialbd.ttf'),('Arial-Italic','ariali.ttf')]:pdfmetrics.registerFont(TTFont(name,str(Path('C:/Windows/Fonts')/file)))
pdfmetrics.registerFontFamily('Arial',normal='Arial',bold='Arial-Bold',italic='Arial-Italic',boldItalic='Arial-Bold')
NAVY='#183C50';TEAL='#117C80';MUTED='#526978'
styles={}
for name,size,leading,col,font in [('body',11.5,17,NAVY,'Arial'),('small',9.5,14,MUTED,'Arial'),('h1',25,32,NAVY,'Arial-Bold'),('h2',16,22,NAVY,'Arial-Bold'),('h3',11.5,16,TEAL,'Arial-Bold'),('question',18,25,NAVY,'Arial-Bold'),('cover',31,38,NAVY,'Arial-Bold'),('check',11.5,17,NAVY,'Arial')]:
    styles[name]=ParagraphStyle(name,fontName=font,fontSize=size,leading=leading,textColor=colors.HexColor(col),spaceAfter=8)
styles['check'].leftIndent=18;styles['check'].firstLineIndent=-18

def clean(s):return s.replace('–','-').replace('—','-').replace('−','-').replace('\u2011','-')
def p(s,style='body'):
    s=html.escape(clean(s));s=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',s)
    return Paragraph(s,styles[style])
def box(label,text,bg='#EDF6F5',large=False):
    t=Table([[p(label,'h3')],[p(text,'question' if large else 'body')]],colWidths=[479])
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),colors.HexColor(bg)),('LEFTPADDING',(0,0),(-1,-1),13),('RIGHTPADDING',(0,0),(-1,-1),13),('TOPPADDING',(0,0),(-1,0),10),('BOTTOMPADDING',(0,0),(-1,0),0),('TOPPADDING',(0,1),(-1,1),0),('BOTTOMPADDING',(0,1),(-1,1),7)]))
    return t
class Bookmark(Flowable):
    def __init__(self,key,title,level=0):super().__init__();self.key=key;self.title=title;self.level=level;self.width=0;self.height=0
    def draw(self):self.canv.bookmarkPage(self.key);self.canv.addOutlineEntry(self.title,self.key,self.level,False)
def footer(c,d):
    c.setFont('Arial',8.5);c.setFillColor(colors.HexColor(MUTED))
    c.drawString(58,815,'SIMULASI SIDANG | PEGANGAN LATIHAN | 18 NOVEMBER 2026')
    c.setStrokeColor(colors.HexColor('#CDDEE5'));c.line(58,43,537,43)
    c.drawString(58,28,'Marvel Kevin Nathanael - aroma satu molekul')
    c.drawRightString(537,28,str(d.page))

quick=[('Multi-label','Satu molekul boleh punya beberapa label aroma sekaligus.'),('SMILES','Tulisan yang menjelaskan struktur molekul, bukan hanya rumus jumlah atom.'),('Morgan / deskriptor','Angka masukan model: penanda pola struktur dan ringkasan sifat molekul.'),('Training / validasi / test','Data untuk belajar / memilih dan memeriksa pengaturan / penilaian akhir.'),('AP / F1','AP menilai urutan skor. F1 menilai keputusan label pada ambang tertentu.'),('Threshold / ambang 0,5','Skor minimal untuk menandai label positif pada aturan penelitian ini.'),('Seed / fold / CV','Pengaturan acak / bagian data / penilaian bergilir memakai beberapa bagian.'),('Baseline / tuning / trial','Pengaturan awal / mencari pengaturan / satu percobaan kombinasi pengaturan.'),('Eksploratori','Hasil dibaca sebagai temuan awal dengan keterbatasan, bukan bukti akhir yang bebas bias.')]

def intro(group=None):
    title='Panduan lengkap\nsimulasi sidang' if group is None else f'Pegangan teman\npenguji {group}'
    f=[Spacer(1,54),p('TINGGAL BACA, COCOKKAN, LALU TANYA LANJUT','h3'),p(title.replace('\n',' '),'cover'),Spacer(1,15),p('Klasifikasi multi-label aroma satu molekul','h2'),p('Marvel Kevin Nathanael'),Spacer(1,20),box('Kamu tidak perlu belajar seluruh skripsinya dulu.','Bacakan kotak pertanyaan. Dengarkan jawabannya, lalu cocokkan dengan tiga poin pegangan. Kalau masih kurang jelas, pakai pertanyaan lanjutan yang sudah disiapkan.'),Spacer(1,18),p('Versi bahasa santai dan sopan - 18 November 2026','small'),p('Fakta mengikuti paket berbasis sumber aktif yang diperiksa pada 17 November 2026. Revisi ini memperjelas bahasa dan cara memakai materi.','small'),PageBreak(),Bookmark('petunjuk','Mulai di sini'),p('Cara memandu latihan','h1')]
    steps=[('1. Pilih pertanyaan','Untuk satu sesi, pilih sekitar 12 pertanyaan. Tidak perlu menuntaskan 30 pertanyaan sekaligus.'),('2. Bacakan kotak pertanyaan','Pakai kalimatnya langsung. Checklist dan kunci lanjutan cukup kamu baca sendiri.'),('3. Dengarkan sampai selesai','Beri waktu sekitar 30-60 detik. Untuk pertanyaan sulit, boleh sampai 90 detik. Ini patokan latihan, bukan aturan kampus.'),('4. Cocokkan maknanya','Jawaban tidak harus memakai kata yang sama. Tandai bagian yang sudah disebut dan yang belum jelas.'),('5. Pakai satu pertanyaan lanjutan','Baca petunjuk kapan dipakai, lalu bacakan kalimat lanjutannya. Kalau jawaban awal sudah jelas, boleh dilewati.'),('6. Kalau kamu ragu, tandai','Katakan: "Bagian ini kita tandai dulu untuk dicek ke sumber, ya." Tidak perlu menebak atau memaksakan jawaban benar/salah.')]
    for h,t in steps:f.extend([p(h,'h2'),p(t)])
    f.extend([box('Cara memberi tanda','Cukup = inti sudah tepat dan jelas. Sebagian = ada poin yang belum dijelaskan. Cek lagi = ada klaim berlebihan, angka tertukar, atau kamu belum yakin. Ini alat latihan, bukan rubrik resmi kampus.'),PageBreak(),Bookmark('istilah','Arti istilah dan pilihan sesi'),p('Pegangan cepat','h1'),p('Bagian ini cukup dilihat saat ada istilah yang bikin bingung. Tidak perlu dihafal.','body')])
    for h,t in quick:f.extend([p(h,'h3'),p(t)])
    choice='P1-01, 02, 04, 07, 09, 10, 12, 17, 20, 21, 23, 30' if group==1 else 'P2-01, 02, 03, 05, 08, 11, 12, 14, 17, 23, 24, 30' if group==2 else 'Penguji 1: P1-01, 02, 04, 07, 09, 10, 12, 17, 20, 21, 23, 30. Penguji 2: P2-01, 02, 03, 05, 08, 11, 12, 14, 17, 23, 24, 30.'
    f.extend([p('Pilihan untuk sesi pertama','h2'),p(choice,'small')])
    return f

def question_page(q):
    f=[PageBreak(),Bookmark(q['id'],q['id']+' - '+q['question']),p(q['id']+'  /  '+q['level'].upper(),'h3'),box('BACAKAN INI',q['question'],large=True),Spacer(1,17),p('Pegangan jawaban - tidak perlu dibacakan','h2'),p(q['explanation'],'small')]
    f.extend(p('[  ] '+s,'check') for s in q['ideal'])
    f.extend([Spacer(1,9),p('Tanya lanjut kalau perlu','h2'),p(q['when'],'small'),box('BACAKAN LANJUTANNYA',q['followup'],bg='#F2F4F8'),Spacer(1,9),p('Arah jawaban lanjut: '+q['followup_ideal'],'small'),Spacer(1,10),p('Tandai:  [  ] Cukup    [  ] Sebagian    [  ] Cek lagi','h3'),p('Catatan singkat: ..........................................................................','small'),p('Dasar: '+q['source']+'. Lihat Peta Sumber di akhir.','small')])
    return f

def table(rows,widths):
    t=Table([[p(x,'small') for x in row] for row in rows],colWidths=widths,repeatRows=1)
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#DEEBF0')),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,colors.HexColor('#F4F7F8')]),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),9),('RIGHTPADDING',(0,0),(-1,-1),9),('TOPPADDING',(0,0),(-1,-1),8),('BOTTOMPADDING',(0,0),(-1,-1),5)]))
    return t

def audit():
    f=[PageBreak(),Bookmark('ringkasan','Penelitian ini membahas apa?'),p('Penelitian ini membahas apa?','h1'),p('Satu molekul bisa punya beberapa karakter aroma. Penelitian ini membandingkan dua model, XGBoost dan LightGBM, untuk memprediksi label-label itu dari struktur molekul.'),p('Yang benar-benar diuji','h2'),p('Ada 6.686 molekul dan 109 label. Empat kondisi A-D diterapkan pada masing-masing algoritma, sehingga ada delapan kandidat. Pembagian data dan label dibuat sama agar perbandingan internal bisa ditelusuri.'),table([['Kondisi','Fitur','Pengaturan'],['A','Morgan 2.048 bit','Baseline, 100 pohon'],['B','Morgan + 8 deskriptor','Baseline, 100 pohon'],['C','Morgan 2.048 bit','Hasil Optuna'],['D','Morgan + 8 deskriptor','Hasil Optuna']],[58,235,186]),Spacer(1,13),p('Hasil yang perlu dipahami','h2'),p('LightGBM D dipilih berdasarkan rata-rata macro AP validasi. AP test-nya lebih tinggi daripada LightGBM B, tetapi F1 pada ambang 0,5 justru lebih rendah. Ini temuan penting, bukan angka yang perlu ditutupi.'),box('Bedakan dua hal ini','AP menilai urutan skor untuk menemukan contoh positif. F1 menilai keputusan label pada satu ambang. Jadi model terpilih tidak otomatis unggul pada semua metrik.'),p('Aplikasinya bekerja di mana?','h2'),p('Essenza di Android mengirim struktur lewat USB. Komputer lokal menjalankan RDKit dan model LightGBM asli, lalu mengembalikan skor. Prediksi baru tetap memerlukan komputer dan layanan aktif.'),PageBreak(),Bookmark('titikrawan','Bagian yang paling perlu ditanyakan'),p('Bagian yang perlu ditanyakan','h1')]
    sections=[('Test pernah dilihat sebelumnya','Pembekuan model di tahap akhir tidak menghapus informasi yang sudah dilihat. Hasil tetap disebut eksploratori; data baru diperlukan untuk penilaian yang lebih kuat.'),('Validasinya belum nested','Parameter dipilih lewat validasi pengembangan, lalu diperiksa pada lima seed. Ini belum memisahkan proses memilih parameter dan menilai hasil seperti nested CV.'),('Nol belum tentu benar-benar tidak beraroma','Nol berarti label tidak tercatat. Perbedaan prediksi dengan target belum otomatis berarti salah menurut penciuman manusia.'),('Angka rata-rata tidak mewakili semua label','Sebagian label jarang punya contoh dan hasilnya bisa tidak stabil. Kenaikan macro AP tidak berarti semua aroma membaik.'),('Skor bukan intensitas atau peluang manusia','Skor belum dikalibrasi sebagai peluang persepsi. Tampilan persen tidak berarti kekuatan, kadar, atau komposisi aroma.'),('Tes aplikasi punya cakupan sendiri','Tes UI, API, dan kesesuaian model mendukung fungsi teknis. Itu belum menjadi tes sensori, uji manfaat pengguna, atau bukti siap industri.')]
    for h,t in sections:f.extend([p(h,'h2'),p(t)])
    f.extend([p('Kelebihan yang bisa dipertahankan','h2'),p('Data dan hasil punya jejak sumber. Delapan kandidat dibandingkan pada pembagian yang sama. Keterbatasan, hasil per label, dan trade-off antarmetrik dijelaskan terbuka.')])
    facts=json.loads((PROJECT/'build/facts.json').read_text(encoding='utf-8'))
    f.extend([PageBreak(),Bookmark('hasil','Hasil delapan kandidat'),p('Hasil delapan kandidat','h1'),p('Semua angka memakai skala 0-1. AP validasi dipakai untuk memilih model. F1 di sini memakai ambang tetap 0,5. Tabel ini pegangan untuk mengecek angka, bukan daftar yang harus dihafal.')])
    for prefix,label in [('xgb','XGBoost'),('lgbm','LightGBM')]:
        rows=[['Kondisi','AP validasi','SD','AP test','AUROC test','F1 test']]
        for c in facts['candidates']:
            if not c['key'].startswith(prefix+'_'):continue
            fmt=lambda v:f'{v:.6f}'.replace('.',',')
            rows.append([c['key'][-1],fmt(c['cv_ap_mean']),fmt(c['cv_ap_sd']),fmt(c['auprc']),fmt(c['auroc']),fmt(c['macro_f1_0_5'])])
        f.extend([p(label,'h2'),table(rows,[54,85,85,85,85,85]),Spacer(1,16)])
    f.extend([box('Cara membacanya','LightGBM D dipilih karena AP validasi tertinggi. Tetapi F1 test tertinggi ada pada LightGBM B. Jadi tetap sebut metrik dan konteks saat memakai kata terbaik.'),Spacer(1,12),p('SD berasal dari lima skor seed yang memakai kumpulan molekul training yang sama. SD ini bukan bukti signifikansi dan bukan rangkuman semua sumber ketidakpastian.','small')])
    return f

def prep():
    f=[PageBreak(),Bookmark('persiapan','Catatan untuk Marvel'),p('Catatan untuk Marvel','h1'),p('Tidak perlu menghafal seluruh kalimat. Pakai urutan: keputusan, alasan, bukti, lalu batasnya.'),box('Contoh jawaban pendek','"Saya memilih LightGBM D berdasarkan AP validasi. Nilainya 0,299731. Tapi pada ambang 0,5, F1 LightGBM B lebih tinggi. Jadi pilihan saya mengikuti kriteria AP, bukan berarti D terbaik pada semua ukuran."'),Spacer(1,15),p('Enam hal yang wajib bisa kamu jelaskan','h2')]
    for s in ['Ceritakan alur 13.337 baris menjadi 6.686 molekul, lalu 109 label. Bedakan baris, molekul, kelompok, dan label.','Gambar proses split kelompok dan jelaskan apa yang belum dicegahnya.','Gambar urutan rata-rata validasi: lima fold, 109 label, lalu lima seed.','Jelaskan beda AP, F1, accuracy, dan skor yang belum dikalibrasi.','Jelaskan kenapa tambahan fitur/tuning bisa menaikkan AP tetapi menurunkan F1.','Gambar batas HP dan komputer. Jelaskan prediksi baru, riwayat, serta kebutuhan koneksi.']:f.append(p('[  ] '+s,'check'))
    f.extend([p('Saat belum tahu jawabannya','h2'),p('Sebut bagian yang memang belum diuji. Contoh: "Pengaruh tiap deskriptor belum saya pisahkan. Eksperimen saya menilai paket delapan fitur." Setelah itu, jelaskan pengujian yang diperlukan, tanpa menyebutnya sudah dilakukan.'),PageBreak(),Bookmark('angka','Angka pegangan'),p('Angka pegangan','h1'),p('Tidak perlu menghafal semua enam desimal. Yang penting tahu metriknya, data yang dinilai, dan apa pembandingnya.'),table([['Bagian','Nilai'],['Data akhir','6.686 molekul; 5.363 kelompok; 109 label'],['Pembagian data','5.353 training; 1.333 test'],['Fitur','2.048 bit Morgan; B/D ditambah 8 menjadi 2.056'],['Validasi','5 fold per label; 5 seed: 7, 21, 42, 84, 100'],['LightGBM D - AP validasi','0,299731; SD 0,001360'],['LightGBM D - test','AP 0,310531; AUROC 0,842985; F1 0,293156'],['LightGBM B - test','AP 0,296380; F1 0,320721'],['Aturan keputusan','Threshold tetap 0,5'],['Batas waktu Optuna','8 jam per studi; batas operasional, bukan durasi optimal teori'],['Kesesuaian model tersimpan','34 input; 3.706 skor; selisih maksimum 0 pada uji itu']],[185,294]),Spacer(1,15),p('Setelah satu sesi latihan','h2'),p('Minta teman menyebut tiga bagian yang belum jelas. Perbaiki cara menjelaskan bagian itu, lalu ulangi pertanyaan dengan kata-katamu sendiri. Jangan hanya menghafal kunci.'),p('Cukup catat: ID pertanyaan, bagian yang belum tepat, dan sumber yang perlu kamu baca lagi.')])
    return f

def sources():
    f=[PageBreak(),Bookmark('sumber','Peta Sumber'),p('Peta Sumber','h1'),p('Teman penguji tidak wajib membuka sumber ini saat latihan. Kodenya dipakai kalau ada jawaban yang ingin dicek lagi. Nama bab dipakai karena nomor halaman laporan bisa berubah.'),table([['Kode','Tempat mengecek'],['L1','Bab I: masalah, tujuan, dan batas penelitian'],['L2','Bab II: teori dan penelitian terdahulu'],['L3','Bab III: metode, split, fitur, tuning, dan evaluasi'],['L4','Bab IV: hasil, aplikasi, pengujian, dan keterbatasan'],['L5','Bab V: simpulan dan saran'],['L6','Lampiran rincian evaluasi'],['K1-K3','Dataset beku, fitur v7, dan hasil delapan kandidat'],['K4-K7','Kode validasi, training, konfigurasi, dan metrik'],['A1-A3','Aturan frontend aktif, dokumen migrasi, dan bukti kesesuaian model']],[86,393]),Spacer(1,16),p('Lokasi sumber asli','h2')]
    links=[('Laporan LaTeX utama',r'C:/Users/ACER/Documents/Marvel/Skripsi/Laporan Skripsi/2521_skripsi_Marvel_Kevin_Nathanael'),('Kode dan hasil ML',r'C:/Users/ACER/Documents/Marvel/Skripsi/Project Skripsi/Perfume-MultiLabel-Classifier'),('Aplikasi dan API aktif',r'C:/Users/ACER/Documents/Marvel/Skripsi/Project Skripsi/Essenza_Frontend'),('Peta sumber rinci di paket ini',str(PROJECT/'materi/05_Peta_Sumber.md').replace('\\','/'))]
    for label,target in links:
        url='file:///'+target.replace(' ','%20')
        f.append(Paragraph('<link href="'+html.escape(url,quote=True)+'" color="#117C80">'+html.escape(label)+'</link>',styles['body']))
    f.extend([p('Batas pemeriksaan','h2'),p('Versi ini menyederhanakan materi yang sudah diperiksa sebelumnya. Tidak ada training, tuning, inferensi baru, atau pengujian HP baru. Istilah dan angka mengikuti sumber paket; teks rinci versi sebelumnya tetap disimpan.'),p('Kalau kunci masih terasa kurang jelas, tandai dulu lalu cocokkan dengan bagian sumbernya. Jangan menganggap checklist ini menggantikan penilaian dosen atau bukti penelitian.')])
    return f

slide_notes=[
('Judul dan identitas','Buka dengan masalahnya: satu molekul bisa punya beberapa aroma. Setelah itu, sebut bahwa kamu membandingkan dua algoritma dan menerapkan model terpilih lewat Essenza.'),
('Tantangan klasifikasi aroma','Tekankan tiga hal: satu molekul bisa multi-label, istilah antarsumber berbeda, dan label tidak seimbang. Sasaran model adalah catatan dataset, belum tes penciuman baru.'),
('Posisi terhadap studi terdahulu','Jelaskan perbedaannya dari Suh: kamu menggabungkan Morgan dan delapan deskriptor serta membandingkan baseline dengan Optuna. Jangan menyebut ini pertama di dunia.'),
('Rumusan masalah dan tujuan','Sebut dua tujuan: menerapkan pipeline kedua algoritma dan membandingkan kinerjanya pada kondisi fitur serta optimasi yang berbeda. Hasil eksperimen harus kembali menjawab dua tujuan itu.'),
('Cakupan penelitian','Tegaskan satu molekul dengan struktur diketahui. Campuran parfum, intensitas, keamanan, dan stabilitas formula belum diuji. Skor juga belum menjadi peluang persepsi manusia yang terkalibrasi.'),
('Alur penelitian','Ikuti diagram: kurasi, kelompok dan split, tuning C/D, validasi berulang, lalu pelatihan ulang dan test. Urutan akhir ini tetap tidak menghapus riwayat akses test sebelumnya.'),
('Kurasi lima sumber','Bedakan baris dan molekul. Dari 13.337 baris, 11.777 diterima, lalu digabung menjadi 6.686 molekul unik. Rekaman struktur sama digabung bersama labelnya.'),
('Seleksi label','Dari 184 istilah, 109 lolos syarat minimal 30 positif dan dua negatif pada training. Nol berarti label tidak tercatat. Alias dan kelengkapan anotasi tetap punya keterbatasan.'),
('Representasi molekul','Morgan radius 2 menghasilkan 2.048 bit pola struktur. Tambahan delapan deskriptor membuat total 2.056 fitur. Ada kemungkinan collision dan fitur Morgan tidak memasukkan kiralitas.'),
('Kelompok dan split','Struktur tanpa stereokimia sama atau Morgan historis 1.024 identik membentuk kelompok. Hasilnya 5.353 training dan 1.333 test. Semua kemiripan struktur belum tentu terpisah.'),
('Delapan kandidat','Terangkan A/B sebagai baseline dan C/D sebagai hasil Optuna. B/D menambahkan deskriptor. Tiap algoritma punya empat kondisi; lihat juga parameter mana yang benar-benar tetap.'),
('Model dan pembobotan','Satu label punya satu model biner. Bobot kelas dihitung hanya dari bagian training yang dipakai. Pendekatan ini tidak belajar hubungan antarlabel secara langsung.'),
('Optuna','Satu trial mencoba satu set parameter untuk 109 label dan lima fold: 545 fitting jika selesai. Delapan jam adalah batas operasional; bukan bukti konfigurasi paling optimal.'),
('Validasi dan seleksi','Jelaskan urutan rata-rata: lima fold, 109 label, lalu lima seed. Setelah kandidat dipilih berdasarkan AP validasi, model dilatih ulang pada seluruh training untuk test.'),
('Pilihan LightGBM D','Mean AP validasi D adalah 0,299731, sedangkan XGBoost D 0,296959. Selisihnya 0,002772. Ini ranking yang diamati; belum ada uji signifikansi.'),
('Hasil test','Jelaskan metrik sesuai fungsinya. AP dan AUROC memakai skor; precision, recall, dan F1 di sini memakai ambang 0,5. Jangan menyebut D unggul pada semua ukuran.'),
('AP naik, F1 turun','Bandingkan LightGBM D dan B. AP test naik dari 0,296380 ke 0,310531, tetapi F1 turun dari 0,320721 ke 0,293156. Tujuan ranking dan keputusan memang berbeda.'),
('Fitur dan optimasi','Tambahan fitur/tuning menaikkan rata-rata AP pada kontras yang dibahas, tetapi F1 bisa turun. D-C LightGBM juga mengubah parameter, jadi tidak memisahkan efek fitur sepenuhnya.'),
('Kurva jumlah pohon','Sumbu mendatarnya jumlah pohon. Training bisa terus naik saat validasi menurun. Kurva ini diagnostik; tidak memakai test dan tidak dipakai memilih ulang jumlah pohon final.'),
('Hasil tiap label','Baca AP bersama jumlah positif. Contohnya popcorn hanya punya tiga positif test. Rata-rata macro naik belum berarti semua label membaik atau sama stabilnya.'),
('Perbandingan dengan Suh','Data, label, split, dan pengaturannya berbeda. Kesetaraan AUPRC Suh dengan AP penelitian ini belum dipastikan. Tabel lintas studi memberi konteks, bukan bukti lebih unggul.'),
('Arsitektur Essenza','Ikuti alur HP mengirim satu SMILES ke komputer. RDKit dan LightGBM asli berjalan di komputer; Android menampilkan skor dan menyimpan hasil. Prediksi baru perlu layanan aktif.'),
('Pemilihan struktur','Rumus C2H6O bisa merujuk struktur berbeda, jadi pengguna perlu memilih. Angka Ethereal 95,3 persen di contoh adalah skor model, bukan peluang penciuman yang sudah terverifikasi.'),
('Bukti implementasi','Pisahkan uji kesesuaian model, tes UI/API, dan contoh HP. Bukti 34 input dengan 3.706 skor identik mendukung kesesuaian pada uji tersebut; bukan akurasi aroma 100 persen.'),
('Keterbatasan dan arah lanjut','Sebut akses test, validasi belum nested, anotasi belum lengkap, dan konflik fitur. Prioritaskan data baru, perbaikan evaluasi, peninjauan anotasi, serta uji pengguna.'),
('Simpulan','Tutup dengan tujuan dan temuan: implementasi serta perbandingan berhasil dikerjakan; D dipilih lewat AP validasi; AP dan F1 menunjukkan trade-off. Hasil tetap eksploratori.'),
('Cadangan: mean dan SD','Pakai kalau ditanya variasi seed. SD sampel memakai ddof=1 dan hanya merangkum variasi pembagian yang diperiksa. Test bukan bagian dari rata-rata lima seed itu.'),
('Cadangan: parameter Optuna','Tunjukkan parameter dari hasil yang tersimpan. XGBoost C/D kebetulan sama, LightGBM C/D berbeda. Jangan menyamakan jumlah pohon dengan kapasitas yang sepenuhnya setara.'),
('Cadangan: ruang pencarian','Rentang parameter adalah keputusan eksperimen. Jelaskan batasnya dan tunjukkan bahwa baseline tidak seluruhnya berada dalam ruang tuning. Tuning tidak menjamin semua metrik membaik.'),
('Cadangan: definisi metrik','Macro F1 dihitung per label lalu dirata-ratakan. F1 dari gabungan TP/FP/FN adalah micro. Mengubah ambang mengubah keputusan, tetapi tidak mengubah AP jika skor tetap.'),
('Cadangan: confusion matrix','Total pasangan molekul-label adalah 1.333 kali 109, yaitu 145.297. TN mendominasi pada data jarang positif. FP belum otomatis kesalahan persepsi karena nol hanya tidak tercatat.'),
('Cadangan: kurva XGBoost','Jelaskan perbedaan puncak validasi kurva A dan D. Model D tetap memakai jumlah pohon hasil optimasi; kurva tambahan tidak memicu pemilihan ulang.'),
('Cadangan: referensi','Daftar ini rujukan ringkas; sumber rinci ada di skripsi dan peta sumber. Jangan menambahkan klaim literatur yang belum kamu cek hanya untuk memperkuat jawaban.')]

def notes():
    f=[]
    for start in range(0,len(slide_notes),5):
        f.extend([PageBreak(),Bookmark('slide'+str(start+1),'Catatan presentasi '+str(start+1)+'-'+str(min(start+5,33))),p('Pegangan saat presentasi','h1'),p('Slide 1-26 utama; slide 27-33 cadangan. Ini inti yang bisa kamu jelaskan dengan kata-katamu sendiri.','small')])
        for i,(title,text) in enumerate(slide_notes[start:start+5],start+1):f.extend([p(f'Slide {i}. {title}','h2'),p(text),Spacer(1,5)])
    return f

def build(filename,group=None):
    selected=questions if group is None else [q for q in questions if q['id'].startswith(f'P{group}-')]
    story=intro(group)
    if group is None:story.extend(audit())
    for q in selected:story.extend(question_page(q))
    if group is None:story.extend(prep());story.extend(notes())
    story.extend(sources())
    out=OUT/filename
    SimpleDocTemplate(str(out),pagesize=A4,leftMargin=58,rightMargin=58,topMargin=58,bottomMargin=58,title='Simulasi Sidang - '+('Panduan Lengkap' if group is None else 'Penguji '+str(group)),author='Marvel Kevin Nathanael',pageCompression=1).build(story,onFirstPage=footer,onLaterPages=footer)
    pdf=PdfReader(out); alltext='\n'.join(pg.extract_text() for pg in pdf.pages)
    assert all(q['question'][:35] in alltext for q in selected)
    card_pages=[]
    for i,page in enumerate(pdf.pages):
        text=page.extract_text()
        ids=re.findall(r'P[12]-\d{2}\s*/',text)
        if ids:
            assert len(ids)==1,(filename,i,ids)
            assert 'Arah jawaban lanjut:' in text and 'Dasar:' in text,(filename,i,'split question')
            card_pages.append(i+1)
    assert len(card_pages)==len(selected)
    return dict(file=filename,pages=len(pdf.pages),questions=len(selected),question_pages=card_pages,sha256=hashlib.sha256(out.read_bytes()).hexdigest())

results=[build('Panduan_Sidang_Lengkap.pdf'),build('Simulasi_Penguji_1.pdf',1),build('Simulasi_Penguji_2.pdf',2)]
for g in [1,2]:
    rows=[f'# Pegangan Teman Penguji {g}\n\nVersi santai dan sopan - 18 November 2026.\n\nBacakan pertanyaan, cocokkan inti jawaban, lalu gunakan lanjutan jika perlu. Tidak perlu menilai sendiri bagian teknis yang belum kamu pahami; tandai untuk dicek.\n']
    for q in questions:
        if not q['id'].startswith(f'P{g}-'):continue
        rows.extend([f"## {q['id']} - {q['level']}\n",f"**Bacakan:** {q['question']}\n",f"**Maksudnya:** {q['explanation']}\n",'**Pegangan jawaban (tidak dibacakan):**\n',*['- [ ] '+s for s in q['ideal']],f"\n**Kapan lanjut:** {q['when']}\n",f"**Bacakan lanjutannya:** {q['followup']}\n",f"**Arah jawaban lanjut:** {q['followup_ideal']}\n",f"**Dasar:** {q['source']}.\n"])
    (OUT/f'0{g+1}_Simulasi_Orang_{g}.md').write_text('\n'.join(rows),encoding='utf-8')
(OUT/'pdf_checks.json').write_text(json.dumps(results,indent=2),encoding='utf-8')
print(json.dumps(results,indent=2))

from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from html.parser import HTMLParser
import json, hashlib, re
from xml.etree import ElementTree as ET

root=Path(__file__).resolve().parents[1]
out=root/'materi'
ppt=root/'presentasi/Simulasi_Sidang_Marvel_20261117_v2.pptx'

reader=out/'Panduan_Simulasi.html'
t=reader.read_text(encoding='utf-8')
t=t.replace('<a href="#sumber">Sumber</a></nav>','<a href="#sumber">Sumber</a><a href="#alur">Alur slide</a></nav>')
if 'Buka PowerPoint simulasi' not in t:
    t=t.replace('</header><nav>','<p><a style="color:#f3d8a0" href="../presentasi/Simulasi_Sidang_Marvel_20261117_v2.pptx">Buka PowerPoint simulasi</a></p></header><nav>')
reader.write_text(t,encoding='utf-8')

sources=out/'05_Peta_Sumber.md'
st=sources.read_text(encoding='utf-8')
if '## Sumber titik learning curve' not in st:
    st=st.replace('## Bukti aplikasi','## Sumber titik learning curve\n\n[Ringkasan diagnostik asli](<C:/Users/ACER/Documents/ChatGPT/Project Skripsi/Learning_Curve_Kampus/learning_curve_hasil/learning_curve_hasil/learning_curve_summary.json>) menyediakan titik yang digunakan grafik laporan. Grafik slide memakai titik aktual dari sumber ini. Endpoint delapan kandidat dicocokkan dengan AP validasi seed 42. Grafik merupakan diagnostik tersimpan, bukan training baru.\n\n## Bukti aplikasi')
sources.write_text(st,encoding='utf-8')

class ReaderParser(HTMLParser):
    def __init__(self):super().__init__();self.ids=[];self.sections=[];self.questions=0;self.details=0;self.local=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a:self.ids.append(a['id'])
        if tag=='section':self.sections.append(a.get('id'))
        if a.get('class')=='question':self.questions+=1
        if tag=='details':self.details+=1;assert 'open' not in a
        if tag=='a' and a.get('href','').startswith('#'):self.local.append(a['href'][1:])
parser=ReaderParser();parser.feed(t)
assert len(parser.ids)==len(set(parser.ids))
assert parser.questions==parser.details==60
assert all(x in parser.ids for x in parser.local)
q=json.loads((root/'build/questions.json').read_text(encoding='utf-8'))
assert len(q['penguji1'])==len(q['penguji2'])==30
for group in q.values():
    for item in group:
        assert len(item['ideal'])==3
        assert all(item[k] for k in ['question','explanation','followup','source'])

with ZipFile(ppt) as z:
    media=[i for i in z.infolist() if '/media/' in i.filename]
    assert len(media)==2 and all(i.file_size>1000 for i in media)
    assert sum(1 for n in z.namelist() if re.fullmatch('ppt/notesSlides/notesSlide[0-9]+.xml',n))==33
    assert sum(1 for n in z.namelist() if re.fullmatch(r'ppt/(?:slides/)?charts/chart[0-9]+\.xml',n))==9
    slide_text=' '.join(z.read(f'ppt/slides/slide{i}.xml').decode('utf-8-sig') for i in range(1,34))
    slide_text+=' '.join(z.read(n).decode('utf-8-sig') for n in z.namelist() if re.fullmatch(r'ppt/notesSlides/notesSlide[0-9]+\.xml',n))
    for value in ['0,299731','0,001360','0,310531','0,293156','0,320721','6.686','5.353','1.333']:
        assert value in slide_text,value

intro='''PAKET SIMULASI SIDANG SKRIPSI
Marvel Kevin Nathanael — 17 November 2026

1. Buka materi/Panduan_Simulasi.html melalui browser lokal untuk membaca semua materi.
   Jawaban pertanyaan dapat dibuka/tutup, dicari, dan difilter menurut tingkat.
2. Buka presentasi/Simulasi_Sidang_Marvel_20261117_v2.pptx.
   Slide 1–26 utama. Slide 27–33 cadangan tersembunyi saat slide show.
   Catatan pembicara ada di PowerPoint serta materi/06_Alur_Presentasi.md.
3. Orang 1 memakai materi/02_Simulasi_Orang_1.md.
   Orang 2 memakai materi/03_Simulasi_Orang_2.md.
   Masing-masing berisi 30 pertanyaan, inti jawaban, penjelasan, dan lanjutan.
4. Mulai dari 00_Mulai_di_Sini.md dan 01_Audit_Skripsi.md.

Semua teks juga tersedia dalam Markdown yang dapat dibuka pada editor teks.
Materi berbasis naskah aktif dan bukti tersimpan. Sumber penelitian tidak diubah.
Hasil tetap eksploratori sesuai batas akses test, validasi, dan anotasi pada laporan.
'''
(root/'MULAI_DI_SINI.txt').write_text(intro,encoding='utf-8')
zip_path=root/'Paket_Simulasi_Sidang_Marvel_20261117.zip'
with ZipFile(zip_path,'w',ZIP_DEFLATED) as z:
    z.write(root/'MULAI_DI_SINI.txt','MULAI_DI_SINI.txt')
    for f in sorted(out.iterdir()):
        if f.is_file():z.write(f,'materi/'+f.name)
    z.write(ppt,'presentasi/'+ppt.name)
with ZipFile(zip_path) as z:
    assert z.testzip() is None
manifest={'files':{str(f.relative_to(root)):{'bytes':f.stat().st_size,'sha256':hashlib.sha256(f.read_bytes()).hexdigest()} for f in [ppt,zip_path,*out.iterdir()] if f.is_file()},
    'checks':{'questions':60,'ideal_points_per_question':3,'html_details_initially_closed':60,'pptx_slides':33,'hidden_backup_slides':7,'embedded_screenshots':2,'native_charts':9},
    'limits':['No native PowerPoint application test','Headless browser visual check unavailable in sandbox; HTML structure and script syntax checked','Source report was not recompiled']}
(root/'build/delivery-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({'zip_bytes':zip_path.stat().st_size,'pptx_bytes':ppt.stat().st_size,**manifest['checks']},indent=2))

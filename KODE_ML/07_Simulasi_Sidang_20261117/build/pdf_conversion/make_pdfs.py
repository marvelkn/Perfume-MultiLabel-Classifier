from pathlib import Path
import re, html, json, hashlib
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle, KeepTogether
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[2] if (Path(__file__).resolve().parents[2]/'materi').exists() else Path(r'C:\Users\ACER\Documents\ChatGPT\Project Skripsi\output\simulasi_sidang_20261117')
OUT = ROOT/'pdf'
OUT.mkdir(exist_ok=True)
for name, file in [('Arial','arial.ttf'),('Arial-Bold','arialbd.ttf'),('Arial-Italic','ariali.ttf'),('Arial-BoldItalic','arialbi.ttf')]:
    pdfmetrics.registerFont(TTFont(name,str(Path('C:/Windows/Fonts')/file)))
pdfmetrics.registerFontFamily('Arial',normal='Arial',bold='Arial-Bold',italic='Arial-Italic',boldItalic='Arial-BoldItalic')
styles=getSampleStyleSheet()
for key in ['Normal','BodyText','Title','Heading1','Heading2','Heading3']:
    styles[key].fontName='Arial'
styles['BodyText'].fontSize=10
styles['BodyText'].leading=14.5
styles['BodyText'].spaceAfter=7
for key,size in [('Heading1',21),('Heading2',14),('Heading3',11.5)]:
    styles[key].fontName='Arial-Bold';styles[key].fontSize=size; styles[key].leading=size*1.3
    styles[key].textColor=colors.HexColor('#173C53');styles[key].spaceBefore=12;styles[key].spaceAfter=8
styles.add(ParagraphStyle(name='Cell',fontName='Arial',fontSize=8.1,leading=11,spaceAfter=0))
styles.add(ParagraphStyle(name='BulletCustom',parent=styles['BodyText'],leftIndent=13,firstLineIndent=-10))
styles.add(ParagraphStyle(name='Cover',parent=styles['Title'],fontName='Arial-Bold',fontSize=29,leading=36,textColor=colors.HexColor('#173C53'),alignment=TA_CENTER))

def inline(s):
    s=s.replace('–','-').replace('—','-').replace('−','-').replace('\u2011','-')
    links=[]
    def save_link(m):
        target=m[2].strip('<>')
        if re.match(r'^[A-Z]:/',target): target='file:///'+target
        links.append('<link href="'+html.escape(target.replace(' ','%20'),quote=True)+'" color="#28566B">'+html.escape(m[1])+'</link>')
        return 'LINKTOKEN'+str(len(links)-1)+'END'
    s=re.sub(r'\[([^\]]+)\]\((<[^>]+>|[^)]+)\)',save_link,s)
    s=s.replace('Lihat 05_Peta_Sumber.md.','Lihat bagian Peta Sumber.')
    s=html.escape(s)
    s=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',s)
    s=re.sub(r'`([^`]+)`',r'<font color="#28566B">\1</font>',s)
    for n,link in enumerate(links):s=s.replace('LINKTOKEN'+str(n)+'END',link)
    return s

def para(s,sty='BodyText'): return Paragraph(inline(s),styles[sty])

def parse(text):
    lines=text.splitlines(); flow=[]; i=0
    while i<len(lines):
        s=lines[i].strip()
        if not s: i+=1;continue
        if s.startswith('|'):
            rows=[]
            while i<len(lines) and lines[i].strip().startswith('|'):
                cells=[x.strip() for x in lines[i].strip().strip('|').split('|')]
                if not all(re.fullmatch(r'[:\- ]+',x) for x in cells):rows.append(cells)
                i+=1
            n=len(rows[0]); width=483
            weights=([1.05,2.2,2.4] if n==3 else [1.1,2,2.1,2] if n==4 else [1]*n)
            if n==2:weights=[1,2.2]
            data=[[para(('**'+c+'**') if k==0 else c,'Cell') for c in row] for k,row in enumerate(rows)]
            table=Table(data,colWidths=[width*w/sum(weights) for w in weights],repeatRows=1,hAlign='LEFT')
            table.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#E4EEF3')),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),6),('RIGHTPADDING',(0,0),(-1,-1),6),('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),7),('LINEBELOW',(0,0),(-1,0),.8,colors.HexColor('#7496AA')),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,colors.HexColor('#F5F7F8')]),('LINEBELOW',(0,1),(-1,-1),.3,colors.HexColor('#D8E0E5'))]))
            flow.extend([table,Spacer(1,10)]);continue
        m=re.match(r'^(#{1,3})\s+(.+)',s)
        if m:
            flow.append(para(m[2],'Heading'+str(len(m[1])))); i+=1;continue
        if s.startswith('- '): flow.append(para('- '+s[2:],'BulletCustom'));i+=1;continue
        if re.match(r'^\d+\. ',s):flow.append(para(s,'BulletCustom'));i+=1;continue
        parts=[s];i+=1
        while i<len(lines) and lines[i].strip() and not re.match(r'^(#|\||- |\d+\. )',lines[i].strip()):
            parts.append(lines[i].strip());i+=1
        flow.append(para(' '.join(parts)))
    return flow

def footer(canvas,doc):
    canvas.setStrokeColor(colors.HexColor('#C8D7E0'));canvas.line(56,40,539,40)
    canvas.setFont('Arial',8);canvas.setFillColor(colors.HexColor('#587080'))
    canvas.drawString(56,27,'SIMULASI SIDANG | Marvel Kevin Nathanael | 17 November 2026')
    canvas.drawRightString(539,27,str(doc.page))

files=sorted((ROOT/'materi').glob('*.md'))
def build(name,title,selected):
    story=[Spacer(1,105),para('PERSIAPAN SIDANG SKRIPSI','Heading2'),Paragraph(title,styles['Cover']),Spacer(1,25),para('Marvel Kevin Nathanael'),para('Klasifikasi multi-label aroma satu molekul'),para('17 November 2026'),Spacer(1,25),para('Berbasis naskah aktif dan artefak tersimpan. Poin jawaban digunakan untuk memahami alasan dan bukti, bukan sebagai teks hafalan.'),Spacer(1,15),para('Isi dokumen','Heading2')]
    for path in selected:story.append(para(path.read_text(encoding='utf-8').splitlines()[0].lstrip('# ')))
    if 'Penguji' in title:story.append(para('Bacakan pertanyaan utama lebih dahulu. Poin jawaban dan penjelasan adalah pegangan penguji. Setiap kode sumber dijelaskan pada bagian Peta Sumber.'))
    for path in selected:
        story.append(PageBreak())
        text=path.read_text(encoding='utf-8')
        # Keep each complete question on the same page for comfortable oral practice.
        chunks=re.split(r'(?=^### P[12]-\d+\.|^## Tingkat)',text,flags=re.M)
        pending=[]
        for j,chunk in enumerate(chunks):
            parsed=parse(chunk)
            if chunk.startswith('## Tingkat'):pending=parsed;continue
            if re.match(r'^### P[12]-\d+\.',chunk):
                story.append(KeepTogether(pending+parsed));pending=[]
            else:story.extend(parsed)
        story.extend(pending)
    target=OUT/name
    SimpleDocTemplate(str(target),pagesize=A4,rightMargin=56,leftMargin=56,topMargin=48,bottomMargin=57,title=title,author='Marvel Kevin Nathanael',pageCompression=1).build(story,onFirstPage=footer,onLaterPages=footer)
    reader=PdfReader(target); text='\n'.join(p.extract_text() for p in reader.pages)
    expected=60 if 'Lengkap' in name else 30
    ids=set(re.findall(r'P[12]-\d{2}\.',text))
    assert len(ids)==expected,(name,len(ids))
    assert all(p.extract_text().strip() for p in reader.pages)
    return {'file':name,'pages':len(reader.pages),'questions':len(ids),'sha256':hashlib.sha256(target.read_bytes()).hexdigest()}

results=[build('Panduan_Sidang_Lengkap.pdf','Panduan Lengkap Simulasi Sidang',files),build('Simulasi_Penguji_1.pdf','Paket Penguji 1',[files[0],files[2],files[5]]),build('Simulasi_Penguji_2.pdf','Paket Penguji 2',[files[0],files[3],files[5]])]
(Path(__file__).parent/'pdf_checks.json').write_text(json.dumps(results,indent=2),encoding='utf-8')
print(json.dumps(results,indent=2))

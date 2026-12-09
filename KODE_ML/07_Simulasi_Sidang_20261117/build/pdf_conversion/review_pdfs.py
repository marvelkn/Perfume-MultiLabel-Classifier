from pathlib import Path
import pypdfium2 as pdfium
from PIL import Image, ImageDraw
import pdfplumber,json
root=Path(__file__).resolve().parents[2]/'pdf'
if not root.exists():root=Path(r'C:\Users\ACER\Documents\ChatGPT\Project Skripsi\output\simulasi_sidang_20261117\pdf')
out=Path(__file__).parent/'render';out.mkdir(exist_ok=True)
checks=[]
for f in root.glob('*.pdf'):
    doc=pdfium.PdfDocument(f); thumbs=[]
    for i,p in enumerate(doc):
        im=p.render(scale=.70).to_pil().convert('RGB');thumbs.append(im)
        if f.name.startswith('Panduan') and i in [3,4,7,12,18,30,43,47]:
            p.render(scale=1.5).to_pil().save(out/f'page_{i+1:02}.png')
    for start in range(0,len(thumbs),12):
        sheet=Image.new('RGB',(3*440,4*625),'#b7c2ca');draw=ImageDraw.Draw(sheet)
        for j,im in enumerate(thumbs[start:start+12]):
            x=(j%3)*440;y=(j//3)*625;sheet.paste(im,(x+10,y+22));draw.text((x+10,y+5),str(start+j+1),fill='black')
        sheet.save(out/f'{f.stem}_{start//12+1}.jpg',quality=88)
    bad=[]
    with pdfplumber.open(f) as pdf:
        for i,p in enumerate(pdf.pages):
            for c in p.chars:
                if c['x0']<48 or c['x1']>p.width-47 or c['top']<35 or c['bottom']>p.height-17:
                    bad.append({'page':i+1,'char':c['text'],'x':c['x0'],'top':c['top']})
    checks.append({'file':f.name,'pages_rendered':len(thumbs),'out_of_bounds_chars':bad[:20]})
(Path(__file__).parent/'layout_checks.json').write_text(json.dumps(checks,indent=2),encoding='utf-8')
print(json.dumps(checks,indent=2))

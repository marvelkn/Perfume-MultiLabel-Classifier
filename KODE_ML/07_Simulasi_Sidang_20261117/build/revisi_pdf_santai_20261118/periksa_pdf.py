from pathlib import Path
import pypdfium2 as pdfium
import pdfplumber,json,re
from PIL import Image,ImageDraw
root=Path(__file__).resolve().parent
out=root/'render';out.mkdir(exist_ok=True)
results=[]
for f in (root/'hasil').glob('*.pdf'):
    doc=pdfium.PdfDocument(f);thumbs=[]
    for i,page in enumerate(doc):
        im=page.render(scale=.60).to_pil().convert('RGB');thumbs.append(im)
        if (f.stem=='Simulasi_Penguji_1' and i in [1,3,26]) or (f.stem=='Simulasi_Penguji_2' and i in [3,23,33]) or (f.stem=='Panduan_Sidang_Lengkap' and i in [3,67,73]):
            page.render(scale=1.3).to_pil().save(out/f'{f.stem}_{i+1:02}.png')
    if f.stem=='Panduan_Sidang_Lengkap':
        for start in range(0,len(thumbs),12):
            sheet=Image.new('RGB',(3*380,4*530),'#bccbd0');draw=ImageDraw.Draw(sheet)
            for j,im in enumerate(thumbs[start:start+12]):
                x=(j%3)*380;y=(j//3)*530;sheet.paste(im,(x+10,y+20));draw.text((x+10,y+5),str(start+j+1),fill='black')
            sheet.save(out/f'contact_{start//12+1:02}.jpg',quality=87)
    issues=[]
    with pdfplumber.open(f) as pdf:
        for i,page in enumerate(pdf.pages):
            for char in page.chars:
                if char['x0']<50 or char['x1']>page.width-48 or char['top']<15 or char['bottom']>page.height-17:
                    issues.append({'page':i+1,'char':char['text'],'x':char['x0'],'y':char['top']})
    assert not issues,(f.name,issues[:5])
    results.append({'file':f.name,'rendered_pages':len(thumbs),'out_of_bounds':len(issues)})
(root/'hasil/layout_checks.json').write_text(json.dumps(results,indent=2),encoding='utf-8')
print(json.dumps(results,indent=2))

"""แปลง PDF เป็นภาพหน้า hi/lo และ meta.json (สารบัญ + ข้อความทุกหน้า) สำหรับ eFlipbook
ใช้: python3 pdf_to_pages.py input.pdf site/   (ต้องมี pymupdf)"""
import sys, os, json, pymupdf
src, out = sys.argv[1], sys.argv[2]
os.makedirs(f'{out}/hi', exist_ok=True); os.makedirs(f'{out}/lo', exist_ok=True)
d = pymupdf.open(src)
for i, p in enumerate(d, 1):
    for sub, w in (('hi', 1240), ('lo', 300)):
        pix = p.get_pixmap(matrix=pymupdf.Matrix(w / p.rect.width, w / p.rect.width), alpha=False)
        pix.save(f'{out}/{sub}/{i:03d}.jpg', jpg_quality=82 if sub == 'hi' else 70)
meta = {'toc': [[lv, t, pg] for lv, t, pg in d.get_toc()], 'text': [p.get_text() for p in d]}
json.dump(meta, open(f'{out}/meta.json', 'w'), ensure_ascii=False)
print(len(d), 'pages')


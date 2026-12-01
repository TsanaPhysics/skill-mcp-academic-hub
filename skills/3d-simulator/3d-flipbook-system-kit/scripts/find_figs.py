"""หาตำแหน่งภาพประกอบจากคำบรรยาย "ภาพที่ x.y" + เส้นวาด/รูปเหนือคำบรรยาย แล้วครอปภาพตรวจ
ใช้: python3 find_figs.py input.pdf figs/   → figs/figs.json, figs/f{เลขภาพ}.png
ตรวจภาพครอปทุกภาพด้วยตา ถ้ากรอบผิด (เช่นกินข้อความ) ให้แก้ area ด้วยมือ"""
import sys, os, re, json, pymupdf
src, out = sys.argv[1], sys.argv[2]; os.makedirs(out, exist_ok=True)
d = pymupdf.open(src); res = []
for pi, p in enumerate(d, 1):
    for b in p.get_text('blocks'):
        m = re.match(r'\s*ภาพที่\s*([\d.]+)', b[4])
        if not m: continue
        cap = pymupdf.Rect(b[:4])
        rs = [r['rect'] for r in p.get_drawings() if r['rect'].y1 <= cap.y0 + 2 and r['rect'].y0 > cap.y0 - 260]
        rs += [pymupdf.Rect(i['bbox']) for i in p.get_image_info() if i['bbox'][3] <= cap.y0 + 2]
        # ตัดชิ้นที่ห่างจากคำบรรยายเกินช่องว่างใหญ่ (กันกินกล่องข้อความด้านบน)
        rs.sort(key=lambda r: -r.y1); keep = []; top = cap.y0
        for r in rs:
            if r.y1 < top - 30: break
            keep.append(r); top = min(top, r.y0)
        if not keep: continue
        a = keep[0]
        for r in keep[1:]: a |= r
        a = [round(v) for v in a]
        p.get_pixmap(clip=pymupdf.Rect(a), matrix=pymupdf.Matrix(2, 2)).save(f'{out}/f{m.group(1).rstrip(".")}.png')
        res.append({'fig': m.group(1).rstrip('.'), 'page': pi, 'cap': [round(v) for v in cap], 'area': a, 'pw': p.rect.width, 'ph': p.rect.height, 'text': b[4].replace('\n', '')[:120]})
json.dump(res, open(f'{out}/figs.json', 'w'), ensure_ascii=False, indent=1)
for f in res: print(f['fig'], f['page'], f['area'])


"""แปลงกรอบภาพ (หน่วยจุด PDF) เป็นตำแหน่ง pop บนแผ่นกระดาษ: leaf, spread, ด้าน, จุดกึ่งกลาง (มม.)
หน้า PDF เลขคู่ = หน้าขวา (หน้า front ของแผ่น n/2) เลขคี่ = หน้าซ้าย (หลังของแผ่น (n-1)/2), spread = floor((n+1)/2)
ใช้: python3 fig_to_pop.py figs/figs.json [W=150] [D=212]"""
import sys, json
F = json.load(open(sys.argv[1])); W = float(sys.argv[2]) if len(sys.argv) > 2 else 150; D = float(sys.argv[3]) if len(sys.argv) > 3 else 212
for f in F:
    a, n = f['area'], f['page']; back = n % 2 == 1
    x = (a[0] + a[2]) / 2 / f['pw'] * W; y = (a[1] + a[3]) / 2 / f['ph'] * D
    print(f"{f['fig']}: addPop('{f['fig']}', {n}, {a})  → {'ซ้าย' if back else 'ขวา'} leaf {(n-1)//2 if back else n//2} spread {(n+1)//2} x {x:.1f} y {y:.1f} มม. กว้าง {(a[2]-a[0])/f['pw']*W:.0f} มม.")


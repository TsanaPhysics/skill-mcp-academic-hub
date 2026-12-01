---
name: 3d-flipbook-system-kit
description: สถาปัตยกรรมและวิศวกรรมระบบ eFlipbook 3D สามมิติเสมือนจริงมาตรฐาน Every Joule และ RBRU Digital Agri-Physics แปลงไฟล์ตำรา PDF สู่หนังสือ 3D พลิกหน้ากระดาษจำลองความโค้งงอตามหลักฟิสิกส์ (Dynamic Dual-Leaf Curvature), ระบบตรวจจับและฝังโมเดล 3D Pop-Up บนหน้าหนังสือ (Three.js), พื้นผิว LOD 2 ชั้น, และระบบ Bundle เป็นไฟล์เดี่ยว
---

# 3D Flipbook System Kit (สถาปัตยกรรมระบบตำราและคู่มือ 3D พลิกหน้าเสมือนจริง)

วิศวกรรมระบบ **eFlipbook 3 มิติขั้นสูง** ที่พัฒนาโดย **ผศ.ดร.ชีวะ ทัศนา (มรภ.รำไพพรรณี)** ตามแนวทาง Every Joule สำหรับการสร้างตำราเรียน เอกสารคำสอน และคู่มือปฏิบัติการเสมือนจริง (Virtual Lab) ที่สามารถเปิดอ่าน พลิกหน้าโค้งงออย่างสมจริง และมีโมเดล 3D โต้ตอบได้ลอยขึ้นมาจากภาพประกอบในหนังสือ

---

## 1. โครงสร้างสถาปัตยกรรมระบบ (System Architecture)

```
[ เอกสารต้นฉบับ PDF / PPTX ]
             │
             ▼
   [ 1. pdf_to_pages.py ]
   ├── สกัดข้อความ & สารบัญ (meta.json)
   ├── สร้างพื้นผิว lo/ (300px สำหรับหนังสือ 3D)
   └── สร้างพื้นผิว hi/ (1240px สำหรับอ่านแบบ Reader ซูมลึก)
             │
             ▼
   [ 2. find_figs.py ] ──────► สกัดกรอบพิกัดรูปภาพ (Figure Detection)
             │
             ▼
   [ 3. fig_to_pop.py ] ─────► แปลงพิกัดภาพเป็น 3D Page Anchor (s, zc, w, h)
             │
             ▼
   [ 4. 3D Engine (Three.js) ]
   ├── leaves.js  : จำลองความโค้งงอกระดาษ (Dual-Leaf BufferGeometry + Simpson Rule)
   ├── reader.js  : ระบบอ่านขยายความละเอียดสูง (Hi-Res Overlay Reader & Pinch-to-zoom)
   ├── pops.js    : ระบบโมเดล 3D Pop-Up ลอยเหนือภาพประกอบพร้อมแผงควบคุม
   └── reader UI  : Capsule Navigation, Progress Bar, Responsive Framing
             │
             ▼
   [ 5. build.py ] ──────────► Inlining WOFF2 Fonts + Assets เป็น Single-File HTML
             │
             ▼
   [ 6. Playwright QA ] ─────► ตรวจสอบ Headless WebGL (SwiftShader) 100% Zero-Error
```

---

## 2. ฟิสิกส์และคณิตศาสตร์การดัดโค้งของแผ่นกระดาษ (Dual-Leaf Curvature)

ระบบใช้ `THREE.BufferGeometry` ชนิด `DynamicDrawUsage` คำนวณความโค้งงอตามสมการฟิสิกส์:

### 2.1 มิติและตาข่ายจุดยอด (Mesh Discretization)
- ความกว้างกระดาษ $W = 150 \text{ mm}$, ความสูง $D = 212 \text{ mm}$ (สัดส่วน $\approx 1:\sqrt{2}$ ตามมาตรฐาน ISO 216 / A5)
- จำนวนแผ่น (Leaves): $N = \lceil (NP - 1) / 2 \rceil + 2$
- ความละเอียดกริด: $NS = 48$ ส่วนตามความกว้าง, $NZ = 14$ ส่วนตามแนวตั้ง
- การกระจายจุดยอด $SS[k]$ แบบไม่เป็นเชิงเส้น (Non-linear Spacing) เพื่อให้บริเวณขอบสันหนังสือและขอบนอกมีความโค้งงอเนียนตา:
  $$SS[k] = W \left(0.3 \cdot \frac{k}{NS} + 0.7 \cdot \left(\frac{k}{NS}\right)^2\right)$$

### 2.2 สมการมุมสัมผัสและการหน่วงเชิงมุม (Angular Curl & Lag)
มุมสัมผัส $\theta(s, z_n)$ ณ ตำแหน่งความยาวตามผิว $s$ และพิกัดความลึกแบบนอร์มัล $z_n \in [-1, 1]$:
$$q(s) = \begin{cases} \left(1 - \frac{s}{LROOT}\right)^2 & s < LROOT \\ 0 & s \ge LROOT \end{cases}$$
$$\theta(s, z_n) = (1 - t) \alpha_R q(s) + t (\pi - \alpha_L q(s)) - \text{curl} \cdot \sin(\pi t) \cdot \left(\frac{s}{W}\right)^{1.6} \cdot (1 + 0.35 z_n)$$

### 2.3 การอินทิเกรตพิกัด 3 มิติด้วยกฎซิมป์สัน (Simpson's Rule Integration)
พิกัด $(x, y)$ บนพื้นผิวของกระดาษคำนวณจากการอินทิเกรตความยาวส่วนโค้ง:
$$x(s) = \int_0^s \cos(\theta(u)) \, du, \quad y(s) = \int_0^s \sin(\theta(u)) \, du$$
โดยคำนวณผ่านกฎของซิมป์สันในแต่ละช่วงย่อย $[s_0, s_1]$:
$$\Delta x \approx \frac{\Delta s}{6} \left(\cos \theta(s_0) + 4 \cos \theta\left(\frac{s_0 + s_1}{2}\right) + \cos \theta(s_1)\right)$$

### 2.4 กฎเหล็ก: การป้องกันปึกกระดาษบังหน้าหนังสือ (Paper Stack Clipping Prevention)
สำหรับหนังสือเล่มหนา (เช่น 100–300 หน้า) จะต้องปรับแต่งค่าใน 2 จุดสำคัญเสมอ:
1. **การขยายขอบเขตมุมยก $\alpha$ ใน `ALPHA`**:
   ค่าขอบเขตบน `hi` ในการค้นหาแบบทวิภาค (Binary Search) ต้องตั้งค่าไม่ต่ำกว่า `2.4` (แทนที่ค่าเดิม `1.5`) เพื่อรองรับความหนาปึกหนังสือที่สูงเกิน 12 มม.
   ```javascript
   let lo = 0, hi = 2.4; for (let it = 0; it < 40; it++) { const m = (lo + hi) / 2; rise(m) < h ? lo = m : hi = m; }
   ```
2. **การผูกความสูงของกล่องปึกกระดาษ (`blockR` / `blockL`) กับความสูงจริงของหน้ากระดาษ**:
   กล่องปึกกระดาษจำลองความหนาใต้หน้ากระดาษ **ต้องอยู่ต่ำกว่าหน้ากระดาษบนสุดเสมอ 0.35 มม.** โดยอ่านค่า $y$ จากจุดยอดจริงของแผ่นบนสุด:
   ```javascript
   const leafY_R = topR < N ? leaves[topR].ys[NS] : 0, leafY_L = topL >= 0 ? leaves[topL].ys[NS] : 0;
   const hRt = topR < N ? Math.max(0, leafY_R - .35) : 0, hLt = topL >= 0 ? Math.max(0, leafY_L - .35) : 0, bw = W - LROOT - 1;
   ```

---

## 3. ระบบเชื่อมพิกัด 3D Pop-Up กับหน้าหนังสือ (`pageToWorld`)

โมเดล 3 มิติ (เช่น โพรงวัตถุดำ, เครื่องเซนตริฟิวจ์, เครื่องวัด pH, ดาวฤกษ์) ถูกผูกเข้ากับพิกัดบนหน้ากระดาษด้วยฟังก์ชัน `pageToWorld(L, s, zc)`:
- $s \in [0, W]$: ระยะห่างจากสันหนังสือ
- $zc \in [0, D]$: ระยะห่างจากขอบบนกระดาษ
- คืนค่าพิกัดในโลก 3 มิติ $\{x, y, z\}$ และมุมเอียง $\alpha$ เพื่อให้โมเดล 3D ยึดติดแน่นกับแผ่นกระดาษ แม้ในขณะที่กระดาษกำลังพลิกโค้งงอ!

```javascript
function addPop(fig, page, area, title) {
  // สร้างและยึดวัตถุ 3 มิติเข้ากับจุดกึ่งกลางของกรอบรูปภาพในหน้าหนังสือ
  ...
}
```

### 3.1 สถาปัตยกรรมโมเดล 3D บุคคลและอวตารโฮโลแกรม (Neural 3D Avatar Standee)
สำหรับการนำภาพ 2 มิติของบุคคล (เช่น ปกหน้าหรือภาพแนะนำผู้แต่ง) มาทำเป็น 3D:
1. **การสกัดฉากหลังด้วย Neural Matting**:
   * ใช้ Apple Vision Framework (`VNGenerateForegroundInstanceMaskRequest`) สกัดภาพบุคคลให้ได้พื้นหลังโปร่งใสระดับพิกเซล คมชัดทุกเส้นผมและเสื้อผ้า ปราศจากขยะข้อความหรือสีพื้นหลัง
2. **การสร้างโครงสร้าง 3D ใน Three.js**:
   * **ห้าม** ใช้ชิ้นส่วนเรขาคณิตหยาบ (เช่น กรวยจมูก `labCone` หรือทรงกลมศีรษะ) วางซ้อนทับทะลุออกมาจาก Mesh เพราะจะทำให้ใบหน้าบิดเบี้ยวผิดรูป
   * ใช้ **Anatomical Curved Mesh** โดยดัดความโค้งมนระดับนุ่มนวลธรรมชาติ ($Z \in [2.5, 3.5]$ หน่วย)
   * ใช้เทคนิค **Dual-Layer Acrylic Standee**: มีแผ่นหน้า (Front Plate) สะท้อนแสง PBR และแผ่นหลัง (Back Plate) เปล่งแสงเรืองรองโฮโลแกรม (Cyan Holographic Rim)

---

## 4. การเชื่อมต่อกับ Blender MCP Server (`blender-3d`)

ระบบสามารถเชื่อมต่อกับโปรแกรม Blender 5.x บนเครื่องผ่าน `blender-3d` MCP Server:
- **`generate_3d`**: แปลงภาพเป็น 3D Mesh ผ่านโมเดล AI (Meshy, Tripo, Hunyuan3D) ในท่า A-Pose/T-Pose
- **`execute_blender_code`**: รัน Python `bpy` เพื่อจัดแสงสตูดิโอ 3 ทิศทาง (Key, Fill, Rim Light), ปรับความหนา 3D Standee (Solidify & Bevel Modifier), และเรนเดอร์ภาพโปรดักชันความละเอียดสูง
- **`look`**: แคปหน้าต่าง 3D Viewport ในมุมมองกล้องหรือมุมมองสามมิติเพื่อตรวจสอบผลลัพธ์แบบเรียลไทม์

---

## 5. ไปป์ไลน์การจัดเตรียมทรัพยากร (Asset Pipeline)

### ขั้นตอนที่ 1: การแปลง PDF สู่ภาพและข้อความ (`pdf_to_pages.py`)
```bash
python3 scripts/pdf_to_pages.py input_book.pdf
```
- สร้างไดเรกทอรี `lo/` (300px) สำหรับเป็น Texture หนังสือ 3 มิติ
- สร้างไดเรกทอรี `hi/` (1240px) สำหรับระบบอ่านขยาย (Reader Mode)
- สร้าง `meta.json` บันทึกข้อความทั้งหมดสำหรับระบบค้นหา (Full-text Search) และโครงสร้างสารบัญ (TOC)

### ขั้นตอนที่ 2: การตรวจจับตำแหน่งภาพประกอบ (`find_figs.py`)
```bash
python3 scripts/find_figs.py
```
- ใช้ PyMuPDF / OpenCV ตรวจหากรอบภาพ ภาพวาด หรือตารางที่ต้องการแปลงเป็น 3D

### ขั้นตอนที่ 3: แมปพิกัดสู่ 3D Pop-Up (`fig_to_pop.py`)
```bash
python3 scripts/fig_to_pop.py
```
- แปลงพิกัดพิกเซลเป็นพิกัดกระดาษ $(s, zc, w, h)$ และสร้างสคริปต์ลงทะเบียนใน `pops.js`

### ขั้นตอนที่ 4: การรวมไฟล์เดี่ยว (`build.py`)
```bash
python3 build.py
```
- ผนวก HTML, CSS, JavaScript, ฟอนต์ WOFF2 และ Texture ให้กลายเป็นไฟล์ `.html` ไฟล์เดียวที่พร้อมเปิดใช้งานบนเบราว์เซอร์ 100% โดยไม่ต้องพึ่งพาเซิร์ฟเวอร์ภายนอก

---

## 6. การทดสอบอัตโนมัติระดับ E2E ด้วย Headless WebGL (Playwright)

ใช้สถาปัตยกรรมจาก `Qa Example.js`:
- รัน Chromium พร้อมแฟล็ก SwiftShader:
  ```javascript
  const browser = await chromium.launch({
    args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist']
  });
  ```
- ทดสอบการพลิกหน้าผ่าน `window.__book.goTo(spreadIndex)`
- ตรวจจับปฏิสัมพันธ์ปุ่มควบคุม การเปิด/ปิดฝาตู้ การตั้งค่าอุณหภูมิ/ความเร็วรอบ
- ถ่ายภาพสกรีนช็อตยืนยันผลลัพธ์ในแต่ละขั้นตอน

---

## 7. การกำกับมุมกล้องระดับภาพยนตร์ 11 รูปแบบ (Cinematic Camera Choreography: 01-11)

ระบบรองรับการกำกับการเคลื่อนกล้องทั้งในระดับ Three.js WebGL Controller และการเขียน Prompt สร้างสื่อวิดีโอ AI (Runway Gen-3, Luma Dream Machine, Sora, Veo):
1. **`/filmlook`**: กำหนดสุนทรียะฟิล์ม 35mm, เกรนธรรมชาติ, แสงนุ่มนวล และระยะชัดตื้น (DoF)
2. **`/skyview`**: มุมกล้องโดรนบินสูงมองภาพกว้างเปิดฉาก (Aerial Establishing View)
3. **`/tightframe`**: ซูมประชิดเจาะลึกเฉพาะจุดสำคัญ เช่น รูเข็มโพรงวัตถุดำ สเกลเครื่องมือวัด
4. **`/vastview`**: มุมกว้างจัดแสดงสเกลความยิ่งใหญ่ของหนังสือและโต๊ะทดลองทั้งฉาก
5. **`/circleshot`**: กล้องโคจรรอบวัตถุ 180°–360° แบบรักษาระยะห่างและความสูงคงที่
6. **`/pushin`**: ดอลลี่เข้าหาวัตถุป๊อปอัป 3D อย่างช้าๆ เพิ่มความตื่นตาในการเรียนรู้
7. **`/pullback`**: ดอลลี่ถอยหลังเพื่อเปิดเผยภาพรวมหลังทำแบบทดสอบ POE สำเร็จ
8. **`/followshot`**: แทร็กกิ้งด้านข้างติดตามการวิ่งของลำแสงหรืออนุภาคโฟตอน
9. **`/timestretch`**: สโลว์โมชัน 50% เพื่อสังเกตฟิสิกส์การสั่นของคลื่นแม่เหล็กไฟฟ้าอย่างละเอียด
10. **`/fastforward`**: ไทม์แลปส์เร่งการเปลี่ยนแปลงของอุณหภูมิและการหมุนของดาวฤกษ์
11. **`/hypershot`**: พุ่งทะยานไปข้างหน้าแบบไฮเปอร์แลปส์สร้างความตื่นเต้นช่วงเปลี่ยนบท

# E2E QA Testing & Single-File Bundler Specification (Phy4MicroB)

เอกสารมาตรฐานด้านการบิลด์ไฟล์เดี่ยว (Single-File Standalone HTML) และระบบทดสอบคุณภาพอัตโนมัติ (Headless Playwright E2E with SwiftShader) สำหรับตำรา 3D Interactive Book

---

## 1. Single-File Bundler Architecture (`build.py`)

### 1.1 วัตถุประสงค์
เพื่อแปลงตำรา 3D Interactive Book จากไฟล์ซอร์ส (`book.src.html`) ให้กลายเป็น **ไฟล์เดี่ยวสมบูรณ์ (100% Standalone Self-Contained HTML)** ที่สามารถเปิดอ่านแบบ Offline ได้ทันทีโดยไม่ต้องพึ่งพา Font CDN ภายนอก และแสดงผลตัวอักษรภาษาไทย-อังกฤษได้อย่างถูกต้องสวยงาม

### 1.2 สเปกการฝังฟอนต์ Base64
ฟอนต์ถูกแปลงเป็น Base64 Data URI และแยกช่วง Unicode (Unicode-Range) อย่างเคร่งครัด:

```python
import base64, sys

fs = 'node_modules/@fontsource/'
# ช่วงรหัสอักษรไทย (Thai Unicode Range)
TH = 'U+02D7, U+0303, U+0331, U+0E01-0E5B, U+200C-200D, U+25CC'
# ช่วงรหัสอักษรละติน (Latin Unicode Range)
LA = 'U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+0304, U+0308, U+0329, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD'

css = []
# ตระกูลฟอนต์ Sarabun และ Noto Serif Thai พร้อมน้ำหนักที่รองรับ
for fam, slug, ws in [
    ('Sarabun', 'sarabun', [400, 600, 700]),
    ('Noto Serif Thai', 'noto-serif-thai', [600, 700])
]:
    for w in ws:
        for sub, rng in [('thai', TH), ('latin', LA)]:
            b = base64.b64encode(open(f'{fs}{slug}/files/{slug}-{sub}-{w}-normal.woff2', 'rb').read()).decode()
            css.append(f'@font-face{{font-family:"{fam}";font-style:normal;font-weight:{w};font-display:block;src:url(data:font/woff2;base64,{b}) format("woff2");unicode-range:{rng}}}')

# แทนที่ placeholder /*FONTS*/ ในไฟล์ HTML ต้นฉบับ
s = open(sys.argv[2] if len(sys.argv) > 2 else 'book.src.html', encoding='utf-8').read().replace('/*FONTS*/', '\n'.join(css))
open(sys.argv[1], 'w', encoding='utf-8').write(s)
```

### 1.3 ข้อดีในเชิงการศึกษา
1. **Zero Network Latency:** ไม่มีปัญหาฟอนต์กระพริบ (FOUT - Flash of Unstyled Text) หรือโหลดฟอนต์ไม่ติดเมื่อเน็ตช้า
2. **Offline Classrooms:** นักศึกษาและอาจารย์สามารถเปิดไฟล์ `.html` เดียวบนเบราว์เซอร์ใดก็ได้ แม้อยู่ในห้องแล็บที่ไม่มีสัญญาณอินเทอร์เน็ต
3. **Portability:** แจกจ่ายผ่าน Flash Drive, Google Classroom หรือ Moodle ได้ง่าย

---

## 2. Headless Playwright E2E & SwiftShader QA Suite (`Qa Example.js`)

### 2.1 วัตถุประสงค์
ควบคุมคุณภาพการทำงานของ 3D Book ใน CI/CD หรือสภาพแวดล้อม Headless บนเซิร์ฟเวอร์ที่ไม่มี GPU กายภาพ โดยจำลองพฤติกรรมผู้ใช้จริง (User Interactions), ตรวจจับบั๊กการคำนวณฟิสิกส์, และจับภาพหน้าจอ (Screenshots) ในแต่ละสถานะ

### 2.2 โครงสร้างและเทคนิคสำคัญ

#### 1) ซอฟต์แวร์เรนเดอร์ WebGL บนเครื่องที่ไม่มีการ์ดจอ (Software WebGL via SwiftShader)
```javascript
const b = await chromium.launch({
    args: [
        '--use-gl=angle',
        '--use-angle=swiftshader',
        '--enable-unsafe-swiftshader',
        '--ignore-gpu-blocklist'
    ]
});
```
- บังคับให้ Chromium ใช้ **Google SwiftShader** ซึ่งเป็น CPU-based Vulkan/OpenGL ES implementation
- ช่วยให้ Three.js รันได้ 100% โดยไม่ล่ม (No WebGL Context Lost) บน Docker, GitHub Actions หรือ Headless Linux

#### 2) การดักเส้นทาง CDN (Local Network Routing/Interception)
```javascript
await pg.route('https://cdn.jsdelivr.net/**', r => r.fulfill({
    path: '/path/to/local/node_modules/three/build/three.module.js',
    contentType: 'application/javascript'
}));
```
- สกัดกั้นการโหลดสคริปต์จาก CDN แล้วส่งไฟล์ท้องถิ่นให้ทันที ป้องกันปัญหา Test Flakiness จากเน็ตเวิร์กภายนอก

#### 3) การรอ Global Engine Hook (`window.__book`)
```javascript
await pg.goto('file:///path/to/book.html');
await pg.waitForFunction(() => window.__book, null, { timeout: 30000 });
```
- เปิดให้ชุดทดสอบสามารถเรียกใช้ API ควบคุมหนังสือได้โดยตรง เช่น `window.__book.goTo(chapterNumber)`

#### 4) การทดสอบกลไกฟิสิกส์และการโต้ตอบ (Physics Simulation Testing)
ตัวอย่างการทดสอบระบบสมดุลแรงหนีศูนย์กลางของเครื่องปั่นเหวี่ยง (Centrifuge Balance Test):
1. **ทดสอบกรณีใส่หลอดไม่สมดุล (Unbalanced Failure):**
   - ใส่หลอด A ในช่อง 0, B ในช่อง 3, C ในช่อง 1
   - ปิดฝา (`#lid`), กดเริ่มหมุน (`#go5`)
   - ระบบ 3D จำลองการแกว่งสั่น (Wobble) $\to$ จับภาพหน้าจอ `c4wobble.png`
   - ตรวจสอบข้อความแจ้งเตือน `#msgB` ว่ารายงานความไม่สมดุลถูกต้อง
2. **ทดสอบกรณีปรับสมดุลสำเร็จ (Balanced Recovery):**
   - กรอกมวลหลอดถ่วงน้ำหนัก 15g (`#balm`), กดสร้างหลอดถ่วง (`#mkbal`)
   - ใส่หลอดถ่วงในช่องตรงข้าม (ช่อง 4)
   - ปิดฝาและเริ่มหมุนอีกครั้ง $\to$ ตรวจสอบข้อความแจ้งผ่านเกณฑ์และจับภาพ `c4pass.png`
3. **ทดสอบการตั้งโปรโตคอลการปั่น (Protocol Calibration Test):**
   - ปรับความเร็วรอบ (RPM), เวลาปั่น (Time), อุณหภูมิ (Temperature), ระบบ Pre-cooling
   - ตรวจสอบค่าที่หน้าปัดดิจิทัล (`#c_spd`, `#c_tim`, `#c_tmp`)
   - รอ 16 วินาทีจนปั่นเสร็จ $\to$ ตรวจสอบข้อความรายงานการตกตะกอน `#msgC` และจับภาพ `c5done.png`

#### 5) การตรวจสอบ Console Error Logs
```javascript
console.log(logs.filter(l => !l.includes('GPU stall')).join('\n'));
```
- ดักฟังเหตุการณ์ `console` และ `pageerror` ทั้งหมด เพื่อให้มั่นใจว่าไม่มี JavaScript Uncaught Exception หรือ Shader Compilation Warning ใด ๆ เกิดขึ้นระหว่างการใช้งานจริง


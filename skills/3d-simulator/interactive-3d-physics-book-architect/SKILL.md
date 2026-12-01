---
name: interactive-3d-physics-book-architect
description: >-
  สถาปัตยกรรมตำราและบทเรียนฟิสิกส์/วิทยาศาสตร์ 3D Pop-Up เสมือนจริงสไตล์ Every Joule (Phy4MicroB):
  ลายเส้นหมึก 3D Ink Drawing ยกตัวลอยจากหน้ากระดาษ, กระแสพลังงานและตัวแปรเรืองแสง (Glowing Stores & Flows),
  ระบบขวดโหลแก้ว 8 ช่อง, แผ่นพับกระดาษเฉลย (Lift-the-flap), แถบควบคุมใต้เล่ม, การแปลภาษาไทย (Sarabun/Charm),
  และการสร้างบทเรียนใหม่สำหรับหัวข้อฟิสิกส์และจุลชีววิทยา
---

# Interactive 3D Physics Book Architect (Phy4MicroB Edition)

คู่มือและข้อกำหนดสถาปัตยกรรมระดับ Masterclass สำหรับออกแบบและพัฒนาบทเรียนฟิสิกส์และวิทยาศาสตร์ 3D Pop-Up Book เสมือนจริง โดยนำสถาปัตยกรรม **Every Joule** มาปรับแต่งเป็นอัตลักษณ์ **Phy4MicroB** (ฟิสิกส์สำหรับจุลชีววิทยา มรภ.รำไพพรรณี)

---

## 1. ผังโครงสร้างบทเรียน 10 บท (Physics for Microbiology Curriculum)

| บทที่ | ชื่อบทเรียนภาษาไทย | หัวข้อหลัก | การประยุกต์ใช้ในจุลชีววิทยา | โมเดล 3D Pop-Up ประจำบท |
|:---:|:---|:---|:---|:---|
| **1** | **แหล่งกักเก็บพลังงาน** | Energy Stores | การจ่ายสารไมโครปิเปตต์ & งานกล | หอคอยแมว, จักรยาน, สปริง, กาแฟร้อน, ถ่าน AA, แม่เหล็ก, ลูกโป่ง, ดวงอาทิตย์ |
| **2** | **การเคลื่อนที่และแรงหนีศูนย์** | Up & Down / Centrifugation | การปั่นเหวี่ยงแยกตะกอนแบคทีเรีย | รางโค้งลูกเหล็ก, เครื่องปั่นเหวี่ยง Centrifuge, หลอดทดลอง Microcentrifuge |
| **3** | **ความยืดหยุ่นและแรงเฉือน** | Stretch & Launch / Shear | เมมเบรนกรองเชื้อ & ผนังเซลล์ | สปริงยิงส่ง, แผ่นเยื่อกรองไนลอน, โมเลกุลสารรับแรงเฉือน |
| **4** | **การกระดอนและการสูญเสียพลังงาน**| Bouncing Motion | การตกกระทบของละอองสารแขวนลอย | ลูกบอลยาง, พื้นผิวเคลือบสารต่างชนิด, เวกเตอร์โมเมนตัม |
| **5** | **การถ่ายเทความร้อนและอุณหพลศาสตร์**| Heating & Sterilization | ตู้อบลมร้อน & หม้อนึ่งฆ่าเชื้อ Autoclave | แผ่นนำความร้อน, สปอร์แบคทีเรีย, กราฟการตายด้วยความร้อน |
| **6** | **กำลังและอัตราการทำงาน** | Power & Work Rate | กำลังงานปั๊มรีดสายยาง (Peristaltic Pump) | มอเตอร์สองระดับความเร็ว, เครื่องวัดวัตต์ (W) ดิจิทัล |
| **7** | **ประสิทธิภาพพลังงานและแสง** | Efficiency & Optics | หลอดไฟยูวีฆ่าเชื้อ (UV Germicidal Lamp) | หลอดไส้เทียบกับ LED/UV, การสูญเสียเป็นความร้อน |
| **8** | **ระบบพลังงานชีวภาพ** | Bio-Power Systems | การหมักก๊าซชีวภาพ & เซลล์เชื้อเพลิงจุลินทรีย์ | ถังหมักแอนแอโรบิก, ขั้วไฟฟ้าชีวภาพ MFC |
| **9** | **พลังงานในสิ่งมีชีวิต** | Bio-energetics | เมแทบอลิซึมและการใช้ ATP ของเซลล์ | โมเลกุล ATP/ADP, การเผาผลาญกลูโคส, ไมโทคอนเดรีย |
| **10**| **กฎการอนุรักษ์พลังงาน** | Conservation of Energy | สมดุลพลังงานและมวลในระบบนิเวศจุลินทรีย์ | แผนผัง Sankey Diagram 3 มิติ, ระบบปิดควบคุมสภาวะ |

---

## 2. ขั้นตอนการสร้างบทเรียนสำหรับหัวข้อใหม่ (Workflow)

```mermaid
flowchart TD
    A["1. คัดลอกโฟลเดอร์ต้นแบบ<br/>(cp -r every_joule_lesson1 every_joule_lessonX)"] --> B["2. กำหนดข้อมูลบทเรียนใน<br/>assets/index-*.js (K Array)"]
    B --> C["3. กำหนดโมเดล 3D และตัวแปรใน<br/>assets/stores-*.js (tt, dt, marginLines)"]
    C --> D["4. ปรับหน้าปกและสารบัญใน<br/>assets/main-*.js (oi, m, zr, rt)"]
    D --> E["5. ตรวจสอบอัตลักษณ์ Phy4MicroB<br/>(index.html & loader animation)"]
    E --> F["6. ทดสอบบน Local Apache/XAMPP<br/>(http://localhost/.../every_joule_lessonX/)"]
```

### ขั้นที่ 1: คัดลอกโครงสร้าง
```bash
cp -r /Applications/XAMPP/xamppfiles/htdocs/physics4microbioloy2027/virtual_lab/every_joule_lesson1 \
      /Applications/XAMPP/xamppfiles/htdocs/physics4microbioloy2027/virtual_lab/every_joule_lesson2
```

### ขั้นที่ 2: แก้ไขข้อมูลใน `assets/index-*.js` (ออบเจกต์ `K[0]`)
1. **ชื่อและหัวเรื่อง:**
   - `title`: `"ชื่อบทเรียนภาษาไทย"`
   - `runningHead`: `"ชื่อหัวกระดาษภาษาไทย"`
   - `figure`: `"คำบรรยายภาพจำลอง 3 มิติ"`
2. **คำอธิบายและสูตร:**
   - `explanation`: `["ประโยคที่ 1", "ประโยคที่ 2"]`
   - `equation`: กำหนดคำแปลสูตรใน `words` เช่น `"แรงสู่ศูนย์กลาง = มวล × ความเร็วเชิงมุม² × รัศมี"`
3. **วงจรการเรียนรู้ (Pedagogical Loop):**
   - `keywords`: อาเรย์คำสำคัญที่ดึงจากพจนานุกรม `J`
   - `predict`: คำถามทำนายผล 3 ตัวเลือก พร้อมเฉลย `answer` (0, 1 หรือ 2)
   - `explain`: คำอธิบายทฤษฎีหลังเปิดแผ่นพับ 3D
   - `tryHint`: คำแนะนำการทดลอง
   - `challenge`: ภารกิจสำหรับรับตราประทับ

### ขั้นที่ 3: ปรับแต่งโมเดล 3D และขวดโหลใน `assets/stores-*.js`
- **ป้ายโหลแก้ว `tt`:** ปรับชื่อภาษาไทยใน `name` เช่น `name: "Centripetal (สู่ศูนย์กลาง)"`
- **วัตถุ 3D `dt`:** กำหนดวัตถุที่สามารถคลิกสัมผัสได้
- **สมการลายมือที่ขอบกระดาษ:** ปรับแต่งในฟังก์ชัน `marginLines()` ให้แสดงผลการคำนวณสด

### ขั้นที่ 4: รันสคริปต์อัตโนมัติ (Automated Localizer)
รันสคริปต์ที่เตรียมไว้เพื่ออัปเดตฟอนต์ไทยและอัตลักษณ์แบรนด์ทั้งหมด:
```bash
python3 /Applications/XAMPP/xamppfiles/htdocs/physics4microbioloy2027/virtual_lab/scripts/localize_every_joule_chapter.py \
        /Applications/XAMPP/xamppfiles/htdocs/physics4microbioloy2027/virtual_lab/every_joule_lesson2
```

---

## 3. มาตรฐานอัตลักษณ์แบรนด์ (Phy4MicroB Branding Specification)

1. **แอนิเมชันเปิดเล่ม (Opening Loader Animation):**
   - คำที่เขียน: **`Phy4MicroB`** (10 ตัวอักษร)
   - จุดบนตัวอักษร **`i`** ในคำว่า `Micro` มีลูกแก้วพลังงานตกกระทบและเปล่งประกายสีประจำแหล่งกักเก็บพลังงาน:
     ```html
     <div class="ta" role="img" aria-label="Phy4MicroB"><i>P</i><i>h</i><i>y</i><i>4</i><i>M</i><i class="ii"><b>ı</b><span class="drop"></span></i><i>c</i><i>r</i><i>o</i><i>B</i></div>
     ```
   - คลาส CSS: `#loader .ta .ii b { animation: write .16s .80s linear forwards; }`
2. **หน้าปกหนังสือกดลายฟอยล์ทอง 3D (Embossed Gold Foil Cover):**
   - ชื่อหนังสือ: `ฟิสิกส์สำหรับจุลชีววิทยา` (ขนาดฟอนต์ 13.5px เพื่อความพอดีในกรอบ)
   - คำโปรย: `Physics for Microbiology · RBRU 2027` (ขนาด 5px)
3. **ป้ายลิขสิทธิ์ (Footer Copyright):**
   - `© 2026-2027 Phy4MicroB · มรภ.รำไพพรรณี`
4. **ปุ่มเชื่อมโยงกลับสู่ระบบหลัก:**
   - ปุ่มลอยมุมบนซ้าย: `← กลับสู่ E-Flipbook 3D (RBRU)` ลิงก์ไปยัง `../eflipbook_3d.html`

---

## 4. สถาปัตยกรรมตัวจำลองการหมุนและการปั่นเหวี่ยง (Interactive Rotational Simulator Engine)

เพื่อให้โมเดลเครื่องมือกลหมุน (เช่น Centrifuge, Motor, Mixer) หมุนได้อย่างสมจริงและมองเห็นได้ชัดเจนโดยไม่เกิดปัญหาภาพลวงตากระตุก/หยุดนิ่ง (Stroboscopic Wagon-Wheel Effect):

1. **การสร้างความไม่สมมาตรเชิงทัศน์ (Visual Asymmetry):**
   - จัดหลอดทดลองเป็นคู่สมดุล 180° ด้วยสีฝาที่แตกต่างกัน (แดง น้ำเงิน ส้ม) สลับกับช่องเบ้าเปล่าสีเข้ม เพื่อให้สายตาสามารถจับการเคลื่อนที่ของการหมุนได้ชัดเจนทุกเฟรม
   - มีเครื่องหมาย Index Notch และขีดบอกตำแหน่งหมายเลข 1 บนหัวโรเตอร์
   - เชื่อมชุดเส้นหมึก (`rotorPen`) เข้ากับ `rotorGroup` ผ่าน `s.addLines(rotorPen, rotorGroup)` เพื่อให้ลายเส้นและแกนหมุน 3D หมุนไปพร้อมกับเมช
2. **การปรับจูนความเร็วการหมุนเชิงทัศน์ (Visual RPM Tuning):**
   - ปรับอัตราการหมุนสำหรับ 60 FPS: `const revPerSec = 1.2 + (currentRPM / 12000) * 10.5;`
   - ป้องกันไม่ให้มุมหมุนต่อเฟรมตรงกับตัวคูณขององศาระหว่างหลอด (เช่น 30° หรือ 90°)
3. **ระบบจำลองการตกตะกอน (Dynamic Sedimentation):**
   - ความสูงของก้อนตะกอน (Pellet) ที่ก้นหลอดคำนวณตามกฎของสโตกส์และแรงเหวี่ยงหนีศูนย์ โดยค่อย ๆ ก่อตัวขึ้นจาก 0% ถึง 100% พร้อมสารละลายใสส่วนบน (Supernatant)
4. **กลไกฝานิรภัยและระบบเสียงสังเคราะห์ (Safety Lid & Web Audio):**
   - ฝาปิดอัตโนมัติเมื่อเริ่มปั่นเหวี่ยงและเปิดเมื่อเครื่องหยุด
   - สังเคราะห์เสียงมอเตอร์ไร้แปรงถ่าน (Brushless Motor Hum) ด้วย Web Audio API ออสซิลเลเตอร์ที่ปรับความถี่ตามความเร็วรอบจริง

---

## 5. สถาปัตยกรรมการบิลด์ไฟล์เดี่ยวแบบสมบูรณ์ (Single-File Standalone HTML Bundler)

เพื่อให้ตำรา 3D Interactive Book สามารถทำงานแบบออฟไลน์ 100% โดยไม่ต้องพึ่งพาอินเทอร์เน็ตหรือ Font CDN ภายนอก และลดปัญหาตัวอักษรไทยกระพริบ (FOUT):

1. **สคริปต์ตัวอย่าง `build.py`:**
   - แปลงไฟล์ฟอนต์ WOFF2 จาก `@fontsource/sarabun` และ `@fontsource/noto-serif-thai` (น้ำหนัก 400, 600, 700) เป็น **Base64 Data URI**
   - แยกช่วง Unicode (`unicode-range`) ชัดเจนระหว่างกลุ่มภาษาไทย (`U+02D7, U+0303, U+0331, U+0E01-0E5B, U+200C-200D, U+25CC`) และละตินสากล
   - ฝังแทนที่มาร์กเกอร์ `/*FONTS*/` ในไฟล์แม่แบบ `book.src.html` แล้วบันทึกเป็นไฟล์ HTML เดี่ยวสมบูรณ์
2. **การใช้งาน:**
   ```bash
   python3 build.py dist/2026-10-30-centrifuge-3d-book.html book.src.html
   ```

---

## 6. ระบบทดสอบอัตโนมัติและการควบคุมคุณภาพ E2E 3D (Headless Playwright & SwiftShader QA)

เพื่อรับประกันว่าโมเดล 3D, การจำลองฟิสิกส์ และปฏิสัมพันธ์ของผู้เรียนทำงานได้อย่างถูกต้องโดยไม่มี Error หรือบั๊กกราฟิก:

1. **การรัน WebGL บน Headless Server ด้วย SwiftShader (`Qa Example.js`):**
   - รัน Chromium ด้วยแฟล็ก `--use-gl=angle --use-angle=swiftshader --enable-unsafe-swiftshader --ignore-gpu-blocklist` เพื่อเรนเดอร์ 3D WebGL ผ่าน CPU ได้อย่างเสถียรบน CI/CD
   - สกัดกั้นคำขอ CDN ด้วย `pg.route('https://cdn.jsdelivr.net/**', ...)` ชี้ไปยังโมดูลในเครื่อง ทำให้ทดสอบได้รวดเร็วและออฟไลน์
2. **การทดสอบความถูกต้องของแบบจำลองฟิสิกส์ (Physics Verification):**
   - เข้าถึง API ควบคุมหนังสือผ่าน `window.__book.goTo(chapterNumber)`
   - จำลองการวางหลอด Centrifuge ไม่สมดุล ตรวจจับอาการสั่นสะเทือน (`c4wobble.png`) และข้อความแจ้งเตือนความผิดพลาด
   - จำลองการคำนวณถ่วงน้ำหนักบาลานซ์หลอดทดลอง ตรวจสอบเงื่อนไขผ่านเกณฑ์ (`c4pass.png`)
   - จำลองการตั้งค่าโปรโตคอล (RPM, เวลา, อุณหภูมิ) และรอตรวจจับผลการตกตะกอนเมื่อเครื่องหมุนครบเวลา
   - บันทึกภาพหน้าจอตรวจสอบความถูกต้องทุกบทเรียน (`c4.png`, `c5.png`, `c6.png`, `c7.png`) และกรอง Error Logs ของเบราว์เซอร์

---

## 7. ไฟล์อ้างอิงและทรัพยากรเสริม (References)

- [คู่มือการสร้างบทเรียนฉบับเต็ม](file://~/.gemini/config/skills/interactive-3d-physics-book-architect/references/chapter_creation_guide.md)
- [มาตรฐานการแปลภาษาไทยและคำศัพท์เฉพาะ](file://~/.gemini/config/skills/interactive-3d-physics-book-architect/references/thai_localization_spec.md)
- [สเปกระบบกล้องภาพยนตร์ 3D](file://~/.gemini/config/skills/interactive-3d-physics-book-architect/references/cinematic_camera_rig.md)
- [มาตรฐานการบิลด์ไฟล์เดี่ยวและการทดสอบ E2E QA](file://~/.gemini/config/skills/interactive-3d-physics-book-architect/references/e2e_qa_and_singlefile_build_spec.md)
- [สคริปต์แปลงภาษาและสร้างบทเรียนอัตโนมัติ](file:///Applications/XAMPP/xamppfiles/htdocs/physics4microbioloy2027/virtual_lab/scripts/localize_every_joule_chapter.py)

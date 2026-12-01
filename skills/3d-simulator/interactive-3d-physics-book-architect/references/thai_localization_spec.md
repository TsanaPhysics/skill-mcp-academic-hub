# มาตรฐานการแปลภาษาไทยและคำศัพท์เฉพาะ (Thai Localization Specification)
สำหรับบทเรียนฟิสิกส์ 3D Pop-Up Book (Phy4MicroB · RBRU 2027)

---

## 1. คำศัพท์ฟิสิกส์และหน่วยวัดสากล (Physics Terminology)

| คำศัพท์ภาษาอังกฤษ | คำแปลภาษาไทย | ตัวย่อ/สัญลักษณ์ | คำอธิบายบริบท |
|:---|:---|:---:|:---|
| **System** | ระบบ | - | วัตถุหรือกลุ่มของวัตถุที่เราเลือกกำหนดขอบเขตเพื่อศึกษา |
| **Energy store** | แหล่งกักเก็บพลังงาน | - | รูปแบบที่พลังงานถูกสะสมไว้ในระบบ |
| **Pathway** | เส้นทางถ่ายโอน | - | วิถีทางที่พลังงานเคลื่อนย้ายระหว่างแหล่งกักเก็บ (งานกล, ไฟฟ้า, ความร้อน, รังสี) |
| **Joule** | จูล | $\text{J}$ | หน่วยวัดพลังงานมาตรฐานสากล SI ($1\text{ J} = 1\text{ N}\cdot\text{m}$) |
| **Gravitational potential energy** | พลังงานศักย์โน้มถ่วง | $E_p$ | พลังงานที่ขึ้นกับความสูงและมวล ($E_p = mgh$) |
| **Kinetic energy** | พลังงานจลน์ | $E_k$ | พลังงานของการเคลื่อนที่ ($E_k = \frac{1}{2}mv^2$) |
| **Elastic potential energy** | พลังงานศักย์ยืดหยุ่น | $E_e$ | พลังงานสะสมในสปริงหรือเมมเบรน ($E_e = \frac{1}{2}ke^2$) |
| **Thermal store / Heat** | แหล่งพลังงานความร้อน | $E_{th}$ | พลังงานจลน์เฉลี่ยของโมเลกุลสาร ($E = mc\Delta\theta$) |
| **Chemical store** | แหล่งพลังงานเคมี | $E_{ch}$ | พลังงานพันธะเคมีในสารอาหารและเซลล์ไฟฟ้า |
| **Magnetic store** | แหล่งพลังงานแม่เหล็ก | $E_{mag}$ | พลังงานสะสมในสนามแม่เหล็ก |
| **Electrostatic store** | แหล่งพลังงานไฟฟ้าสถิต | $E_{es}$ | พลังงานสะสมระหว่างประจุไฟฟ้าในสนามไฟฟ้า |
| **Nuclear store** | แหล่งพลังงานนิวเคลียร์ | $E_n$ | พลังงานยึดเหนี่ยวภายในนิวเคลียสอะตอม |
| **Conservation of Energy** | กฎการอนุรักษ์พลังงาน | - | พลังงานไม่สามารถสร้างขึ้นใหม่หรือสูญหาย เพียงแต่เปลี่ยนรูป |

---

## 2. องค์ประกอบหน้าจอและส่วนติดต่อผู้ใช้ (UI Components Mapping)

| ส่วนประกอบ UI | ข้อความต้นฉบับ | ข้อความภาษาไทยมาตรฐาน |
|:---|:---|:---|
| **Book Cover Foil** | `Every Joule` | **`ฟิสิกส์สำหรับจุลชีววิทยา`** |
| **Cover Subtitle** | `A physics book about energy` | **`Physics for Microbiology · RBRU 2027`** |
| **Loader Mark** | `Techartist` | **`Phy4MicroB`** |
| **Loader Status** | `Opening the book` | `กำลังเปิดหนังสือฟิสิกส์ 3 มิติ...` |
| **Contents Header** | `Contents` | `สารบัญเนื้อหา (Contents)` |
| **Full Book Note** | `in the full book` | `(ในเล่มฉบับสมบูรณ์)` |
| **How to use** | `How to use this book` | `วิธีใช้งานบทเรียนจำลอง 3 มิติ` |
| **Flap Button** | `lift here` | `เปิดตรงนี้ ↙` |
| **Flap Title** | `WHY?` | `ทำไมจึงเป็นเช่นนั้น? (WHY?)` |
| **Flap Instruction** | `Lift the flap to see the answer` | `เปิดแผ่นพับเพื่อดูคำอธิบายและเฉลย` |
| **Flap Prerequisite**| `…after you have made your prediction.`| `…หลังจากที่คุณได้เลือกทำนายผลแล้ว` |
| **Challenge Title** | `Challenge` | `ภารกิจท้าทาย (Challenge)` |
| **Key Words Header**| `Key words` | `คำสำคัญ (Key words)` |
| **Predict Header**  | `Predict` | `ทำนายผล (Predict)` |
| **Dock Controls**   | `Book controls` | `แถบควบคุมหนังสือ` |
| **Dock Contents**   | `Contents` | `สารบัญบทเรียน` |
| **Dock Previous**   | `Previous spread` | `หน้าก่อนหน้า` |
| **Dock Next**       | `Next spread` | `หน้าถัดไป` |
| **Dock Play Demo**  | `Watch the demonstration` | `เล่นการสาธิตจำลอง` |
| **Dock Pause Demo** | `Pause the demonstration` | `หยุดชั่วคราว` |
| **Dock Sound**      | `Sound` | `เปิด/ปิดเสียงประกอบ` |
| **Dock Still Mode** | `Still mode (stop all motion)` | `โหมดภาพนิ่ง (หยุดการเคลื่อนไหว)` |

---

## 3. ระบบฟอนต์ภาษาไทย (Typography Configuration)

เพื่อให้ตัวอักษรภาษาไทยแสดงผลคมชัด ไม่เป็นกล่องสี่เหลี่ยม และคงความรู้สึกเหมือนหนังสือพิมพ์คลาสสิก:

1. **ฟอนต์เนื้อหาและสมการ (Serif Typeface):**  
   `"Source Serif 4 Variable", "Sarabun", "Noto Serif Thai", Georgia, serif`
2. **ฟอนต์ลายมือและตัวเลขบนกระดาษ (Handwriting / Script Typeface):**  
   `"Caveat Variable", "Charm", "Mali", cursive`
3. **การนำเข้าผ่าน `<head>`:**
   ```html
   <link rel="preconnect" href="https://fonts.googleapis.com">
   <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
   <link href="https://fonts.googleapis.com/css2?family=Charm:wght@400;700&family=Sarabun:ital,wght@0,300;0,400;0,600;0,700;1,400&display=swap" rel="stylesheet">
   ```

---

## 4. Thai Canvas Line-Breaking & Greek Math Support (Critical Fixes)

### 4.1 Thai Canvas Word Wrapping (`Intl.Segmenter`)
In HTML5 Canvas, `split(/\s+/)` does not work for Thai text because Thai is written without spaces between words. When a long continuous Thai string is measured, it overflows past the right page margin.
**Solution:** Use native browser `Intl.Segmenter("th", { granularity: "word" })` inside `Ao(e, t, n)`:
```javascript
function Ao(e, t, n) {
  let words = [];
  if (typeof Intl !== "undefined" && Intl.Segmenter) {
    try {
      const seg = new Intl.Segmenter("th", { granularity: "word" });
      words = Array.from(seg.segment(String(t)), s => s.segment);
    } catch (_) {
      words = String(t).split(/\s+/);
    }
  } else {
    words = String(t).split(/\s+/);
  }
  const lines = [];
  let cur = "";
  for (const w of words) {
    const test = cur + w;
    if (e.measureText(test).width > n && cur.trim()) {
      lines.push(cur.trim());
      cur = w;
    } else {
      cur = test;
    }
  }
  if (cur.trim()) lines.push(cur.trim());
  return lines;
}
```

### 4.2 Equation Parser (`Ar`) & Greek Unicode Support
Every Joule's math renderer `Ar(e, text, x, y, size)` draws characters token-by-token.
1. **Never pass raw LaTeX backslashes like `\frac`** (in JS string literals `\f` becomes ASCII Form Feed `0x0C`, leaving broken text like `rac{v^2}{?}`).
2. Use clean typographic math: `symbols: "F_c = m v^2 / r = m ω^2 r"`.
3. Allow Greek Unicode characters (`\u0370-\u03ff`) in the token regex in `Ar` so $\omega^2$ renders italic $\omega$ with superscript $2$:
```javascript
const s = String(t).match(/[A-Za-z\u0370-\u03ff]+(_[A-Za-z0-9\u0370-\u03ff]+)?(\^[0-9]+)?|[=×+\-−()·½/]|[0-9.]+|\s+|./g) || [];
```

### 4.3 3D Pop-Up Scene Isolation
Each chapter must have its own dedicated 3D scene. Avoid leaving the Lesson 1 shelf (`Ss`) or the 8 jars (`ys`) visible in subsequent chapters. Build authentic hero instruments (e.g. Centrifuge, Microscope, Autoclave) with companion laboratory gear.


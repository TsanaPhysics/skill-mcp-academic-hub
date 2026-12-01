---
name: ar-edu-platform-architect
description: ออกแบบ เลือกใช้ และสร้างสื่อการสอน AR/VR/WebAR ทางการศึกษา ครอบคลุมทั้ง 7 แพลตฟอร์มหลัก (Metaverse Studio/CoSpaces Edu, Assemblr EDU, ZapWorks, 8th Wall, Merge EDU, EyeJack, BlippAR) พร้อมตารางตัดสินใจ เวิร์กโฟลว์การผลิต และเทมเพลต WebAR
---

# AR/VR Educational Platform Architect

สกิลสำหรับวางสถาปัตยกรรม เลือกแพลตฟอร์ม และสร้างสรรค์สื่อการเรียนการสอน หนังสือเรียน AR และห้องเรียนเสมือนจริง ครอบคลุม 7 แพลตฟอร์มหลักระดับสากล

## 1. Platform Selection Matrix (เกณฑ์การเลือกแพลตฟอร์ม)

| เป้าหมายการสอน / รูปแบบสื่อ | แพลตฟอร์มแนะนำ | เหตุผลหลัก |
| :--- | :--- | :--- |
| **ฝึก Block Coding + สร้างโลกเสมือน AR/VR** | **Metaverse Studio (CoSpaces Edu)** | มี CoBlocks + JavaScript, จัดการห้องเรียนได้, รองรับ Cardboard/VR และ Merge Cube |
| **สไลด์สอน 3D / ใบงาน AR สำเร็จรูปในห้องเรียน** | **Assemblr EDU** | ใช้งานง่ายเหมือน Canva/PowerPoint, มี Edu Kits และ Printables AR |
| **สื่ออินเทอร์แอคทีฟซับซ้อนผ่าน QR Code + Analytics** | **ZapWorks / Zappar** | มีทั้ง Designer (No-Code), Studio, Universal AR SDK และ Mixed Reality (Quest/Pico) |
| **WebAR ไร้แอป ประสิทธิภาพสูง ไม่มีค่าบริการรายเดือน** | **8th Wall** (`8thwall.org`) | ปัจจุบันเป็น Open Source / Free ($0), รองรับ SLAM, Image, Face, Sky โฮสต์อิสระ |
| **แล็บวิทยาศาสตร์/ชีววิทยา/ดาราศาสตร์แบบจับต้องได้** | **Merge EDU (Merge Cube)** | ถือวัตถุ 3D ในมือผ่านลูกบาศก์, มีข้อมูล NASA/NOAA และ Virtual Dissection |
| **งานศิลปะ ภาพประกอบมีเสียง+แอนิเมชัน นิทรรศการ** | **EyeJack** | เวิร์กโฟลว์ 3 ขั้นตอน (ภาพ + วิดีโอ/เสียง + เผยแพร่), มี EyeJack Panels |
| **การ์ด โปสเตอร์ และหนังสือเรียน AR ด้วยเทมเพลต** | **BlippAR (Blippbuilder)** | มี Starter Templates + คลัง 3D ฟรี สร้างและทดสอบได้ฟรี จ่ายเมื่อ Publish |

---

## 2. Standard Production Workflow (ขั้นตอนการออกแบบสื่อ)

เมื่อผู้ใช้ต้องการสร้างสื่อ AR/VR ทางการศึกษา ให้ดำเนินการตาม 4 ขั้นตอน:

1. **ระบุบริบทการเรียนรู้ (Learning Context):**
   - ระดับชั้น / รายวิชา (STEM, ศิลปะ, ภาษา, ประวัติศาสตร์, ตำราเรียน)
   - ช่องทางเข้าถึงของผู้เรียน: **WebAR (QR/ลิงก์ ไม่ต้องลงแอป)** vs **Mobile App / VR Headset / Merge Cube**
   - งบประมาณและสิทธิ์: **ฟรี/Open Source** (`8th Wall`, แผนฟรี `CoSpaces`/`Assemblr`/`ZapWorks`) vs **License สถาบัน** (`Merge EDU`, `ZapWorks Edu`)
2. **เลือก Tracking Mode ที่เหมาะสม:**
   - **Image / Marker Tracking:** สแกนปกหนังสือ ใบงาน โปสเตอร์ (`BlippAR`, `EyeJack`, `ZapWorks`, `8th Wall`, `Assemblr EDU`)
   - **World Tracking / SLAM:** วางโมเดล 3D บนโต๊ะหรือพื้นห้องจริง (`8th Wall`, `ZapWorks`, `BlippAR`, `CoSpaces Edu`)
   - **Tactile Cube Tracking:** หมุนสำรวจวัตถุ 360° บนฝ่ามือ (`Merge EDU`, `CoSpaces Edu + Merge Cube`)
   - **VR / 3D Scene:** เดินสำรวจโลกจำลอง (`Metaverse Studio / CoSpaces Edu`)
3. **เตรียม Asset & Interactivity:**
   - โมเดล 3D: ใช้ `.glb` / `.gltf` (ลด Polygon ให้เหมาะกับมือถือ < 50k triangles, Texture <= 1024px)
   - ภาพ Trigger (`JPG`/`PNG`): มีความคมชัดและ Contrast สูง ไม่ซ้ำแพทเทิร์น
   - สื่อประกอบ: เสียงบรรยาย (MP3/WAV), แอนิเมชัน Loop/Trigger, และ Quiz/CTA
4. **ทดสอบและเผยแพร่ (QA & Deployment):**
   - ทดสอบบนเบราว์เซอร์จริง (iOS Safari / Android Chrome) ภายใต้แสงห้องเรียนปกติ
   - ตรวจสอบสิทธิ์กล้อง (`HTTPS` บังคับสำหรับ WebAR ทุกแพลตฟอร์ม)
   - สร้าง QR Code พร้อมคำแนะนำการสแกนสั้น ๆ (เช่น *"เปิดกล้องสแกนเพื่อชมโมเดล 3 มิติ"*)

---

## 3. Platform-Specific Quick Playbooks

### A. Metaverse Studio (CoSpaces Edu)
- ออกแบบ Scene -> เพิ่มตัวละคร/วัตถุ -> เปิด **CoBlocks** สร้าง Event (`When clicked`, `Collision`, `Camera movement`) -> แชร์ผ่าน Class Code หรือส่งออกเข้า Merge Cube / VR Mode

### B. Assemblr EDU
- เลือก **Edu Kits** หรือสร้าง **Custom Scene** -> จัดวางโมเดล + ข้อความ + ปุ่มโต้ตอบ -> สร้าง **Printables AR** สำหรับแจกนักเรียนสแกนในคาบเรียน

### C. ZapWorks / Zappar
- เริ่มด้วย **ZapWorks Designer** (ลากวาง No-Code) -> เลือก World/Image/Face Tracking -> อัปโหลด `.glb` -> ตั้งค่า Custom Splash Screen -> สร้าง QR Code หรือต่อยอดด้วย Universal AR SDK

### D. 8th Wall (Open Source WebAR)
- ใช้ **8th Wall Desktop** หรือแพ็กเกจจาก `8thwall.org` / GitHub
- รองรับ SLAM, Image Target Processor และ XR Extras โดยไม่ต้องเสียค่ารายเดือน และอัปโหลดขึ้นโฮสติ้งของสถานศึกษาหรือ GitHub Pages ผ่าน `HTTPS` ได้ทันที

### E. Merge EDU
- จับคู่ **Merge Cube** กับแอป *Merge Explorer* (ซิมูเลชันตามหลักสูตร), *Merge Object Viewer* (อัปโหลด `.obj`/`.glb` ของผู้สอน/นักเรียนได้) หรือ *Merge HoloGlobe* (ข้อมูลโลก/ดาวเทียม)

### F. EyeJack
- 3 ขั้นตอน: 1) อัปโหลดภาพ Trigger (ภาพวาด/หน้าหนังสือ) 2) อัปโหลดวิดีโอ/GIF/PNG Sequence + เสียง 3) เผยแพร่เป็น WebAR QR Code หรือจัดเรียงเป็น **EyeJack Panels** สำหรับนิทรรศการ

### G. BlippAR (Blippbuilder)
- สมัครใช้งานฟรีเพื่อออกแบบบน **Blippbuilder Studio** -> ใช้ Starter Template สำหรับโปสเตอร์/การ์ด/หนังสือ -> ทดสอบบนมือถือ -> อัปเกรด/ขอแผน Education เมื่อต้องการ Publish จริง

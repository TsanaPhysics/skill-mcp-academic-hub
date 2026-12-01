# ข้อกำหนดวิศวกรรมเครื่องยนต์ eFlipbook 3D (eFlipbook Engine Specification)

## 1. การแบ่งโมดูล (Module Breakdown)

1. **`consts.js`**: ค่าคงที่กายภาพของหนังสือ มิติ $W, D$, จำนวนแผ่น $N$, ความหนาช่องไฟ $GAP$, ความสูงฐาน $BASEH$, ความยาวโซนรากสัน $LROOT$
2. **`leaves.js`**:
   - การสร้างเมชคู่หน้า-หลัง (Front/Back Dual Leaf) ด้วย `DynamicDrawUsage`
   - การผกผันพิกัด UV สำหรับหน้าหลัง (`1 - SS[k]/W`)
   - การจัดการ `polygonOffset` เพื่อป้องกัน z-fighting บริเวณสันหนังสือ
3. **`pages.js`**:
   - Canvas 2D Texturing แบบไดนามิก (`W * PX` x `D * PX` โดย $PX=6$)
   - การประมวลผลตัดคำภาษาไทยด้วย `Intl.Segmenter('th', { granularity: 'word' })`
   - ฟังก์ชันวาดพื้นผิวกระดาษโบราณพร้อมลายน้ำ (Grain Noise & Watermarks)
4. **`reader.js`**:
   - ระบบสลับเข้าสู่โหมดขยายอ่าน (Hi-Res Overlay Reader) ด้วยภาพจากไดเรกทอรี `hi/`
   - ระบบการเลื่อนและซูมระดับลึก (Pan & Pinch-to-zoom) ด้วย Multi-Touch Pointer Events
   - สารบัญแบบโต้ตอบ (Interactive TOC) และระบบสืบค้นข้อความเต็ม (Full-Text Search)
5. **`pops.js`**:
   - การลงทะเบียนโมเดล 3 มิติ Pop-Up ด้วย `addPop(...)`
   - การคำนวณตำแหน่งผ่าน `pageToWorld(L, s, zc)` ตามเวลาจริง (Real-Time Physics Binding)
   - แอนิเมชันการยกตัวลอย (Pop-out Easing) และการหมุนโต้ตอบ


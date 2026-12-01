---
name: cell-3d-model-architect
description: ออกแบบและสร้างโมเดล 3 มิติของเซลล์และออร์แกเนลล์ (Animal Cell, Plant Cell, Nuclear Pore Complex) ระดับจุลภาคใน Blender Python พร้อมส่งออก .glb สีสันสมจริงและเว็บแอป Three.js/WebAR
---

# 3D Cell & Organelle Model Architect

สกิลสำหรับปั้นโมเดล 3 มิติทางชีววิทยาระดับเซลล์ (**Ultrastructural Accuracy**) ด้วย **Blender Python (`bpy`, `bmesh`)** พร้อมส่งออก `.glb` สำหรับ Three.js, WebAR (8th Wall / ZapWorks / Merge EDU) และเรนเดอร์ภาพระดับวารสารวิทยาศาสตร์

---

## 1. Ultrastructural Anatomy Checklist (โครงสร้างจุลภาคที่ต้องปั้น)

1. **Plasma Membrane & Surface:**
   - เยื่อหุ้มผ่าซีกแบบ `SOLIDIFY` แสดงความหนา Bilayer
   - **Transmembrane Channel Proteins** (ทรงกระบอก/ช่องโปรตีนฝังขอบเยื่อ) และกลุ่ม **Microvilli**
   - *(สำหรับ Plant Cell เพิ่ม Cell Wall ทรงหกเหลี่ยม, Large Central Vacuole และ Chloroplasts พร้อม Thylakoid stacks)*
2. **Nucleus & Nuclear Pore Complex (NPC):**
   - **Double Nuclear Envelope** (Outer + Inner membrane เว้น Perinuclear space)
   - **Octagonal NPCs** (`major_segments=8`) หรือรุ่นเจาะลึก 4 โมดูล: Cytoplasmic Ring + 8 Curved Filaments, 8 Spoke Scaffold, Nuclear Ring + Nuclear Basket + Terminal Ring, Central FG-Nups
   - **Euchromatin** (เส้นใยโปร่งสีอ่อน), **Heterochromatin** (หนาแน่นขอบใน) และ **Nucleolus**
3. **Endoplasmic Reticulum (ER):**
   - **Rough ER:** แผ่น/วงแหวนพับเป็นคลื่นต่อเนื่องจากเยื่อหุ้มนิวเคลียส + เม็ด **Ribosomes** (`ico_sphere`) เกาะผิวด้านนอก
   - **Smooth ER:** ท่อตาข่ายกลมแตกแขนง (ไม่มี Ribosome)
4. **Mitochondria (ผ่าซีก):**
   - เยื่อหุ้มชั้นนอกผ่าเปิด + เส้น **Cristae** พับซิกแซกต่อเนื่อง + วงแหวน **mtDNA**
5. **Golgi Apparatus:**
   - ถุง **Cisternae** โค้งซ้อน 4–8 ชั้น + **Secretory / Transport Vesicles** รอบขอบ
6. **Lysosome, Peroxisome, Centrosome & Cytoskeleton:**
   - **Peroxisome** โปร่งแสงแสดงผลึก **Catalase Core** ด้านใน
   - **Centrosome:** แท่ง **Centrioles** คู่วางตั้งฉาก 90° (9 กลุ่ม × 3 ท่อ = `9×3` Microtubule triplets) + หมอก **PCM**
   - **Cytoskeleton:** เส้นใย **Microtubules** และ **Actin Cortex** ขอบเซลล์

---

## 2. Blender Python & glTF 2.0 Rules (กฎสำคัญที่ต้องปฏิบัติ)

1. **รักษาสีสันใน `.glb` 100% (glTF Color Rule):**
   - เมื่อส่งออก `.glb` ไปเปิดบน Three.js / WebAR **ห้ามต่อ `ShaderNodeFresnel` หรือ `ShaderNodeMix` เข้ากับ `Base Color`** เพราะ glTF 2.0 Exporter ไม่รองรับโหนดผสมสีและจะทำให้โมเดลกลายเป็นสีเทา
   - ให้กำหนดสีโดยตรงที่ `bsdf.inputs["Base Color"].default_value = (*rgb, 1.0)` พร้อม `Roughness`, `Alpha` (`mat.blend_method = 'BLEND'`), และ `Emission Color`
2. **วิธีผ่าซีกที่ปลอดภัย (Clean Cutaway):**
   - ใช้ `bmesh` ลบจุดยอด (`if v.co.z > threshold: bm.verts.remove(v)`) + Modifier `SOLIDIFY` แทนการใช้ Boolean กับวัตถุที่ยังไม่มี Material (หรือใส่ Material ก่อนทำ Boolean เสมอ)
3. **การรัน Blender แบบ Background CLI:**
   ```bash
   /Applications/Blender.app/Contents/MacOS/Blender --background --factory-startup --python <script.py>
   ```
   *(ใช้ `--factory-startup` เพื่อเลี่ยงปัญหาสิทธิ์ไฟล์ `userpref.blend` และไม่รบกวน Addon ในหน้าต่างหลัก)*

---

## 3. Multi-Version Palette System (สร้างหลายเวอร์ชันในชุดเดียว)

ควรจัดทำโมเดล `.glb` อย่างน้อย 4 สไตล์ให้ผู้เรียนเลือกสลับได้:
1. **Clay / Monochrome (`v0_clay`):** สีเทา/ขาวด้าน (Matte Clay) เน้นศึกษารูปทรง 3 มิติ แสงเงา หรือส่งพิมพ์ 3D
2. **Vivid Textbook / Reference (`v1_vivid` / `ref_bluebowl`):** สีสดแยกออร์แกเนลล์ชัดเจนตามตำรา/ภาพอ้างอิง
3. **Scientific Journal (`v2_journal`):** โทนม่วงคราม-เขียวมรกต-ทองแดง-ชมพูอ่อน ระดับวารสาร
4. **Fluorescence Microscopy Neon (`v3_neon`):** จำลองสีย้อมฟลูออเรสเซนต์ (DAPI น้ำเงิน-ม่วง, GFP เขียว, MitoTracker ส้มแดง, Alexa ชมพูนีออน)

---

## 4. Three.js & WebAR Deployment Workflow

- โหลด `.glb` ด้วย `GLTFLoader` + `OrbitControls` (หมุน 360° + Auto-Rotate)
- เพิ่มปุ่มสลับเวอร์ชัน, โหมด Exploded View, และปุ่ม `📷 AR Camera` (`getUserMedia` / 8th Wall Open Source SLAM) เพื่อฉายโมเดลเซลล์บนโต๊ะเรียนผ่าน HTTPS หรือ XAMPP (`localhost`)

---

## 5. 3D Scientific Animation & Bilingual Callouts (แอนิเมชันและป้ายชี้ 2 ภาษา)

เมื่อต้องสร้างแอนิเมชันระดับตำราเรียนใน Blender (Cycles / EEVEE) ให้ใช้โครงสร้างมาตรฐานดังนี้:

1. **การล้างฉากและกำหนดสีหลัง Boolean (`clear_scene` & `set_single_mat`):**
   - เลี่ยง `bpy.ops.wm.read_factory_settings()` หากเปิดไฟล์งานค้างอยู่ ให้ใช้ `clear_scene()` ลบ Object/Collection/World แทน
   - หลังทำ `BOOLEAN` (`apply_cutaway`) ใน Blender 5.0+ ต้องล้าง Slot เปล่าและบังคับ `p.material_index = 0` ด้วย `set_single_mat(obj, mat)` เสมอเพื่อไม่ให้สีหายเป็นสีเทา
2. **Vesicle Transport Pathway Animation (`FOLLOW_PATH` + `F-Curve CYCLES`):**
   - สร้างเส้นทาง NURBS Curve (`use_path = True`, `hide_render = True`)
   - ผูก Constraint `FOLLOW_PATH` (`use_fixed_location = True`) แล้วใส่คีย์เฟรม **เพียง 1 รอบ** (ตั้งแต่ `start_frame` ถึง `start_frame + cycle_len` พร้อม Scale แตกหน่อ/รวมเยื่อ `0 -> 1.05 -> 1.0 -> 1.15 -> 0`)
   - ใช้ `fc.modifiers.new(type='CYCLES')` (`mode_before = 'REPEAT'`, `mode_after = 'REPEAT'`) เพื่อให้วนลูปอัตโนมัติโดยไม่เกิดเฟรมติดลบ
3. **Camera Flythrough + Large Pop-up Labels (ซูมเจาะออร์แกเนลล์):**
   - ผูก `Main_Camera` เข้ากับ `Cam_Target` Empty ด้วย `TRACK_TO` (`-Z`, `UP_Y`)
   - สร้างป้าย 3D Text 2 ภาษา (`en_title\nth_title`) ที่มี `COPY_ROTATION` ตามกล้อง และใส่คีย์เฟรม `scale` (`0 -> 1 -> 0`) ให้เด้งขึ้นมาเฉพาะช่วงเฟรมที่กล้องซูมค้างที่ออร์แกเนลล์นั้นๆ
4. **360° Turntable พร้อมเจาะช่องมองตามกล้อง (`Dynamic_Cutaway_Cutter`):**
   - ใช้ Modifier `BOOLEAN` แบบ **ไม่กด Apply** บนผนังเซลล์/เยื่อหุ้มเซลล์ โดยให้กล่อง `live_cutter` (`hide_render = True`) หมุนโคจรไปพร้อมกับมุมกล้อง `Main_Camera` ตลอด 360° เพื่อให้ช่องผ่าซีกหันเปิดรับมุมกล้องเสมอ
5. **Bilingual Callouts & Batch Organelle PNG Renderer (`batch_render_organelle_pngs`):**
   - คำนวณระนาบกล้อง (`cam_forward`, `cam_right`, `cam_up`) เพื่อจัดเรียงป้าย 2 ฝั่ง (`LEFT`/`RIGHT`) ด้วยเส้นชี้หักมุม 3 จุด (`anchor -> elbow -> tip`)
   - ในระบบ Batch Render แยกออร์แกเนลล์ (พื้นหลังโปร่งใส `film_transparent = True`):
     - ใช้ Prefix แบบไม่มี `_` ต่อท้าย เช่น `("01",)` เพื่อให้ครอบคลุมชิ้นส่วนย่อย `01b_`, `04b_`, `06b_`, `07b_`, `08b_`
     - บังคับซ่อนเส้นทาง `o.name.endswith("_Path")` เสมอ (`hide_render = True`)
     - บันทึกค่า `orig_hide = {o: o.hide_render ...}` ก่อนเรนเดอร์ และคืนค่าเดิมหลังเรนเดอร์ครบทุกช็อต


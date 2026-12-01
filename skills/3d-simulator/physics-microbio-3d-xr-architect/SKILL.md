---
name: physics-microbio-3d-xr-architect
description: >-
  สถาปัตยกรรมแล็บฟิสิกส์จุลชีววิทยาเสมือนจริง 3 มิติ (3D/WebAR/WebXR Simulator) บูรณาการ Three.js PBR, Synchronized 2D Loupe, Web Audio Synthesizer, ระบบดึงภาพหลักฐานหน้าจออัตโนมัติ, ตารางบันทึกผลการทดลองช่องว่างเปล่า (Strict Blank Data Tables), และฐานข้อมูล SQLite & Google Sheets Sync สำหรับทั้ง 12 ปฏิบัติการ
---

# Physics for Microbiology: 3D / WebAR / WebXR Virtual Laboratory Architect

กรอบมาตรฐานสถาปัตยกรรมวิศวกรรมซอฟต์แวร์และการออกแบบห้องปฏิบัติการวิทยาศาสตร์เสมือนจริง 3 มิติ (3D Interactive Virtual Laboratory & WebXR Engine) สำหรับรายวิชา **ฟิสิกส์สำหรับจุลชีววิทยา (Physics for Microbiology)** มหาวิทยาลัยราชภัฏรำไพพรรณี ภายใต้การอำนวยการของ **ผศ.ดร.ชีวะ ทัศนา** ศูนย์ LEQs

กรอบสถาปัตยกรรมนี้ถูกออกแบบเพื่อยกระดับการจัดการเรียนรู้เชิงรุก (Active Learning) ให้นักศึกษาสามารถทดลอง ปรับแต่งค่า สังเกตปรากฏการณ์ฟิสิกส์ในระดับจุลภาค และบันทึกผลการทดลองจริงลงในแบบฟอร์มอิเล็กทรอนิกส์ที่มีระบบตรวจสอบข้อมูลอย่างเข้มงวด (Strict Validation) พร้อมการจัดเก็บข้อมูลแบบ Dual-Backend (SQLite Database & Google Sheets Sync)

---

## 1. เสาหลักแห่งสถาปัตยกรรม 5 ประการ (The 5 Core Architectural Pillars)

```
┌────────────────────────────────────────────────────────────────────────┐
│             3D / WebAR / WebXR VIRTUAL LAB ARCHITECTURE                │
├───────────────────┬────────────────────┬───────────────────────────────┤
│  1. 3D PBR Visual │  2. 2D Micro Loupe │ 3. Physics & Audio Synthesizer│
│  Three.js r128+   │  Real-time Canvas  │ Low-Re Mechanics & Web Audio  │
│  ACES Filmic Tone │  Scale Coincidence │ Realistic Acoustic Feedback   │
├───────────────────┴────────────────────┴───────────────────────────────┤
│  4. Strict Blank E-Report Protocol                                     │
│  Zero Pre-filled Data | 100% Student Entry | Instant Proof Capture     │
├────────────────────────────────────────────────────────────────────────┤
│  5. Dual-Backend Telemetry & Persistence                               │
│  SQLite3 Local DB + Base64 Image Decode + Google Sheets Webhook Sync   │
└────────────────────────────────────────────────────────────────────────┘
```

### เสาหลักที่ 1: Three.js PBR High-Fidelity Rendering, PMREM Studio Environment & Capture Buffer
- **Color Management & Tone Mapping**: ใช้ `THREE.ACESFilmicToneMapping` พร้อม exposure ระหว่าง $1.15 - 1.25$ เพื่อให้มิติแสงเงาสมจริงระดับภาพยนตร์
- **Procedural PMREM Studio Environment Map (ป้องกันปัญหาโลหะสะท้อนสีดำ)**:
  - วัตถุที่เป็นโลหะขัดเงา ทองเหลือง สเตนเลส หรือแก้วสะท้อนแสงสูง (High Metallic/Roughness ต่ำ) จะสะท้อนเป็นสีดำสนิทหากไม่มี `scene.environment`
  - สร้างแผนที่สภาพแวดล้อมสตูดิโอ 6 ทิศทางด้วย `THREE.PMREMGenerator(renderer)` จาก Canvas 2D เสมอ และผูกเข้ากับ `scene.environment` เพื่อให้โมเดลมีแสงสะท้อนและมิติที่สว่างชัดเจนในทุกสภาพแวดล้อม
- **Resilient Viewport Dimensioning Protocol (ป้องกันปัญหา Viewport ว่างเปล่า / Aspect Ratio NaN)**:
  - บังคับสไตล์ `html, body { height: 100%; overflow: hidden; }`
  - กล่องแสดงผล `#viewportContainer` และ `#threeMount` ต้องใช้มิติ `w-full h-full`
  - ในฟังก์ชัน `initThree()` และ `handleResize()` ต้องใช้ `mount.getBoundingClientRect()` พร้อมค่าสำรองความปลอดภัย (Fallback Guard เช่น ขั้นต่ำ 800x550px) เพื่อป้องกัน `mount.clientHeight = 0` ซึ่งจะทำให้ Three.js เกิดข้อผิดพลาด `camera.aspect = width / 0 = NaN`
- **Preserve Drawing Buffer**: กำหนด `preserveDrawingBuffer: true` ใน `THREE.WebGLRenderer` ทุกตัว เพื่อให้สามารถดึงข้อมูลภาพจาก WebGL canvas ด้วย `toDataURL('image/png')` ได้ตลอดเวลาโดยไม่เกิดปัญหาภาพดำหรือว่างเปล่า
- **Standardized Screenshot API**: ทุกไฟล์ Simulator ต้องเปิดเผยฟังก์ชันสากล:
  ```javascript
  window.captureSimulatorScreenshot = function() {
    if (renderer && scene && camera) {
      renderer.render(scene, camera);
      return renderer.domElement.toDataURL('image/png');
    }
    return null;
  };
  ```
- **PBR Materials**: ใช้วัสดุ `MeshStandardMaterial` (โลหะ, พลาสติก) และ `MeshPhysicalMaterial` (แก้ว, น้ำ, น้ำมันหล่อลื่น, ฝาครอบจานเพาะเชื้อ) ปรับค่า `roughness`, `metalness`, และ `transmission` ตามหลักการสะท้อนแสงจริง

### เสาหลักที่ 2: Synchronized 2D Magnifier Loupe & Dynamic Readouts
- เครื่องมือวัดละเอียด เช่น เวอร์เนียร์ ไมโครมิเตอร์ ไมโครปิเปต หรือชุดวัดความหนืดสโตกส์ จะมีมุมมอง 3D ที่กว้างเกินกว่าจะอ่านขีดสเกลหรือสังเกตเซลล์เดี่ยวได้ชัดเจน
- ต้องสร้าง **หน้าต่างขยายแบบ 2 มิติ (Synchronized 2D Canvas Loupe / Micro-Loupe 1000x)** คู่ขนานกับมุมมอง 3D เสมอ
- สำหรับเครื่องมือวัด: คำนวณตำแหน่งขีดสเกลหลักและสเกลเลื่อนสัมพันธ์กับค่าวัดปัจจุบัน ($x$) วาดเส้น Cursor อ้างอิงสีแดง/เขียว เพื่อให้นักศึกษาได้ฝึกทักษะการอ่านค่าจริง (Coincidence Reading)
- สำหรับของไหลและเซลล์จุลินทรีย์ (Stokes' Viscometer): เลนส์ขยาย 1000x ต้องแสดง **เวกเตอร์แรง 3 มิติ 3 แรง** ที่เกาะติดกับตัวเซลล์จริง ($\vec{F}_g, \vec{F}_b, \vec{F}_d$) พร้อมเส้นกระแสการไหลแบบลามินาร์ (Hydrodynamic Streamlines) อ้อมผ่านเซลล์อย่างนุ่มนวลภายใต้เงื่อนไข $Re \ll 1$
- รองรับโหมด **Learn Mode** (แสดงสูตรและขีดที่ตรงกัน) สลับกับ **Quiz / Exam Mode** (ซ่อนตัวเลขเฉลย ให้นักศึกษาอ่านค่าเอง)

### เสาหลักที่ 3: Interactive Physics Mechanics & Web Audio Synthesizer
- **กลไกการเคลื่อนไหวสมจริง**:
  - การเลื่อนของปากวัดเวอร์เนียร์ (Bounding clamp: $0 - 150\text{ mm}$)
  - การหมุนของ Thimble ไมโครมิเตอร์สัมพันธ์กับการเคลื่อนที่ของแกน Spindle ($0.5\text{ mm}$ ต่อการหมุน 1 รอบ)
  - กลไก **2-Stop Plunger** ของไมโครปิเปต: จังหวะที่ 1 ดูดสาร (Aspirate) จังหวะที่ 2 ปล่อยสารหมดจด (Blowout)
  - **ชุดวัดความหนืดสโตกส์ (Falling-Sphere Viscometer & Stokes' Drag)**:
    - กระบอกแก้วบอโรซิลิเกตทรงสูงพร้อมสเกลพิมพ์บอกระดับปริมาตรและความสูง ($0 - 100\text{ mL}$, $0 - 200\text{ mm}$) และผิวน้ำเว้า Meniscus
    - เซนเซอร์โฟโตเกตเลเซอร์คู่ (Dual Optical Photogates) ตัดขวางกระบอกแก้วที่ระยะห่าง $s = 20\text{ cm}$
    - นาฬิกาดิจิทัลตรวจจับมิลลิวินาที ($\Delta t$) ทำงานอัตโนมัติเมื่อวัตถุ/เซลล์เคลื่อนผ่านเกต
    - คำนวณปรับแก้ผลกระทบผนังภาชนะตามหลัก Faxén ($f_w = 1 - 2.104(r/R) + 2.09(r/R)^3$)
    - จำลองแรงเร่งปั่นเหวี่ยง ($1\times g$ ถึง $1000\times g$ RCF) เชื่อมโยงสู่การปั่นตกตะกอนในห้องปฏิบัติการจุลชีววิทยา
- **ระบบสังเคราะห์เสียงสมจริง (Web Audio API Synthesizer)**:
  - ไร้การพึ่งพาไฟล์เสียงภายนอก (.mp3) ใช้ Web Audio Oscillator & Noise Buffer สังเคราะห์เสียงขึ้นแบบ Real-time:
    - เสียงคลิก Ratchet Stop ของไมโครมิเตอร์ (`AudioContext`, decaying sine wave + noise burst)
    - เสียงดูดและปล่อยของเหลวของไมโครปิเปต (Resonant bandpass filter sweeps)
    - เสียงมอเตอร์หมุนเครื่องปั่นเหวี่ยง (Ramping frequency generator)
    - เสียง Beep และ Chime เมื่อวัตถุตัดผ่านลำแสงเลเซอร์ของโฟโตเกต (Dual photogate trigger cues)

### เสาหลักที่ 4: Strict Blank Interactive E-Report Protocol
- **ช่องตารางว่างเปล่า 100%**: ห้ามใส่ค่าตัวเลขเฉลยล่วงหน้าในช่องกรอกผล (ห้าม hardcode pre-filled values) นักศึกษาต้องอ่านค่าวัดจาก 3D Simulator แล้วพิมพ์บันทึกค่าลงในช่อง input
- **ข้อมูลยืนยันตัวตนครบถ้วน**: ชื่อ-นามสกุล, รหัสนักศึกษา, สาขาวิชา, กลุ่มเรียน (Section)
- **หลักฐานการทดลองบังคับ (Mandatory Proof Capture)**: นักศึกษาต้องกดปุ่ม "📸 แคปหน้าจอ 3D Simulator" หรืออัปโหลดภาพระหว่างทำการทดลอง หากไม่มีภาพหลักฐาน ระบบจะบล็อกการส่งรายงานทันที
- **ส่วนวิเคราะห์และอภิปรายเชิงลึก**:
  - วิธีคำนวณอย่างละเอียด (`lab_calculations`, textarea)
  - การอภิปรายผลการทดลอง (`lab_discussion`, textarea)
  - การสรุปผลการทดลอง (`lab_conclusion`, textarea)
  - คำถามท้ายการทดลอง 3 ข้อ (`quiz_ans_1`, `quiz_ans_2`, `quiz_ans_3`)
- **Strict Pre-submission Guard**: หากช่องใดว่าง หรือเว้นไม่ครบ ระบบจะแจ้งเตือนพร้อมเลื่อนหน้าจอ (auto-focus scroll) ไปยังช่องที่ยังไม่สมบูรณ์

### เสาหลักที่ 5: Dual-Backend Persistence & Telemetry Sync
- **SQLite Database**: จัดเก็บที่ `virtual_lab/database/virtual_lab.db`
  - ตาราง `students`: เก็บประวัตินักศึกษา อัปเดตชื่อ สาขา กลุ่มเรียน
  - ตาราง `lab_reports`: บันทึกข้อมูล JSON ของตารางผล, ภาพถ่าย Base64 ที่ถอดรหัสเป็นไฟล์ `.png`, ข้อความคำนวณ, อภิปราย, สรุปผล, และคำตอบควิซ
- **Google Sheets Webhook Sync**: ส่ง payload JSON ไปยัง Google Apps Script Web App แบบเรียลไทม์ เพื่อให้อาจารย์ผู้สอนตรวจงานและออกเกรดได้ผ่าน Google Sheets อัตโนมัติ

---

## 2. พิมพ์เขียวทั้ง 12 ปฏิบัติการ (Master Blueprint: Labs 01 – 12)

| รหัสแล็บ | ชื่อปฏิบัติการ (Lab Title) | เครื่องมือ & แบบจำลอง 3D หลัก | แบบจำลองทางฟิสิกส์ & สูตรคำนวณ | ตารางบันทึกผล (Blank Tables) |
|---|---|---|---|---|
| **Lab 01** | การวัดละเอียดและความไม่แน่นอน | เวอร์เนียร์ (0.05 mm), ไมโครมิเตอร์ (0.01 mm), ไมโครปิเปต P1000 + เครื่องชั่ง 4 ตำแหน่ง | การสอบเทียบ Gravimetric ISO 8655: $V = m \cdot Z$, $E\%$, $\text{CV}\%$ | ตาราง 1.1 มิติชิ้นงาน, ตาราง 1.2 มวลน้ำกลั่น 5 ซ้ำ, ตาราง 1.3 ขนาดโคโลนีและความขุ่น |
| **Lab 02** | เวกเตอร์ แรง และสมดุลของเซลล์ | แชมเบอร์จุลินทรีย์ 3 มิติ, หลอดตะกอนเซลล์, แหล่งจ่ายเวกเตอร์แรงลอยตัวและแรงหนืด | Stokes' Law Drag: $F_d = 6\pi \eta r v$, แรงลอยตัว $F_b = \rho_f V g$, Terminal Velocity | ตาราง 2.1 อัตราตกตะกอน $v_t$, ตาราง 2.2 เวกเตอร์แรงลัพธ์ $\sum \vec{F}$, ตาราง 2.3 ขนาดเซลล์แบคทีเรีย |
| **Lab 03** | การเคลื่อนที่แบบบราวน์เนียนและการแพร่ | สไลด์หยดน้ำแขวนลอย (Hanging Drop Slide), กล้องจุลทรรศน์ตรวจจับอนุภาค 3D Random Walk | Einstein-Smoluchowski: $\langle \Delta r^2 \rangle = 4Dt$, $D = \frac{k_B T}{6\pi \eta r}$, รัศมีไฮโดรไดนามิก | ตาราง 3.1 พิกัดอนุภาค $(x,y)$ ตามเวลา, ตาราง 3.2 MSD $\langle \Delta r^2 \rangle$, ตาราง 3.3 สัมประสิทธิ์การแพร่ $D$ |
| **Lab 04** | การหมุนและการปั่นเหวี่ยงชีวภาพ (Centripetal Mechanics & RCF) | เครื่องปั่นเหวี่ยงไมโครเซนตริฟิวจ์ 3D (24-Well Angle Rotor), หลอด Eppendorf 1.5 mL, ฝาครอบนิรภัย Safety Lid | Centripetal Acceleration: $a_c = \omega^2 r$, RCF: $1.118 \times 10^{-5} r n^2$, Svedberg Unit: $S = \frac{v}{\omega^2 r}$, Differential Pelleting | ตาราง 4.1 ความเร็วรอบ RPM vs RCF และ $a_c$, ตาราง 4.2 การปั่นแยกชั้นออร์แกเนลล์และเซลล์จุลินทรีย์, ตาราง 4.3 เวลาตกตะกอน Pellet Time |
| **Lab 05** | โมเมนตัม การชน และการดลในระบบชีวภาพ (Momentum & Impulse Mechanics) | รางลมไร้ความเสียดทาน 3D (Precision Air Track), รถทดลอง Gliders มวลปรับได้, เซนเซอร์โฟโตเกตคู่ | Conservation of Linear Momentum: $\sum \vec{p}_i = \sum \vec{p}_f$, Coefficient of Restitution: $e = \frac{v_2' - v_1'}{v_1 - v_2}$, Impulse $\vec{J} = \Delta \vec{p} = \vec{F}_{\text{avg}}\Delta t$, Aerosol Inertial Impaction | ตาราง 5.1 การชนแบบยืดหยุ่น (Elastic $e \approx 1$), ตาราง 5.2 การชนแบบไม่ยืดหยุ่นสมบูรณ์ (Inelastic $e = 0$), ตาราง 5.3 แรงดลและการอนุรักษ์พลังงานจลน์ |
| **Lab 06** | แรงดันออสโมซิสและการซึมผ่านเยื่อหุ้มเซลล์ | เซลล์จำลอง 3D Membrane, หลอด U-tube Osmometer, เซลล์ยีสต์/แบคทีเรียในสารละลาย Hypo/Iso/Hypertonic | van 't Hoff: $\Pi = i M R T$, Plasmolysis Volume Shrinkage, Cell Turgor Pressure, อัตราดูดกลืนแสง $\text{OD}_{600}$ | ตาราง 6.1 ความสูงลำของเหลว Osmometer, ตาราง 6.2 ร้อยละเซลล์เหี่ยว (Plasmolyzed Cells), ตาราง 6.3 $\text{OD}_{600}$ สารละลาย |
| **Lab 07** | กลศาสตร์ชีวเคมีและโมเลกุลมอเตอร์ | โมเลกุลมอเตอร์แฟลกเจลลา (Bacterial Flagellar Motor), โรเตอร์ $\text{F}_0\text{F}_1$-ATP Synthase 3D | Low Reynolds Number ($Re \ll 1$), Torque $\tau = \gamma \omega$, พลังขับเคลื่อนโปรตอน $\text{PMF} = \Delta \psi - \frac{2.3RT}{F}\Delta\text{pH}$ | ตาราง 7.1 ความเร็วรอบการหมุนของแฟลกเจลลา (Hz), ตาราง 7.2 ทอร์กของมอเตอร์ชีวภาพ, ตาราง 7.3 อัตราการสังเคราะห์ ATP |
| **Lab 08** | คานและการเคลื่อนไหวเชิงกลระดับไมโคร | แขนคานตรวจจับระดับนาโน (AFM Micro-cantilever Probe), แหนบแสงเลเซอร์ (Optical Tweezers) | Hooke's Law: $F = -k x$, Cantilever Spring Constant: $k = \frac{E w t^3}{4 L^3}$, Optical Trap Stiffness $k_{\text{trap}}$ | ตาราง 8.1 การโก่งงอของคาน $\Delta z$, ตาราง 8.2 แรงกระทำต่อผนังเซลล์ ($n\text{N}$), ตาราง 8.3 มอดุลัสของยังก์ของผนังเซลล์ ($E$) |
| **Lab 09** | อุณหพลศาสตร์และเทอร์โมไซเคิลเลอร์ PCR | แผ่นทำความร้อน Peltier, บล็อกอลูมิเนียม 96 หลอด, ฝาอบความร้อน (Heated Lid 105°C) | การถ่ายโอนความร้อนฟูเรียร์: $q = -k A \frac{dT}{dx}$, PCR Cycle Kinetics, DNA Denaturation $T_m = 64.9 + 41 \frac{yG+zC-16.4}{wA+xT+yG+zC}$ | ตาราง 9.1 อุณหภูมิรอบ PCR (95°C, 55°C, 72°C), ตาราง 9.2 อัตราการเพิ่ม-ลดอุณหภูมิ (Ramp Rate °C/s), ตาราง 9.3 ปริมาณดีเอ็นเอ |
| **Lab 10** | ไฟฟ้า สนามแม่เหล็ก และเจลอิเล็กโทรโฟเรซิส | ถังอิเล็กโทรโฟเรซิสแนวนอน (Horizontal Agarose Gel Tank), แหล่งจ่ายไฟ DC, ขดลวดแม่เหล็ก Helmholtz | Electrophoretic Mobility: $\mu = \frac{v}{E} = \frac{q}{6\pi \eta r}$, Ferguson Plot: $\log \mu = \log \mu_0 - K_R T$, สนามแม่เหล็ก $B$ | ตาราง 10.1 ระยะการเคลื่อนที่ของ DNA Band (mm), ตาราง 10.2 กราฟมาตรฐานขนาดคู่เบส (bp), ตาราง 10.3 การเบนของแบคทีเรียแม่เหล็ก |
| **Lab 11** | ทัศนศาสตร์และกล้องจุลทรรศน์ชีวภาพ | เลนส์ใกล้วัตถุ 4x/10x/40x/100x Oil, เลนส์รวมแสง Abbe Condenser, เลนส์ใกล้ตา 10x | Abbe Resolution: $d = \frac{\lambda}{2\text{NA}}$, Numerical Aperture: $\text{NA} = n \sin \alpha$, Snell's Law $n_1 \sin\theta_1 = n_2 \sin\theta_2$ | ตาราง 11.1 กำลังขยายรวม $M_{\text{total}}$, ตาราง 11.2 ขีดจำกัดการแยกชัด $d$ (nm), ตาราง 11.3 ความสว่างและระยะชัดลึก |
| **Lab 12** | รังสีชีววิทยาและการสลายตัว | หลอดรังสี UV-C 254 nm, หัววัดรังสี Geiger-Müller Counter, แผ่นกรองชีวภาพ | กฎการสลายตัว: $N(t) = N_0 e^{-\lambda t}$, ครึ่งชีวิต $T_{1/2} = \frac{\ln 2}{\lambda}$, Beer-Lambert UV Sterilization: $\ln(N/N_0) = -k I t$, $D_{10}$ Value | ตาราง 12.1 อัตราการนับรังสี CPM, ตาราง 12.2 กราฟการลดทอนครึ่งชีวิต, ตาราง 12.3 อัตราการรอดชีวิตของแบคทีเรีย vs ปริมาณรังสี UV-C |

---

## 3. รูปแบบโครงสร้างไฟล์มาตรฐาน (Standard File Structure)

ทุกปฏิบัติการจะปฏิบัติตามแบบแผนโครงสร้างไฟล์เดียวกันในระบบ:

```
physics4microbioloy2027/
├── 03_physics4microbio2026/
│   ├── labs/
│   │   ├── lab01_measurement.php         # รายงานปฏิบัติการ 1
│   │   ├── lab02_force_vectors.php       # รายงานปฏิบัติการ 2
│   │   ├── ...
│   │   └── lab12_radiation_decay.php     # รายงานปฏิบัติการ 12
│   └── simulations/
│       ├── sim_vernier_caliper_3d.html    # 3D Vernier Caliper
│       ├── sim_micrometer_3d.html         # 3D Micrometer
│       ├── sim_micropipette_3d.html       # 3D Micropipette
│       ├── sim02_cell_vectors_3d.html     # 3D Microbial Forces
│       ├── ...
│       └── sim12_uv_radiation_3d.html     # 3D UV-C Decay
└── virtual_lab/
    ├── api/
    │   └── api.php                        # SQLite & Webhook Submit API
    ├── database/
    │   ├── virtual_lab.db                 # SQLite3 Database
    │   ├── google_sheets_apps_script.js   # Apps Script Endpoint Code
    │   └── google_sheets_config.json      # Webhook URL Configuration
    └── uploads/
        └── reports/                       # จัดเก็บภาพหลักฐาน .png
```

---

## 4. โค้ดต้นแบบสำหรับ 3D Simulator (`sim_template_3d.html`)

```html
<!DOCTYPE html>
<html lang="th" class="dark">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>3D Physics Simulator Template</title>
  <script src="https://cdn.tailwindcss.com"></script>
  <link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600;700&family=Prompt:wght@300;400;500;600;700&display=swap" rel="stylesheet" />
  <script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>
  <script src="https://cdn.jsdelivr.net/npm/three@0.128.0/examples/js/controls/OrbitControls.js"></script>
  <style>
    body { font-family: 'Prompt', sans-serif; background-color: #060a12; color: #e2e8f0; }
  </style>
</head>
<body class="h-screen flex flex-col overflow-hidden">
  <div id="canvasMount" class="relative flex-1 w-full h-full">
    <!-- Overlay HUD -->
    <div class="absolute top-3 left-3 bg-slate-950/80 backdrop-blur-md p-3 rounded-2xl border border-white/10 text-xs font-mono">
      <div id="hudTitle" class="text-emerald-400 font-bold">3D PHYSICS BENCH</div>
      <div id="hudTelemetry" class="text-slate-400 mt-1">Readout: 0.00 units</div>
    </div>
  </div>

  <script>
    let scene, camera, renderer, controls;

    function init() {
      const mount = document.getElementById('canvasMount');
      scene = new THREE.Scene();
      camera = new THREE.PerspectiveCamera(40, mount.clientWidth / mount.clientHeight, 0.1, 1000);
      camera.position.set(5, 5, 10);

      // สำคัญมาก: ต้องมี preserveDrawingBuffer: true
      renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true, preserveDrawingBuffer: true, powerPreference: 'high-performance' });
      renderer.setSize(mount.clientWidth, mount.clientHeight);
      renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
      renderer.toneMapping = THREE.ACESFilmicToneMapping;
      renderer.toneMappingExposure = 1.15;
      renderer.shadowMap.enabled = true;
      mount.appendChild(renderer.domElement);

      controls = new THREE.OrbitControls(camera, renderer.domElement);
      controls.enableDamping = true;

      // Lighting
      scene.add(new THREE.AmbientLight(0xffffff, 0.7));
      const dirLight = new THREE.DirectionalLight(0xffffff, 1.2);
      dirLight.position.set(10, 15, 10);
      dirLight.castShadow = true;
      scene.add(dirLight);

      // สร้างวัตถุ 3 มิติ PBR ประจำการทดลองที่นี่...

      // Hook สำหรับแคปภาพหลักฐานอัตโนมัติ
      window.captureSimulatorScreenshot = function() {
        if (renderer && scene && camera) {
          renderer.render(scene, camera);
          return renderer.domElement.toDataURL('image/png');
        }
        return null;
      };

      function animate() {
        requestAnimationFrame(animate);
        controls.update();
        renderer.render(scene, camera);
      }
      animate();

      window.addEventListener('resize', () => {
        camera.aspect = mount.clientWidth / mount.clientHeight;
        camera.updateProjectionMatrix();
        renderer.setSize(mount.clientWidth, mount.clientHeight);
      });
    }
    window.addEventListener('DOMContentLoaded', init);
  </script>
</body>
</html>
```

---

## 5. กระบวนการตรวจสอบและส่งรายงาน (Validation & Submission Pipeline)

1. **Client-Side Verification**:
   - ฟังก์ชัน `validateAndSubmitReport(event)` จะสแกนทุก input element
   - ตรวจสอบว่าช่องตัวเลขในตารางไม่มีช่องใดว่าง (`input.value.trim() !== ''`)
   - ตรวจสอบว่า `image_proof_base64` มีข้อมูลภาพ ไม่ว่างเปล่า
   - ตรวจสอบว่าข้อความคำนวณ อภิปราย สรุป และควิซกรอกครบทุกข้อ
2. **Payload Dispatch**:
   - ส่ง HTTP POST ไปยัง `../../virtual_lab/api/api.php?action=submit_report`
   - ฝั่ง Server ทำการถอดรหัสภาพเป็นไฟล์ `.png` บันทึกลงไดเรกทอรี `virtual_lab/uploads/reports/`
   - บันทึกข้อมูลลงตาราง `students` และ `lab_reports` ใน SQLite3
   - ยิง cURL request ข้อมูล JSON ไปยัง Google Apps Script Web App
3. **Response Handling**:
   - แจ้งเตือนนักศึกษาด้วยหมายเลขบันทึกของระบบ (Submission ID)
   - แสดงสถานะการซิงก์ Google Sheets ว่าสำเร็จ (Synced: 1)
   - ล็อกฟอร์มเพื่อป้องกันการส่งซ้ำซ้อน

---

## 6. มาตรฐานการจัดรูปแบบสมการและสัญลักษณ์ทางฟิสิกส์ (Academic MathType & Mathematical Typography Standards)

เพื่อให้นักศึกษาจุลชีววิทยาสามารถอ่านสมการ สัญลักษณ์เวกเตอร์ และตัวแปรทางฟิสิกส์ได้อย่างชัดเจน สวยงาม ไม่เกิดข้อผิดพลาดในการแสดงผลตัวอักษร:

### 6.1 กฎเหล็กข้อห้ามสำหรับ 3D Simulator Viewport (iframe / Canvas / HUD)
1. **ห้ามเขียน raw LaTeX (เช่น `$ \vec{F}_1 $`, `$ \rho_p $`, `$ \frac{...}{...} $`, `$ \theta $`, `$ \times $`) ใน HTML หรือ JavaScript ของ 3D Simulator เด็ดขาด**:
   - **สาเหตุ**: เบราว์เซอร์และ JavaScript parser จะตีความ backslash escape sequence (`\v`, `\r`, `\f`, `\t`) เป็น ASCII Control Characters โดยอัตโนมัติ:
     - `\v` -> Vertical Tab (`\x0b`) ทำให้คำว่า `\vec{F}` กลายเป็น ` ec{F}`
     - `\r` -> Carriage Return (`\x0d`) ทำให้คำว่า `\rho` กลายเป็น ` ho`
     - `\f` -> Form Feed (`\x0c`) ทำให้คำว่า `\frac` กลายเป็น ` rac`
     - `\t` -> Horizontal Tab (`\x09`) ทำให้คำว่า `\theta` กลายเป็น ` heta` และ `\times` กลายเป็น ` imes`
   - เมื่อไม่มี KaTeX/MathJax ฝังใน iframe สตริงจะหลุดเครื่องหมาย `$`, `{`, `_`, `}` และตัวอักษรแหว่ง ทำให้นักศึกษาอ่านไม่รู้เรื่อง

### 6.2 มาตรฐาน MathType-Style Semantic Typography สำหรับ 3D Simulator HUD
1. **สัญลักษณ์เวกเตอร์ (Vectors)**:
   - **ข้อควรระวัง**: ห้ามใช้ Combining Diacritical Character `&#8407;` (U+20D7) เด็ดขาด เนื่องจากฟอนต์ส่วนใหญ่ (Prompt, Sarabun, JetBrains Mono) ไม่รองรับ U+20D7 และจะแสดงผลเป็นกล่องสี่เหลี่ยมขาดหาย (Tofu Box `□`)
   - **แนวทางปฏิบัติ**: ให้ใช้ CSS Class `.vec` ร่วมกับ `content: '→'` (Rightward Arrow U+2192) หรือ Bold Italic เช่น:
     ```css
     .vec { display: inline-block; position: relative; font-family: 'Times New Roman', Cambria, serif; font-style: italic; font-weight: bold; line-height: 1; margin-top: 0.25em; }
     .vec::after { content: '→'; position: absolute; top: -0.45em; left: 50%; transform: translateX(-50%) scaleX(0.85); font-size: 0.72em; font-style: normal; font-weight: bold; line-height: 1; color: inherit; pointer-events: none; }
     ```
     - `<span class="vec">F</span><sub>1</sub>` -> $\vec{F}_1$
     - `<span class="vec">R</span>` -> $\vec{R}$ (แรงลัพธ์)
     - `<span class="vec">E</span>` -> $\vec{E}$ (แรงสมดุล)
     - `<span class="vec">F</span><sub>g</sub>`, `<span class="vec">F</span><sub>b</sub>`, `<span class="vec">F</span><sub>d</sub>` -> เวกเตอร์แรงโน้มถ่วง, แรงพยุง, แรงหนืด
     - `&Sigma;<span class="vec">F</span>` -> $\Sigma \vec{F}$ (แรงลัพธ์สุทธิ)
2. **สัญลักษณ์อักษรกรีกและตัวแปร (Greek Symbols & Variables)**:
   - ใช้ HTML Entities มาตรฐานเสมอ:
     - `&theta;<sub>1</sub>` -> θ₁
     - `&rho;<sub>p</sub>`, `&rho;<sub>f</sub>`, `&rho;<sub>c</sub>` -> ρ_p, ρ_f, ρ_c
     - `&eta;` -> η (สัมประสิทธิ์ความหนืด)
     - `&Delta;<i>t</i>`, `&Delta;<i>y</i>` -> Δt, Δy
     - `<i>r</i>²` -> r²
     - `&Sigma;<i>F</i>` -> ΣF
3. **การแสดงสมการใน HUD (MathType Visual Card with Stacked Fractions)**:
   - สำหรับสูตรที่มีเศษส่วน ให้จัดเลย์เอาต์ด้วย HTML/CSS Flexbox ที่มีเส้นคั่นเศษส่วน (`border-b`) ชัดเจน อ่านง่าย 100% บนทุกอุปกรณ์ โดยไม่ต้องพึ่งไลบรารีภายนอก

### 6.3 มาตรฐานการแสดงสมการบนหน้าคู่มือปฏิบัติการ (Lab PHP Pages)
1. **กล่องชุดสมการทฤษฎีหลัก (Theoretical Formulations Suite)**:
   - ใช้ MathJax 3 Display Math `$$ ... \tag{X.Y} $$`
   - จัดหมวดหมู่ใน Glassmorphism Cards ที่มีกรอบเรืองแสงตามธีมสีของแต่ละปฏิบัติการ
   - มีปุ่ม Collapsible Toggle ย่อ/ขยายสูตรสมการ
2. **กล่องโครงสร้างสูตรคำนวณ (Calculation Guidance Box)**:
   - วางไว้เหนือกช่อง `textarea` บันทึกวิธีคำนวณ เพื่อแสดงขั้นตอนการคำนวณทีละสเต็ป (Step-by-Step) ให้นักศึกษาสามารถนำตัวเลขมาแทนค่าได้อย่างถูกต้องแม่นยำ

### 6.4 การเชื่อมโยงกับ MCP Tools สำหรับแล็บเสมือนจริง
- **Blender 3D MCP (`blender-3d`)**: ใช้สำหรับสร้าง แก้ไข และ Export เมช 3 มิติความละเอียดสูง (GLTF/GLB) สำหรับอุปกรณ์วิทยาศาสตร์ที่ซับซ้อน
- **OpenSCAD MCP (`openscad-3d`)**: ใช้สำหรับคำนวณรูปทรงเรขาคณิตเชิงคณิตศาสตร์และโครงสร้างชิ้นส่วนเครื่องมือวัดแบบพาราเมตริก
- **Filesystem & MySQL MCP (`filesystem-smartfarm`, `mysql-smartfarm`)**: ใช้สำหรับจัดการโครงสร้างแฟ้มข้อมูลแล็บและทดสอบการสืบค้นฐานข้อมูลทางวิทยาศาสตร์

---

## 7. สถาปัตยกรรมการจัดการการ์ดข้อมูล HUD และแถบควบคุมแบบโต้ตอบ (Interactive HUD Card Docking & Collapsible Cards Architecture)

เพื่อมอบประสบการณ์การใช้งานระดับพรีเมียม (User Experience & Ergonomics) ให้กับนักศึกษาและผู้เรียนทุกขนาดหน้าจอ (Desktop, Laptop, Tablet, Mobile):

### 7.1 การควบคุมการ์ด HUD ลอยตัวภายใน 3D Simulator (Floating HUD Minimization & Docking)
1. **Interactive Pointer Events**: ทุกกล่อง HUD ลอยตัว (เช่น Polar HUD, Micro-Loupe 1000x, Dual Photogate Chronometer, Stokes' Linear Regression) ต้องตั้งค่า `pointer-events-auto` เพื่อให้รับการคลิกได้สมบูรณ์
2. **ปุ่มย่อ/ขยายเนื้อหาภายในการ์ด (Card Minimization `[-]` / `[+]`)**:
   - แยกส่วนหัว (Header) และเนื้อหา (Body: `[cardId]_body`)
   - ฟังก์ชัน `toggleCardBody(cardId)`: พับเก็บหรือคลายเนื้อหาการ์ดลงมาอย่างนุ่มนวล พร้อมสลับไอคอนระหว่าง `fa-minus` และ `fa-chevron-down`
3. **ปุ่มปิดการ์ด (Card Dismissal `[×]`)**:
   - ฟังก์ชัน `hideCard(cardId)`: ซ่อนการ์ดชั่วคราวเพื่อเปิดมุมมอง 3D ให้โล่งชัดเจน พร้อมปลดสถานะวงแหวนไฮไลต์บน Dock Bar
4. **แถบเครื่องมือด่วนลอยตัว (Floating Viewport HUD Dock / Quick Bar `#viewportDockBar`)**:
   - ติดตั้งไว้ที่มุมขวาล่างของ Viewport 3D เสมอ
   - มีปุ่มสำหรับสลับเปิด/ปิดการ์ด HUD แต่ละตัว (`toggleCardShow(cardId, btnId)`) พร้อมวงแหวนสถานะเรืองแสงระบุสถานะเปิดใช้งาน
   - **ปุ่มสลับแถบควบคุมด้านขวา (Sidebar Toggle `toggleSidebar()`)**:
     - สลับการแสดงผลของ `#controlSidebar` (`hidden` ↔ แสดงผล)
     - ปรับขยายขนาด `#viewportContainer` ระหว่าง `lg:col-span-8` (โหมดปกติ) เป็น `lg:col-span-12` (โหมดเต็มความกว้าง Panorama 3D)
     - หน่วงเวลา 60 ms แล้วเรียก `onWindowResize()` เพื่อปรับเรขาคณิตกล้องและเรนเดอเรอร์ Three.js ให้คมชัดเต็มพิกัดทันที

### 7.2 แถบควบคุมและระบบการ์ดย่อ/ขยายบนหน้าคู่มือปฏิบัติการ (Lab PHP Pages Accordion & Master Toolbar)
1. **แถบควบคุมหลัก (Master Section Quick Action & Collapse/Expand Bar `#masterLabToolbar`)**:
   - ติดตั้งไว้เหนือ `<form id="labReportForm">` เสมอ
   - มีปุ่ม `[ขยายทุกการ์ด]` (`expandAllReportSections()`) เพื่อเปิดดูข้อมูลทั้งหมดพร้อมกัน
   - มีปุ่ม `[ย่อทุกการ์ด]` (`collapseAllReportSections()`) เพื่อพับการ์ดทั้งหมดให้กระชับ
2. **ปุ่มย่อ/ขยายประจำแต่ละการ์ด (Card Accordion Header Toggle)**:
   - ทุกการ์ดส่วนสำคัญ (ข้อมูลนักศึกษา, หลักฐานภาพถ่ายหน้าจอ, ตารางบันทึกผลการทดลอง, แสดงวิธีคำนวณและอภิปรายผล, คำถามท้ายการทดลอง) ต้องมีปุ่ม `.card-toggle-btn` เรียก `toggleCardSection(bodyId, this)` พร้อมอนิเมชันลูกศร `fa-chevron-up` ↔ `fa-chevron-down`
3. **ปุ่มย่อ/ขยายหน้าจอจำลอง 3D (`toggleSimContainer()`)**:
   - ติดตั้งปุ่ม `btnToggleSimContainer` บนแถบเครื่องมือของห้องปฏิบัติการเสมือนจริง 3D
   - ช่วยให้นักศึกษาที่ใช้งานบนหน้าจอแล็ปท็อปขนาดเล็กหรือแท็บเล็ตสามารถพับเก็บหน้าจอ 3D ได้เมื่อต้องการสมาธิในการพิมพ์คำนวณและกรอกตารางบันทึกผล

---

## 8. บันทึกสถาปัตยกรรมปฏิบัติการที่พัฒนาแล้ว (Implemented Laboratory Blueprints)

### 8.1 ปฏิบัติการที่ 4 (Lab 04): กฎการเคลื่อนที่ของนิวตันและการหมุนเหวี่ยงแยกเซลล์จุลินทรีย์
- **3D Simulator**: `sim04_centrifuge_3d.html`
  - เครื่องหมุนเหวี่ยงตกตะกอนความเร็วสูง 3 มิติ (Angle Rotor FA-24, ฝาครอบนิรภัย Hinged Acrylic เปิด-ปิดได้, Brushless Motor Audio Synthesizer)
  - เลนส์ส่องหลอดไมโครทิวบ์ 2D Loupe จำลองการแยกชั้นตะกอน (Differential Pelleting: Intact Cells $\to$ Cell Debris $\to$ Ribosomes/DNA)
  - แถบลอยตัว `#viewportDockBar` และการสลับจอภาพเต็มความกว้าง Panorama 3D
- **คู่มือปฏิบัติการ**: `lab04_newton.php`
  - ชุดสมการ $\text{RCF} = 1.118 \times 10^{-5} r n^2$, กฎข้อที่ 1-3 ของนิวตัน
  - ตารางบันทึกผล 4.1, 4.2, 4.3 แบบ Strict Blank พร้อมฟังก์ชัน `calculateAllTables()`
  - คำถามท้ายการทดลองด้านการเตรียมหัวเชื้อแบคทีเรีย, Svedberg Unit ($S$), และ Isopycnic Density Gradient

### 8.2 ปฏิบัติการที่ 5 (Lab 05): การอนุรักษ์โมเมนตัม การชน และการดลในระบบชีวภาพ
- **3D Simulator**: `sim05_momentum_3d.html`
  - รางลมไร้ความเสียดทานความแม่นยำสูง (Precision Extruded Air Track 2.4 m, กล่องมวลปรับได้ Glider 1 & 2, โฟโตเกตอินฟราเรดคู่พร้อมตัวนับดิจิทัล)
  - ระบบเสียงสังเคราะห์จำลองลมแอร์ฮิส (Air Hiss), เสียงกระดอน (Bumper Bounce) และสัญญาณบี๊บโฟโตเกต
  - เลนส์ส่องเวกเตอร์โมเมนตัม 2D Loupe แสดง Phase Space และ Energy Partitioning
- **คู่มือปฏิบัติการ**: `lab05_momentum.php`
  - ชุดสมการ $\sum \vec{p}_i = \sum \vec{p}_f$, สัมประสิทธิ์การคืนสภาพ $e = -\frac{v_2' - v_1'}{v_2 - v_1}$, การดล $\vec{J} = \Delta \vec{p}$
  - ตารางบันทึกผล 5.1 (การชนยืดหยุ่น), 5.2 (การชนไม่ยืดหยุ่น), 5.3 (เครื่องดักจับละอองลอยชีวภาพ Inertial Impactor)
  - คำถามท้ายการทดลองด้านการสลายตัวของแบคทีเรียเมื่อตกกระทบพื้นผิว, การดักจับสปอร์เชื้อราในอากาศ, และ Stokes-Cunningham Impaction Number ($Stk$)

### 8.3 ปฏิบัติการที่ 6 (Lab 06): สมดุล แรงดันออสโมซิส และการซึมผ่านเยื่อหุ้มเซลล์
- **3D Simulator**: `sim06_osmosis_3d.html`
  - หลอดแก้ว U-Tube พร้อมเยื่อเลือกผ่านตรงกลาง (Semi-permeable Membrane Disk & Teflon Flange), ลำน้ำปรับระดับความสูงอัตโนมัติตามสมดุลไฮโดรสแตติก $\Delta P = \rho g \Delta h$
  - ห้องเซลล์จุลินทรีย์ 3 มิติ (3D Bacterial/Yeast Chamber) แสดงการเต่ง (Turgid) และการเกิดพลาสโมไลซิส (Plasmolysis) โดยเยื่อหุ้มเซลล์หดตัวแยกออกจากผนังเซลล์ Peptidoglycan อย่างสมจริง
  - แบบจำลองโมเลกุลน้ำและตัวถูกละลายแบบบราวเนียน (Brownian Water Particles & Solute Hydrated Ions)
  - เลนส์ส่องภาพตัดขวางเยื่อหุ้มเซลล์ 2D Loupe แสดงแรงดันเต่ง เวกเตอร์ฟลักซ์น้ำ $\vec{J}_v$ และเปอร์เซ็นต์การหดตัวของโพรโทพลาสต์
- **คู่มือปฏิบัติการ**: `lab06_equilibrium.php`
  - ชุดสมการ van 't Hoff ($\Pi = i M R T$), สมดุลไฮโดรสแตติก ($\Delta P = \rho g \Delta h$), แรงดันเต่ง ($P_{\text{turgor}} = \Pi_{\text{in}} - \Pi_{\text{out}}$), สมการเคเดม-คัตชัลสกี ($J_v = L_p (\Delta P - \sigma \Delta \Pi)$)
  - ตารางบันทึกผล 6.1 (U-Tube Osmometer), 6.2 (Yeast Cell Plasmolysis), 6.3 (Linear Regression $\Pi$ vs $MT$ หาค่า $R$)
  - คำถามท้ายการทดลองด้านกลไกยาปฏิชีวนะ $\beta$-lactam, Osmoregulation ของ Halophilic bacteria, และการออกแบบระบบ Reverse Osmosis (RO) ในงานชีววิศวกรรม

### 8.4 ปฏิบัติการที่ 7 (Lab 07): กลศาสตร์ชีวเคมีและโมเลกุลมอเตอร์
- **3D Simulator**: `sim07_molecular_motors_3d.html`
  - มอเตอร์ชีวภาพ 3 มิติ 2 โหมด: $\text{F}_0\text{F}_1$-ATP Synthase (c-ring rotor, ก้าน $\gamma$-stalk, $\alpha_3\beta_3$ catalytic hexamer, แขน $b_2\delta$ stator) และ Bacterial Flagellar Motor (MS/C-rings, MotA/B stators, rod, flexible hook, helical filament)
  - จำลองการไหลของกระแสโปรตอนผ่านเยื่อหุ้มเซลล์ (Phospholipid Bilayer Slab) และระบบสังเคราะห์เสียงฮัม FM Oscillator ตามความเร็วรอบ (Hz/RPM)
  - เลนส์ส่องกลไกแคทาไลติก 2D Loupe แสดง Boyer's Binding Change (Open $\to$ Loose $\to$ Tight) และการว่ายน้ำแบบ CCW Run / CW Tumble
  - แถบลอยตัว `#viewportDockBar` พร้อมปุ่ม ย่อ/ขยาย/ปิด/กู้คืน และขยายจอเต็มความกว้าง Panorama 3D
- **คู่มือปฏิบัติการ**: `lab07_energy.php`
  - ชุดสมการ Proton Motive Force ($\text{PMF} = \Delta \psi - \frac{2.303 RT}{F} \Delta\text{pH}$), ทอร์กหน่วงในของไหลเรย์โนลด์ต่ำ ($\tau = \gamma_{\text{rot}} \omega$), กำลังงานกล ($P_{\text{mech}} = \tau \omega$), ประสิทธิภาพ ($\eta$), จลนศาสตร์การสร้าง ATP ($R_{\text{ATP}} = 3 f$)
  - ตารางบันทึกผล 7.1 (ความเร็วรอบ vs PMF), 7.2 (ผลของความหนืดตัวกลาง $\eta$), 7.3 (จลนศาสตร์การสังเคราะห์ ATP ของ F₀F₁)
  - คำถามท้ายการทดลองด้าน Proton Uncouplers (DNP/CCCP), $\text{Na}^+$-driven flagella ใน *Vibrio cholerae*, และทฤษฎีหอยกาบของเพอร์เซลล์ (Purcell's Scallop Theorem)

### 8.5 ปฏิบัติการที่ 8 (Lab 08): คานและการเคลื่อนไหวเชิงกลระดับไมโครในระบบชีวภาพ
- **3D Simulator**: `sim08_nanomechanics_3d.html`
  - กล้องจุลทรรศน์แรงอะตอม 3 มิติ (Atomic Force Microscopy: AFM) พร้อมคานไมโครซิลิคอนเคลือบทอง (Gold-coated Cantilever), ปลายเข็มนาโนพีระมิด (Nanoscale Pyramidal Tip $R = 20\text{ nm}$), ระบบคานขยายด้วยแสงเลเซอร์ (Optical Lever Laser Ray) สะท้อนเข้าโฟโตไดโอดสี่ส่วน (QPD), และเพียโซสเตจ (Piezo Scanner Stage)
  - ตัวอย่างจุลินทรีย์ 4 ชนิด: *S. aureus* (Gram+ แข็งแกร่งสูง), *E. coli* (Gram- ยืดหยุ่น), *S. cerevisiae* (ยีสต์ผนังกลูแคน), และรยางค์พิลัส (Pilus Adhesin)
  - เลนส์สเปกโทรสโกปีแรง 2D Loupe ($F-z$ Force Curve Canvas) แสดงเส้นกราฟการเข้าใกล้ผิว การสัมผัส การกดจมตามกฎเฮิร์ตซ์ ($F \propto \delta^{3/2}$) และการดึงยืดฉีกขาดพันธะ
  - ระบบเสียงสังเคราะห์การเคลื่อนที่เพียโซและคลิกสัมผัสผิวระดับนาโน
  - แถบลอยตัว `#viewportDockBar` พร้อมปุ่ม ย่อ/ขยาย/ปิด/กู้คืน และขยายจอเต็มความกว้าง Panorama 3D
- **คู่มือปฏิบัติการ**: `lab08_machines.php`
  - ชุดสมการกฎของฮุกสำหรับคาน ($F = -k_c \Delta z$), การคำนวณค่าคงที่สปริงของคาน ($k_c = \frac{E w t^3}{4 L^3}$), แบบจำลองเฮิร์ตซ์ ($F = \frac{4}{3} \frac{E_{\text{cell}}}{1 - \nu^2} R^{1/2} \delta^{3/2}$), การแยกแยะระยะเพียโซกับการกดจม ($\Delta z_{\text{piezo}} = \Delta z_{\text{cant}} + \delta$), และแรงฉีกขาดพันธะพิลัส ($F_{\text{rupture}}$)
  - ตารางบันทึกผล 8.1 (การสอบเทียบค่าคงที่สปริง $k_c$ และระยะโก่งตัว), 8.2 (การกดจมแบบเฮิร์ตซ์และมอดุลัสยังก์ของผนังเซลล์), 8.3 (แรงยึดติดพื้นผิวและการฉีกขาดของรยางค์พิลัส)
  - คำถามท้ายการทดลองด้านการตรวจคัดกรองผลของยาปฏิชีวนะต่อผนังเซลล์ด้วย AFM (Nanomechanical Softening), พฤติกรรม Catch Bond ของรยางค์พิลัส FimH ในเชื้อก่อโรคทางเดินปัสสาวะ (UPEC), และการเปรียบเทียบช่วงแรงระหว่าง AFM กับ Optical Tweezers

### 8.6 ปฏิบัติการที่ 9 (Lab 09): อุณหพลศาสตร์และเทอร์โมไซเคิลเลอร์ PCR
- **3D Simulator**: `sim09_pcr_thermal_3d.html`
  - เครื่องเทอร์โมไซเคิลเลอร์ PCR 3 มิติ (PCR Thermal Cycler Chassis) บล็อกอลูมิเนียม 96 หลอด (96-Well Conical Block), แผ่นเพลเทียร์เทอร์โมอิเล็กทริก (Peltier Thermoelectric Modules), ฮีตซิงก์ระบายความร้อนพร้อมพัดลมคู่, ฝาอบความร้อนเปิด-ปิดได้ (Heated Lid 105°C), และหลอดทดลอง PCR ปรับเปลี่ยนสีตามอุณหภูมิจริง (95°C แดงเรืองแสง, 55°C ฟ้าคูล, 72°C เขียวเร่งสาย)
  - เลนส์จลนศาสตร์ DNA 2D Loupe แสดงเส้นกราฟ $T(t)$ แบบเรียลไทม์, สถานะการหลอมสายคู่เป็นสายเดี่ยว (Melting), ไพรเมอร์เข้าจับ (Annealing) และเอนไซม์ Taq สังเคราะห์สายใหม่ (Extension)
  - ระบบเสียงพัดลมระบายความร้อนสังเคราะห์และเสียงบี๊บเปลี่ยนสถานะทางความร้อน
  - แถบลอยตัว `#viewportDockBar` พร้อมปุ่ม ย่อ/ขยาย/ปิด/กู้คืน และขยายจอเต็มความกว้าง Panorama 3D
- **คู่มือปฏิบัติการ**: `lab09_heat.php`
  - ชุดสมการการนำความร้อนฟูเรียร์ ($q = -k A \frac{dT}{dx}$), ปรากฏการณ์เพลเทียร์ ($Q_c = \Pi_{\text{pelt}} I - \frac{1}{2} I^2 R - K \Delta T$), อุณหภูมิหลอมตัวไพรเมอร์ Wallace-Itakura ($T_m$), จลนศาสตร์การเพิ่มปริมาณ DNA ($N_n = N_0 \cdot 2^n$), และสมการ Real-time qPCR ($C_q$)
  - ตารางบันทึกผล 9.1 (ข้อมูลอุณหภูมิและอัตราการถ่ายโอนความร้อนในแต่ละขั้นตอน PCR), 9.2 (การเปรียบเทียบสมบัติการนำความร้อนของวัสดุบล็อก เงิน/ทองแดง/อลูมิเนียม/สแตนเลส), 9.3 (จลนศาสตร์การเพิ่มขยายปริมาณดีเอ็นเอ $0 - 35$ รอบ)
  - คำถามท้ายการทดลองด้านบทบาทอุณหพลศาสตร์ของฝาอบ 105°C ป้องกันการควบแน่น, เกณฑ์การตั้งค่า Annealing ($T_a$) จากค่า $T_m$ เพื่อเลี่ยง Primer-dimers, และการคำนวณปริมาณไวรัสเริ่มต้นจากค่า $\Delta C_q$ ในงานตรวจโรคโควิด-19 / HIV

### 8.7 ปฏิบัติการที่ 10 (Lab 10): ไฟฟ้า สนามแม่เหล็ก และเจลอิเล็กโทรโฟเรซิส
- **3D Simulator**: `sim10_electrophoresis_3d.html`
  - ตู้เจลอิเล็กโทรโฟเรซิสแนวนอนอะคริลิกใส (Horizontal Agarose Gel Tank) พร้อมถาดแคสต์เจลอกาโรส (0.8% - 2.0% w/v), 8 หลุมหยอดตัวอย่าง (Cathode Well Side), ลวดอิเล็กโทรดทองคำขาว (Platinum Wire Electrodes) พร้อมระบบอนุภาคฟองแก๊สอิเล็กโทรลิซิสลอยขึ้น ($2\text{H}_2\text{O} \to 2\text{H}_2\uparrow + \text{O}_2\uparrow$), สีย้อมติดตาม Bromophenol Blue / Xylene Cyanol, และแบนด์ดีเอ็นเอ 8 เลน (1 kb ladder, genomic DNA, linearized plasmid, 16S amplicon, pUC19 supercoiled isomers, total RNA, magnetotactic lysate)
  - แท่นกำเนิดรังสีอัลตราไวโอเลต UV Transilluminator (312 nm) สลับเปิด-ปิด เรืองแสงแถบดีเอ็นเอสีส้มสดใส (Ethidium Bromide) หรือสีเขียวนีออน (GelGreen)
  - ขดลวดแม่เหล็กเฮล์มโฮลทซ์คู่ (Helmholtz Coils) จำลองสนามแม่เหล็กสม่ำเสมอ $\vec{B}$ (0 - 50 mT) หมุนปรับทิศทางได้ พร้อมฝูงแบคทีเรีย <em>Magnetospirillum gryphiswaldense</em> ว่ายน้ำตามทอร์กแม่เหล็ก $\vec{\tau} = \vec{m} \times \vec{B}$
  - เลนส์ส่องเรติเคิล 2D Loupe 3 โหมด: (1) UV Gel Transilluminator Cam พร้อมสเกลไม้บรรทัด $R_f$, (2) กราฟเฟอร์กูสัน (Ferguson Plot: $\log_{10}\mu$ vs % Agarose), (3) กล้องจุลทรรศน์สนามมืดส่องสายแมกนีโตโซม (Darkfield Magnetosome Reticle)
  - ระบบเสียงสังเคราะห์หม้อแปลง DC 60 Hz hum ปรับระดับเสียงตามโวลต์, เสียงซู่ซ่าของฟองแก๊สอิเล็กโทรลิซิส, และเสียงสวิตช์รีเลย์แม่เหล็ก
  - แถบลอยตัว `#viewportDockBar` พร้อมปุ่ม ย่อ/ขยาย/ปิด/กู้คืน และขยายจอเต็มความกว้าง Panorama 3D
- **คู่มือปฏิบัติการ**: `lab10_electricity.php`
  - ชุดสมการสภาพเคลื่อนตัวของสารชีวโมเลกุลมีประจุ ($\mu = \frac{v}{E} = \frac{q}{6\pi \eta r_{\text{eff}}}$), สนามไฟฟ้าระหว่างขั้ว ($E = V/L$), กฎของโอห์มและความร้อนจูลในบัฟเฟอร์ ($I = V/R, P = I^2 R$), ความสัมพันธ์ขนาดดีเอ็นเอกับระยะทาง ($\log_{10}\text{bp} = a - b R_f$), สมการเฟอร์กูสัน ($\log_{10} \mu = \log_{10} \mu_0 - K_R \cdot \%T$), และทอร์กแม่เหล็ก ($\vec{\tau} = \vec{m} \times \vec{B}$)
  - ตารางบันทึกผล 10.1 (การสอบเทียบมาตรฐานขนาดดีเอ็นเอ 1 kb Ladder 10 แถบ), 10.2 (อิทธิพลของความเข้มข้นเจลอกาโรสและสนามไฟฟ้าต่อสภาพเคลื่อนตัว $\mu$), 10.3 (พลศาสตร์การวางตัวและการว่ายน้ำของแบคทีเรียแมกนีโตแทกติกในขดลวดเฮล์มโฮลทซ์)
  - คำถามท้ายการทดลองด้านการแยกชิ้นส่วนโครโมโซมขนาดใหญ่ด้วย Pulsed-Field Gel Electrophoresis (PFGE) ในเครือข่าย CDC PulseNet และกลไก DNA Reptation, โทโพโลยีของพลาสมิด Supercoiled Form I vs Linear Form III vs Relaxed Form II, และการประยุกต์ใช้ผลึกชีวภาพแมกนีโตโซม $\text{Fe}_3\text{O}_4$ ในการนำส่งยารักษามะเร็งแบบตรงเป้า (Magnetic Hyperthermia) และสารเพิ่มความเปรียบต่างภาพ MRI

### 8.8 ปฏิบัติการที่ 11 (Lab 11): ทัศนศาสตร์ กล้องจุลทรรศน์ และสเปกโทรโฟโตเมตรีชีวภาพ
- **3D Simulator**: `sim11_optics_3d.html`
  - กล้องจุลทรรศน์ชีววิทยาระดับวิจัย 3 มิติ (Research Compound & Fluorescence Microscope Chassis) พร้อมฐานเหล็กหล่อ, แขนกล้อง, แท่นวางสไลด์กลไก (Mechanical Stage), คอนเดนเซอร์แอบบีพร้อมไดอะแฟรมม่านตา, ลำกล้องตาคู่ (Binocular Head), จานหมุนเลนส์ใกล้วัตถุ 4 หัว (4x NA 0.10, 10x NA 0.25, 40x NA 0.65, 100x Oil Immersion NA 1.25), สไลด์ตัวอย่างจุลินทรีย์ 4 ชนิด (*B. subtilis*, *S. aureus*, *S. cerevisiae*, GFP-*E. coli*), และระบบหยดน้ำมันแช่เลนส์ (Immersion Oil $n = 1.518$)
  - เครื่องสเปกโทรโฟโตมิเตอร์ชีวภาพลำแสงคู่ (Double-Beam UV-Vis Bio-Spectrophotometer) ช่องใส่หลอดคิวเวตต์ควอตซ์มาตรฐาน 10x10 mm, แสงเลเซอร์โมโนโครเมเตอร์ทะลุผ่านสารละลาย, และระบบปรับความยาวคลื่น $\lambda$ (200 - 800 nm: 260 nm DNA, 280 nm Protein, 595 nm Bradford, 600 nm $\text{OD}_{600}$)
  - เลนส์ส่องเรติเคิล 2D Loupe 3 โหมด: (1) Eyepiece FOV Cam พร้อมสเกลไมโครมิเตอร์แท่น $10\,\mu\text{m}$ และ Airy Disk เบลอตามปุ่มปรับโฟกัสละเอียด, (2) กราฟสเปกตรัมการดูดกลืนแสง $A(\lambda)$ แบบสแกนต่อเนื่อง, (3) เส้นกราฟมาตรฐานเบียร์-แลมเบิร์ต ($A$ vs $c$) พร้อมจุดทดสอบ Unknown Sample
  - ระบบเสียงคลิกหัวเลนส์ใกล้วัตถุ และเสียงสเต็ปเปอร์มอเตอร์หมุนเกรตติงโมโนโครเมเตอร์
  - แถบลอยตัว `#viewportDockBar` พร้อมปุ่ม ย่อ/ขยาย/ปิด/กู้คืน และขยายจอเต็มความกว้าง Panorama 3D
- **คู่มือปฏิบัติการ**: `lab11_optics.php`
  - ชุดสมการกฎของสเนลล์ ($n_1 \sin\theta_1 = n_2 \sin\theta_2$), ขีดจำกัดการเลี้ยวเบนของแอบบี ($d = \frac{\lambda}{2\text{NA}} = \frac{\lambda}{2 n \sin\alpha}$), กฎของเบียร์-แลมเบิร์ต ($A = -\log_{10}(T) = \varepsilon c l$), อัตราส่วนความบริสุทธิ์กรดนิวคลีอิก ($A_{260}/A_{280}$), และจลนศาสตร์การเจริญเติบโตของแบคทีเรีย ($\text{OD}_{600}(t) = \text{OD}_0 \cdot e^{\mu_{\max} t}, g = \frac{\ln 2}{\mu_{\max}}$)
  - ตารางบันทึกผล 11.1 (สมบัติเชิงแสง กำลังขยาย และขีดจำกัดการแยกแยะของเลนส์ใกล้วัตถุ 4x, 10x, 40x, 100x Oil), 11.2 (การสร้างกราฟมาตรฐานโปรตีน BSA ด้วย Bradford Assay และการหาค่า Unknown Sample), 11.3 (จลนศาสตร์การเจริญเติบโตของ *E. coli* จากค่าความขุ่น $\text{OD}_{600}$ ตลอด 300 นาที)
  - คำถามท้ายการทดลองด้านกลไกเชิงฟิสิกส์ของน้ำมันแช่เลนส์ (Index Matching) ป้องกันการสะท้อนกลับหมด (TIR), การใช้อัตราส่วนสเปกตรัม $A_{260}/A_{280}$ และ $A_{260}/A_{230}$ ตรวจสอบการปนเปื้อนในงานสกัด DNA, และการก้าวข้ามขีดจำกัดแอบบีด้วยกล้องคอนโฟคอลพินโฮล (CLSM) และเทคโนโลยีซูเปอร์เรโซลูชัน (STED/STORM)

### 8.9 ปฏิบัติการที่ 12 (Lab 12): ฟิสิกส์นิวเคลียร์ กัมมันตภาพรังสี และการทำลายเชื้อจุลินทรีย์
- **3D Simulator**: `sim12_radioactivity_3d.html`
  - ตู้ปฏิบัติการฉายรังสีชีวภาพกำบังตะกั่วหนา 3 มิติ (Lead-Shielded Radiation Vault) พร้อมหน้าต่างสังเกตการณ์กระจกตะกั่วหนา 50 mm (Lead Glass Viewing Port), ลำแสงเรืองแสงสีม่วงรังสีไอออไนซ์จำลองการแผ่โฟตอนและอนุภาค, ป้อมบรรจุไอโซโทปรังสีหมุนปรับได้ (Source Carousel Turret) รองรับ 4 ไอโซโทปมาตรฐาน: โคบอลต์-60 ($^{60}\text{Co}$ แกมมา $1.17/1.33\text{ MeV}$), ซีเซียม-137 ($^{137}\text{Cs}$ แกมมา $662\text{ keV}$), ฟอสฟอรัส-32 ($^{32}\text{P}$ บีตา $1.71\text{ MeV}$), และคาร์บอน-14 ($^{14}\text{C}$ บีตา $156\text{ keV}$)
  - หัวตรวจวัดรังสีไกเกอร์-มึลเลอร์ (Geiger-Müller Tube Probe) พร้อมหน้าต่างไมกาบางเฉียบ (Thin Mica End-Window) และขั้วแอโนดทรงกระบอกสแตนเลส ติดตั้งบนรางวัดระยะทางความแม่นยำสูง (Precision Optical Rail Slider) ปรับระยะห่าง $r = 5 - 50\text{ cm}$
  - แท่นสอดแผ่นกำบังรังสี (Interchangeable Shielding Slot) รองรับตัวกลางและแผ่นกำบัง 6 ชนิด: อากาศ (None/Air), กระดาษเซลลูโลส (Cellulose Sheet), แผ่นอลูมิเนียมความหนาแน่น $2.70\text{ g/cm}^3$ หนา $2.0\text{ mm}$, และอิฐตะกั่วความหนาแน่น $11.34\text{ g/cm}^3$ หนา $5\text{ mm}$, $10\text{ mm}$, $20\text{ mm}$
  - แท่นวางจานเพาะเชื้อจุลินทรีย์เป้าหมาย (Microbial Inoculum Target Stage) พร้อมเชื้อจุลินทรีย์ 3 สายพันธุ์โมเดล: *Escherichia coli* ($D_{10} = 0.20\text{ kGy}$), *Bacillus pumilus* สปอร์ ($D_{10} = 1.70\text{ kGy}$ มาตรฐานทดสอบการฆ่าเชื้ออุปกรณ์การแพทย์), และ *Deinococcus radiodurans* สุดยอดแบคทีเรียทนรังสี ($D_{10} = 10.0\text{ kGy}$)
  - เลนส์ส่องเรติเคิล 2D Loupe 3 โหมด: (1) ออสซิลโลสโคปพัลส์ไอออไนเซชันไกเกอร์ (Geiger Townsend Avalanche Pulses & Dead Time $\tau \approx 100\,\mu\text{s}$), (2) กราฟการสลายตัวของกัมมันตรังสี $N(t) = N_0 e^{-\lambda t}$ พร้อมเส้นครึ่งชีวิต $T_{1/2}$, (3) กราฟการรอดชีวิตของจุลินทรีย์จากการฉายรังสี (Microbial Radiosurvival Curve: $\log_{10}(S) = -D / D_{10}$)
  - ระบบสังเคราะห์เสียง Web Audio จำลองเสียงคลิกแบบสุ่มปัวซง (Poisson Geiger Discharge Clicks) แปรผันตามอัตราการนับจริง (CPS), เสียงฮัมหม้อแปลงไฟฟ้าแรงสูง 900 V DC, และเสียงสัญญาณเตือนรังสีฉุกเฉิน Radiation Alarm (Buzzer Beep)
  - แถบลอยตัว `#viewportDockBar` พร้อมปุ่ม ย่อ/ขยาย/ปิด/กู้คืน, มุมมองกล้องพรีเซ็ต (Vault ISO, GM Detector, Shielding Slot, Microbial Target), และขยายจอเต็มความกว้าง Panorama 3D
- **คู่มือปฏิบัติการ**: `lab12_radioactivity.php`
  - ชุดสมการคณิตศาสตร์ฟิสิกส์นิวเคลียร์และชีววิทยารังสี: กฎการสลายตัวของกัมมันตรังสี ($N(t) = N_0 e^{-\lambda t}, A(t) = A_0 e^{-\lambda t}$), ความสัมพันธ์ของค่าครึ่งชีวิตและค่าคงตัวการสลายตัว ($T_{1/2} = \frac{\ln 2}{\lambda}$), กฎกำลังสองผกผันของระยะทาง ($I(r) = \frac{I_0 \cdot r_0^2}{r^2}$ หรือ $I \propto 1/r^2$), กฎการลดทอนของเบียร์-แลมเบิร์ตเชิงรังสี ($I(x) = I_0 e^{-\mu x}$ หรือ $I(x) = I_0 e^{-(\mu/\rho)(\rho x)}$), ความหนาครึ่งค่า ($HVL = \frac{\ln 2}{\mu}$), กฎการลดทอนทางรังสีชีววิทยา ($S = \frac{N}{N_0} = 10^{-D/D_{10}}$ หรือ $\log_{10}(N/N_0) = -\frac{D}{D_{10}}$), และการตรวจหาอายุโบราณคดีชีวภาพด้วยคาร์บอน-14 ($t = -\frac{1}{\lambda} \ln \frac{A}{A_0}$)
  - แถบเครื่องมือ Master Toolbar `#masterLabToolbar` พร้อมปุ่มเครื่องคิดเลขวิทยาศาสตร์, เอกสารอ้างอิงและสูตร, คู่มือการสุ่มตัวอย่าง, คลังข้อมูลสมบัติไอโซโทป, และระบบพิมพ์รายงาน PDF
  - ตารางบันทึกผลการทดลอง 3 ตอน (Strict Blank Tables):
    - ตอนที่ 1: ตาราง 12.1 การตรวจสอบกฎกำลังสองผกผันของระยะทาง ($r = 5 - 50\text{ cm}$)
    - ตอนที่ 2: ตาราง 12.2 การดูดกลืนและการลดทอนรังสีของวัสดุกำบัง (Air, Paper, Al, Pb 5/10/20mm) พร้อมคำนวณสัมประสิทธิ์การลดทอนเชิงเส้น $\mu$ และค่า $HVL$
    - ตอนที่ 3: ตาราง 12.3 การประเมินประสิทธิภาพการทำลายเชื้อจุลินทรีย์ด้วยรังสีแกมมา ($^{60}\text{Co}$) หาค่า $D_{10}$ ของ *E. coli*, *B. pumilus*, *D. radiodurans*
  - เครื่องคิดเลขคำนวณและประมวลผลผลลัพธ์อัตโนมัติในตาราง (Student Auto-Compute Assistance)
  - ส่วนการวิเคราะห์ วิจารณ์ผล และสรุปผลการทดลอง
  - คำถามท้ายการทดลอง 3 ข้อเชิงประยุกต์ลึกซึ้ง:
    1. การเปรียบเทียบกลไกการทำลายสารพันธุกรรม Direct Action vs Indirect Action ($\text{H}_2\text{O} \to \text{OH}^\bullet$) และกลไกชีวโมเลกุลอันยอดเยี่ยมของ *Deinococcus radiodurans* (Extended Synthesis-Dependent Strand Annealing - ESDSA, Polyploidy, Antioxidant Mn/Fe complexes)
    2. การคำนวณหาระยะเวลาการฉายรังสี (Sterilization Cycle Time) ของโรงงานฉายรังสีโคบอลต์-60 เพื่อให้ได้ค่าประกันความปลอดเชื้อ SAL $10^{-6}$ สำหรับอุปกรณ์การแพทย์ที่ปนเปื้อนสปอร์ *B. pumilus*
    3. การคำนวณหาอายุของโครงกระดูกมนุษย์โบราณและเรณูพืชป่าโบราณจากค่ากัมมันตภาพรังสี $^{14}\text{C}$ เทียบกับคาร์บอนในสิ่งมีชีวิตปัจจุบัน

---

## 9. สถาปัตยกรรมระบบพอร์ทัลหลัก ฐานข้อมูล และศูนย์ควบคุมอาจารย์ผู้สอน (Master Portal, Database & Instructor Admin Console)

### 9.1 หน้าพอร์ทัลศูนย์กลางรายวิชา (Unified Course Portal: `index.php`)
- หน้าแรกระดับมหาวิทยาลัยมาตรฐานสากล เชื่อมโยง 4 เสาหลักของรายวิชา 4011111:
  1. **สารบัญ 12 ปฏิบัติการชีวฟิสิกส์ 3D**: แสดงการ์ดทั้ง 12 แล็บพร้อมปุ่มตรงสู่ 3D Simulator และ E-Report
  2. **12 บทเรียนทฤษฎีและตำราเรียน**: ลิงก์ตรงสู่เนื้อหาบทเรียน `03_physics4microbio2026/index.php`
  3. **3D WebAR ArUco Scanner**: ระบบส่องกล้องสมาร์ทโฟนตรวจจับมาร์กเกอร์จำลองเครื่องมือ 3D
  4. **ระบบค้นหาคะแนนนักศึกษา (Student Self-Check)**: นักศึกษากรอกรหัสค้นหาผลคะแนนและข้อเสนอแนะอาจารย์ผ่าน AJAX API
  5. **ทางเข้าสู่ระบบหลังบ้านอาจารย์ (Instructor Portal)**: ลิงก์สู่ `admin/index.php` พร้อมเสียงต้อนรับ Web Speech Synthesis

### 9.2 ระบบฐานข้อมูลและ API หลังบ้าน (SQLite3 Central DB & REST API)
- **ฐานข้อมูล**: `virtual_lab/database/virtual_lab.db` (สิทธิ์ 777/666 รองรับ Web Server Write/Lock)
  - ตาราง `students`: บันทึกข้อมูลนักศึกษา รหัสนักศึกษา ชื่อ-สกุล สาขาวิชา หมู่เรียน
  - ตาราง `labs_catalog`: สารบัญ 12 ปฏิบัติการ พร้อมเป้าหมาย CLO และเครื่องมือ
  - ตาราง `lab_reports`: รายงานผลที่ส่ง ตารางผลการทดลอง JSON ค่าความแม่นยำ $R^2$ คำตอบควิซ คะแนนอาจารย์ และข้อเสนอแนะ
  - ตาราง `admin_users`: บัญชีอาจารย์ผู้สอน (ค่าเริ่มต้น: `admin` / `LEQs`)
- **REST API**: `virtual_lab/api/api.php`
  - `submit_report`: บันทึกรายงานแล็บออนไลน์เข้า SQLite
  - `admin_login`: ตรวจสอบสิทธิ์การเข้าใช้งานของอาจารย์
  - `admin_get_overview`: ดึงสถิตินักศึกษา รายงาน และแล็บแคตตาล็อก
  - `get_report_detail`: ดึงข้อมูลรายงานฉบับเต็มเพื่อการตรวจและประเมินผล
  - `instructor_grade`: บันทึกคะแนนและคอมเมนต์ข้อเสนอแนะของอาจารย์
  - `search_student_reports`: ระบบค้นหาประวัติการส่งรายงานของนักศึกษา
  - `export_csv`: ส่งออกไฟล์ CSV UTF-8 BOM รองรับภาษาไทยบน Excel

### 9.3 แดชบอร์ดหลังบ้านอาจารย์ผู้สอน (Dedicated Instructor Admin Dashboard: `admin/index.php`)
- ระบบยืนยันตัวตน Glassmorphism Login พร้อม Session Management
- แผงสรุปสถิติ KPI: จำนวนนักศึกษา, รายงานที่ส่ง, สัดส่วนตรวจแล้ว/รอตรวจ, ความแม่นยำเฉลี่ย
- 3 แท็บการทำงานหลัก:
  1. **Submissions & Grading Station**: ตารางกรองแยกตามแล็บและสถานะ พร้อมปุ่มเปิด "สถานีตรวจรายงาน" ดูตารางข้อมูลดิบ กราฟ สรุป วิจารณ์ ภาพหลักฐาน 3D และฟอร์มให้คะแนน/คอมเมนต์
  2. **Student Roster Matrix**: ตารางติดตามความก้าวหน้าของนักศึกษาทุกคนจำแนกครบ 12 แล็บ (L01 - L12)
  3. **Analytics & OBE Insights**: กราฟแท่ง Chart.js และรายงานสรุป CLO 1–4
- ระบบส่งออกคะแนนเป็น Excel / CSV ในคลิกเดียว

### 9.4 สคริปต์เชื่อมต่อรายงานแล็บอัตโนมัติ (Universal Submitter: `lab_online_submit.js`)
- สคริปต์ `03_physics4microbio2026/js/lab_online_submit.js` ถูกโหลดในทุกแล็บผ่าน `footer.php`
- แทรกปุ่ม **"ส่งรายงานให้อาจารย์ตรวจ (Submit to DB)"** ลงใน `#masterLabToolbar` โดยอัตโนมัติ
- ดึงข้อมูลจากตารางและช่องกรอกคำตอบทั้งหมด แล้วยิง POST ไปยัง `virtual_lab/api/api.php` พร้อมแจ้งรหัสรายงานทันที








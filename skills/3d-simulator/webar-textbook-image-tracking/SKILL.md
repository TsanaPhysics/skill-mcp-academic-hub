---
name: webar-textbook-image-tracking
description: >-
  สถาปัตยกรรม WebAR ส่องภาพเป้าหมายในตำราเรียนเพื่อจำลองวัตถุ 3 มิติ (Textbook Optical Image Tracking) ทำงานบนสมาร์ทโฟน 100% ผ่าน HTTPS, ซ่อนวัตถุจนกว่าจะส่องเจอภาพ, ระบบแถบนำทาง Bangchak Curve & Notch, Gyroscope Sensor Fusion, และ Web Audio Lock Chime
---

# WebAR Textbook Optical Image Tracking Architect
## มาตรฐานการสร้างเว็บแอป AR ส่องหน้าหนังสือเรียน แสดงแบบจำลองฟิสิกส์ 3 มิติ

### 1. ปรัชญาและหัวใจหลักของระบบ (Core Paradigms)

1. **Hidden Until Tracked (ซ่อนวัตถุ 3D จนกว่าจะส่องเจอภาพจริง)**:
   - เมื่อเปิดเข้าสู่โหมด AR กล้องหลังจะเปิดทำงานเต็มหน้าจอ โดยวัตถุ 3 มิติจะต้อง **ซ่อนอยู่เสมอ (`cavityRootGroup.visible = false`)**
   - แสดงกรอบเล็งไฮเทค (Reticle) พร้อมเส้นเลเซอร์สแกนเนอร์กวาดขึ้น-ลง (`.reticle-scan-line`)
   - **เมื่อกล้องส่องตรงกับภาพในหนังสือเท่านั้น (`isTargetLocked === true`) วัตถุ 3 มิติจึงจะปรากฏขึ้นมา (`visible = true`)** พร้อมแอนิเมชันขยายตัวลอยเด่น (Scale Pop-up Lerp)

2. **Smartphone Camera & Secure Context (HTTPS Pipeline)**:
   - เบราว์เซอร์สมาร์ทโฟน (iOS Safari, Android Chrome) บังคับให้การเรียกใช้กล้อง (`navigator.mediaDevices.getUserMedia`) ต้องอยู่ภายใต้ **Secure Context (HTTPS เท่านั้น)**
   - บน iOS Safari แท็ก `<video>` จำเป็นต้องมีแอตทริบิวต์:
     ```html
     <video id="camera-video" autoplay playsinline webkit-playsinline muted></video>
     ```
     หากขาด `muted` หรือ `playsinline` เบราว์เซอร์ iOS จะปฏิเสธการสตรีมทันที
   - ใช้ระบบ **Multi-level Fallback Constraints**:
     1. `{ video: { facingMode: { ideal: 'environment' }, width: { ideal: 1280 }, height: { ideal: 720 } } }`
     2. `{ video: { facingMode: 'environment' } }`
     3. `{ video: true }`

3. **Transparent WebGL Alpha Layer**:
   - `WebGLRenderer` ต้องตั้งค่า `{ antialias: true, alpha: true }`
   - เมื่อเข้าสู่โหมด AR คอนเทนเนอร์ `#webgl-canvas-container` และ `body` ต้องถูกบังคับให้โปร่งใส 100%:
     ```css
     body.ar-active, body.ar-active #webgl-canvas-container {
       background: transparent !important;
     }
     #camera-video {
       position: fixed; inset: 0; width: 100vw; height: 100vh; object-fit: cover; z-index: 0; display: none;
     }
     ```

4. **Real-Time Optical Target Recognition (ตรวจจับภาพบนหน้ากระดาษ)**:
   - ดึงเฟรมจากกึ่งกลางกรอบเล็งลงใน Offscreen Canvas ขนาด 120x120 พิกเซล
   - วิเคราะห์ความต่างระหว่างพื้นผิวกระดาษหนังสือสีขาวด้านนอก ($r > 46$ พิกเซล, $L_{\text{outer}} > 50$) กับโครงสร้างภาพวาดวงจร/อุปกรณ์สีเข้มตรงกลาง ($r < 34$ พิกเซล, $L_{\text{inner}}$)
   - เมื่อ $L_{\text{outer}} - L_{\text{inner}} > \Delta_{\text{threshold}}$ ติดต่อกัน 2-3 เฟรม ระบบจะสั่งล็อกเป้าหมายทันที

5. **Gyroscope 6-DOF Sensor Fusion**:
   - รับค่ามุมเอียงจาก `window.addEventListener('deviceorientation', ...)`
   - ชดเชยการเอียงของสมาร์ทโฟน ($\beta$) และการหมุน ($\gamma$) เข้าสู่โมเดล 3D แบบเรียลไทม์ ทำให้วัตถุดูลอยติดแน่นอยู่บนระนาบของหนังสือจริง

6. **Bangchak-Style Curved Scoop Bottom Bar (`sciexhub2026`)**:
   - แถบนำทางด้านล่างหล่อด้วย SVG Path โค้งเว้ารับปุ่มตรงกลาง พร้อมหลุมวงรีไฮไลต์สะท้อนแสงเกรเดียนท์ (Molded Recessed Dish)
   - ปุ่มกลางเป็น **3D Floating Action Gem** ขนาด 58px ลอยเด่นพร้อมแสงสะท้อนทรงกลม
   - ปุ่มแท็บด้านข้างเป็น **Claymorphism 3 มิติ** มีแสงเงาตกกระทบ (Specular Gloss) และไฟแสดงสถานะนีออน (Active Indicator Dot)

7. **Ultra-Sharp 3D PBR Studio Rendering (ความคมชัดและแสงเงาสมจริงระดับพรีเมียม)**:
   - กำหนดค่า `devicePixelRatio = Math.min(window.devicePixelRatio || 1, 2.2)` เพื่อป้องกันภาพเบลอบนหน้าจอ Retina และ OLED
   - ใช้ Color Space มาตรฐานอุตสาหกรรม: `renderer.outputColorSpace = THREE.SRGBColorSpace`
   - ระบบ Tone Mapping ระดับภาพยนตร์: `renderer.toneMapping = THREE.ACESFilmicToneMapping` และ `renderer.toneMappingExposure = 1.15`
   - การจัดแสงแบบสตูดิโอ 3 ทิศทาง (Three-Point Studio Lighting): แสงหลัก Key Light, แสงลบเงา Fill Light, และแสงขอบคู่ Dual Rim Backlights (`#00f0ff` และ `#ec4899`) เพื่อขับเน้นมิติความลึกของโมเดล 3D และอนุภาค

8. **Ultra-Translucent Dark Glassmorphism Sidebars (แถบข้างโปร่งแสงพิเศษ)**:
   - พื้นหลังแถบข้าง DATA และ CTRL ต้องโปร่งใสพิเศษ: `background: rgba(2, 6, 23, 0.18)` ร่วมกับ `backdrop-filter: blur(10px)` และ `-webkit-backdrop-filter: blur(10px)`
   - การ์ดและกลุ่มพารามิเตอร์ภายในใช้สีโปร่งใส `rgba(15, 23, 42, 0.35)` ขอบ `rgba(255, 255, 255, 0.1)` ทำให้อ่านค่าตัวเลขและกราฟฟิกได้คมชัด 100% โดยไม่บดบังภาพวิดีโอจากกล้อง AR หรือฉาก 3D ด้านหลัง

9. **Touch & Slide Gesture Navigation Engine (ระบบสัมผัสและสไลด์ควบคุมแถบ)**:
   - รองรับทั้งการแตะ (Click / Tap) และการสไลด์ด้วยนิ้ว (Touch Drag / Swipe) บนปุ่มแท็บ `#btnDockTabLeft` (DATA) และ `#btnDockTabRight` (CTRL)
   - แท็บซ้าย (DATA): สไลด์นิ้วไปทางขวา $\ge 35\text{px}$ เพื่อเปิดแถบ, สไลด์ไปทางซ้าย $\le -35\text{px}$ เพื่อปิดแถบ
   - แท็บขวา (CTRL): สไลด์นิ้วไปทางซ้าย $\le -35\text{px}$ เพื่อเปิดแถบ, สไลด์ไปทางขวา $\ge 35\text{px}$ เพื่อปิดแถบ
   - มีสัญลักษณ์นำทางการสไลด์แบบลอยตัว (`.dock-slide-cue`) ปรากฏพร้อมอนิเมชันลูกศรชี้ทิศทาง และจางหายไปอัตโนมัติเมื่อแถบเปิดเต็มที่

10. **Universal Dynamic Binding & Telemetry Engine (ผูกข้อมูลและการควบคุมอัตโนมัติทุกภาพ)**:
    - รองรับฟังก์ชัน `renderParamControls(targetId)` และ `renderTelemetry(targetId)` แบบไดนามิก ผูกเข้ากับทุกโมเดลใน `TARGET_CATALOG`
    - เมื่อผู้เรียนเลื่อนสไลเดอร์ปรับค่าในแถบ CTRL (เช่น ความต่างศักย์ $V$, ความถี่ $\nu$, อุณหภูมิ $T$, มุมกระเจิง $\theta$) ระบบจะคำนวณและอัปเดตโมเดล 3D ทันที
    - ข้อมูลในแถบ DATA (Telemetry) จะคำนวณค่าทางกายภาพสด (เช่น $\lambda_{\text{dB}}$, $\Delta\lambda$, ศักย์หยุดยั้ง $V_0$, อัตราการดูดกลืน) และเรนเดอร์ลงใน UI แบบ 60 FPS ไร้รอยต่อ

---

### 2. โครงสร้างแม่แบบไฟล์ WebAR Tracking HTML

```html
<!DOCTYPE html>
<html lang="th">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
  <title>[ชื่อการทดลอง] — WebAR Textbook Tracking</title>
  
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">
  <script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>
  <script src="https://cdn.jsdelivr.net/npm/three@0.128.0/examples/js/controls/OrbitControls.js"></script>

  <style>
    /* 1. Base Reset & Fullscreen */
    * { box-sizing: border-box; margin: 0; padding: 0; user-select: none; -webkit-tap-highlight-color: transparent; }
    body { background: #030712; color: #f8fafc; font-family: 'Prompt', sans-serif; overflow: hidden; height: 100vh; width: 100vw; }
    
    #webgl-canvas-container {
      position: absolute; inset: 0; z-index: 2;
      background: radial-gradient(circle at 50% 30%, #0f1d38 0%, #030712 90%);
      transition: background 0.25s ease;
    }
    body.ar-active, body.ar-active #webgl-canvas-container {
      background: transparent !important;
    }

    /* 2. Video Feed */
    #camera-video {
      position: fixed; inset: 0; width: 100vw; height: 100vh; object-fit: cover; z-index: 0; display: none; background: #000;
    }

    /* 3. AR Reticle with Scanning Laser */
    #ar-reticle {
      position: absolute; top: 50%; left: 50%; transform: translate(-50%, -50%);
      width: min(340px, 75vw); height: min(340px, 75vw);
      border: 2px dashed rgba(0, 240, 255, 0.6); border-radius: 20px; z-index: 30;
      display: none; pointer-events: auto; cursor: pointer; box-shadow: 0 0 30px rgba(0, 240, 255, 0.25);
      overflow: hidden;
    }
    .reticle-corner { position: absolute; width: 24px; height: 24px; border: 3px solid #00f0ff; }
    .rc-tl { top: -2px; left: -2px; border-right: none; border-bottom: none; border-radius: 12px 0 0 0; }
    .rc-tr { top: -2px; right: -2px; border-left: none; border-bottom: none; border-radius: 0 12px 0 0; }
    .rc-bl { bottom: -2px; left: -2px; border-right: none; border-top: none; border-radius: 0 0 0 12px; }
    .rc-br { bottom: -2px; right: -2px; border-left: none; border-top: none; border-radius: 0 0 12px 0; }
    
    .reticle-scan-line {
      position: absolute; left: 0; right: 0; height: 3px;
      background: linear-gradient(90deg, transparent, #00f0ff, #fff, #00f0ff, transparent);
      box-shadow: 0 0 16px #00f0ff;
      animation: scanLaser 2.2s infinite ease-in-out;
    }
    @keyframes scanLaser {
      0% { top: 4%; opacity: 0.2; }
      50% { top: 94%; opacity: 1; }
      100% { top: 4%; opacity: 0.2; }
    }
    #ar-reticle.locked .reticle-scan-line { display: none; }
    #ar-reticle.locked { border-color: #10b981 !important; box-shadow: 0 0 45px rgba(16, 185, 129, 0.7) !important; }
    #ar-reticle.locked .reticle-corner { border-color: #10b981 !important; }

    /* 4. Bangchak Bottom Navigation */
    #mobileBottomNav {
      position: fixed; bottom: 0; left: 0; width: 100vw; height: 80px; z-index: 50; display: flex; align-items: flex-end;
    }
    /* SVG Scoop background & Center 58px Gem Button */
  </style>
</head>
<body>
  <!-- Reticle -->
  <div id="ar-reticle">
    <div class="reticle-corner rc-tl"></div><div class="reticle-corner rc-tr"></div>
    <div class="reticle-corner rc-bl"></div><div class="reticle-corner rc-br"></div>
    <div class="reticle-scan-line"></div>
    <div class="reticle-tag">🎯 นำกล้องส่องไปที่ ภาพที่ X.X ในหนังสือ</div>
  </div>

  <video id="camera-video" autoplay playsinline webkit-playsinline muted></video>
  <div id="webgl-canvas-container"></div>
  
  <script>
    // Three.js Scene Setup with alpha: true
    const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true });
    renderer.setSize(window.innerWidth, window.innerHeight);
    document.getElementById('webgl-canvas-container').appendChild(renderer.domElement);

    const modelGroup = new THREE.Group();
    modelGroup.visible = false; // สำคัญมาก: เริ่มต้นต้องซ่อนไว้เสมอ!
    scene.add(modelGroup);

    // Multi-level Camera Stream Handler
    async function startCamera() {
      if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) {
        alert("โปรดเข้าใช้งานผ่านลิงก์ HTTPS บน GitHub Pages เพื่อเปิดกล้อง AR");
        return;
      }
      try {
        let stream = null;
        try {
          stream = await navigator.mediaDevices.getUserMedia({
            video: { facingMode: { ideal: 'environment' }, width: { ideal: 1280 }, height: { ideal: 720 } }
          });
        } catch(e) {
          stream = await navigator.mediaDevices.getUserMedia({ video: true });
        }
        const video = document.getElementById('camera-video');
        video.srcObject = stream;
        video.style.display = 'block';
        document.body.classList.add('ar-active');
        await video.play();
      } catch(err) {
        alert("ไม่สามารถเข้าถึงกล้องได้: " + err.message);
      }
    }
  </script>
</body>
</html>
```

---

### 3. ระบบสแกนเนอร์ AR หลายเป้าหมายอัตโนมัติ (Universal Multi-Target Architecture)

ในกรณีที่ผู้เรียนพลิกอ่านตำราเรียนไปตามหน้าต่างๆ และต้องการใช้กล้องสมาร์ทโฟนส่องภาพใดก็ได้ โดยไม่ต้องกดสลับหน้าเว็บไปมา ให้ใช้สถาปัตยกรรม **Universal Multi-Target Catalog & Dynamic Scene Swapping**:

1. **พจนานุกรมลงทะเบียนเป้าหมาย (TARGET_CATALOG)**:
   ```javascript
   const TARGET_CATALOG = {
     fig1: {
       id: 'fig1',
       title: 'ภาพที่ 1.1 แบบจำลองโพรงรังสีวัตถุดำ',
       subtitle: 'Blackbody Radiation Cavity',
       icon: 'fa-sun', color: '#f59e0b',
       image: 'target_fig1_blackbody_cavity.png',
       initModel: buildFig1Model
     },
     fig2: {
       id: 'fig2',
       title: 'ภาพที่ 1.2 หลอดทดลองโฟโตอิเล็กทริก',
       subtitle: 'Photoelectric Vacuum Tube Apparatus',
       icon: 'fa-bolt', color: '#00f0ff',
       image: 'target_fig2_photoelectric_apparatus.png',
       initModel: buildFig2Model
     },
     fig3: {
       id: 'fig3',
       title: 'ภาพที่ 2.1 การทดลองเดวิสสัน-เจอร์เมอร์',
       subtitle: 'Davisson-Germer Electron Diffraction',
       icon: 'fa-ring', color: '#ec4899',
       image: 'target_fig3_davisson_germer.png',
       initModel: buildFig3Model
     }
   };
   ```

2. **ระบบวิเคราะห์ลายพิมพ์แสงแบบเรียลไทม์ (Optical Feature Classification)**:
   - ดึงเฟรมจากกล้องกึ่งกลางกรอบเล็งมาประมวลผลขนาด 120x120 พิกเซล
   - วิเคราะห์เวกเตอร์คุณลักษณะ 4 มิติ:
     1. $L_{\text{outer}}$ และ $L_{\text{inner}}$: ยืนยันว่าเป็นกระดาษตำราเรียนสีขาวที่มีรูปวาดลายเส้นสีเข้ม
     2. $V_{\text{ratio}} = \frac{L_{\text{top}} - L_{\text{bottom}}}{L_{\text{top}} + L_{\text{bottom}}}$: ความไม่สมมาตรแนวตั้ง (เช่น ผลึกนิกเกิลสีเข้มวางหนาแน่นอยู่ครึ่งล่างในภาพที่ 2.1)
     3. $H_{\text{ratio}} = \frac{L_{\text{left}} - L_{\text{right}}}{L_{\text{left}} + L_{\text{right}}}$: ความไม่สมมาตรแนวนอน (ทิศทางปืนยิงอิเล็กตรอน หรือหน้าต่างควอตซ์)
     4. Radial Cavity Symmetry: ค่าความสมมาตรตามแนวรัศมีทรงกลม (ภาพที่ 1.1)
   - สลับโมเดล 3D แบบอัตโนมัติทันทีที่เงื่อนไขคงที่ 2 เฟรมต่อเนื่อง พร้อมเล่นเสียงไซเบอร์ล็อกเป้า

3. **แถบเลือกเป้าหมายแบบด่วน (Target Quick-Selector Carousel)**:
   - วาง Glass Pill Bar ด้านบนหน้าจอ ประกอบด้วยปุ่ม:
     - `[⚡ สแกนอัตโนมัติ (AI Auto)]` (โหมดมาตรฐาน)
     - `[ภาพที่ 1.1 โพรงวัตถุดำ]`
     - `[ภาพที่ 1.2 โฟโตอิเล็กทริก]`
     - `[ภาพที่ 2.1 เดวิสสัน-เจอร์เมอร์]`
   - มอบความยืดหยุ่นให้ผู้เรียนสามารถบังคับล็อกเป้าหมายเฉพาะภาพได้ แม้ในสภาพแสงน้อย

4. **การสลับฉาก 3D แบบ Zero-GC (Zero Garbage Collection Scene Swapping)**:
   - ทุกโมเดลถูกสร้างและเก็บไว้ในหน่วยความจำตั้งแต่ต้น และผูกเข้ากับ `masterGroup`
   - การสลับเป้าหมายทำเพียงแค่ `group.visible = true/false` โดยไม่ต้อง `dispose()` หรือสร้าง Mesh ใหม่ เพื่อป้องกันปัญหาภาพกระตุก (Jank/Frame Drop) บนสมาร์ทโฟน

5. **ลิ้นชักปรับแต่งพารามิเตอร์แบบปรับตัว (Adaptive Parameter Drawer)**:
   - เมื่อล็อกเป้าหมายภาพใด ลิ้นชักปรับค่าด้านล่างและค่า Telemetry สดจะเปลี่ยนไปตามพารามิเตอร์ของภาพนั้นๆ โดยอัตโนมัติ

---

### 4. ขั้นตอนการนำสกิลไปประยุกต์ใช้กับภาพถัดไปในตำรา (Workflow Checklist)

1. **ระบุภาพเป้าหมายในตำราเรียน (e.g. ภาพที่ 1.2, 1.3, 2.1, 4.2)**:
   - ตรวจสอบไฟล์ LaTeX บทเรียน (`chapters/chXX_*.tex`)
   - นำโค้ด TikZ หรือภาพแผนภาพมาเรนเดอร์เป็นไฟล์ `target_figX_*.png` สำหรับใช้เป็น Tracking Marker
2. **สร้างแบบจำลอง 3D เชิงกายภาพ (Physical 3D Model with PBR)**:
   - ขึ้นรูปโครงสร้างหลักด้วย Three.js (หลอดแก้วสุญญากาศ, ลำอิเล็กตรอน, แผ่นโลหะ, ลำแสงสเปกตรัม)
   - เพิ่มระบบ Particle System จำลองการเคลื่อนที่ของอนุภาคควอนตัม
3. **ลงทะเบียนใน TARGET_CATALOG และ Universal Scanner**:
   - เพิ่มคีย์ของภาพใน `TARGET_CATALOG` พร้อมระบุไอคอน สี และโมเดล 3D
   - เพิ่มตัวเลือกใน Target Carousel Bar
4. **ปรับใช้ Bangchak-Style Bottom Nav**:
   - 4 แท็บฟังก์ชัน (ปรับค่าการทดลอง, ข้อมูลฟิสิกส์สด, ดูรูปตำรา, สลับมุมมอง)
   - ปุ่มกลางอัญมณี 3D ทรงกลมลอยตัว 58px สำหรับเปิด/ปิดกล้อง AR และสลับโหมด 3D Lab
5. **อัปเดต Service Worker & PWA Cache**:
   - ปรับเวอร์ชัน Cache ใน `sw.js` (e.g. `v8`, `v9`)
   - เพิ่มการ์ดเข้าใช้งานใน `index.html` และทดสอบผ่าน HTTPS GitHub Pages

---

### 5. มาตรฐานการจัดเก็บและสร้างภาพเป้าหมายเชิงระบบ (Systematic Target Directory & 300 DPI Pipeline)

เพื่อให้การจับคู่ระหว่างภาพในเล่มหนังสือ (`main.pdf`) กับระบบประมวลผลภาพบนกล้อง WebAR มีความแม่นยำสูงสุด ให้ยึดโครงสร้างและขั้นตอนปฏิบัติดังนี้:

1. **โครงสร้างไดเรกทอรีมาตรฐาน (`targets/`)**:
   ```text
   targets/
   ├── README.md                                 # แค็ตตาล็อกรวบรวมรายการ target ทั้งหมด
   ├── ar_markers_sheet_page1.png                # แผ่นมาร์กเกอร์ขนาดใหญ่สำหรับพิมพ์ A4
   ├── ar_markers_sheet_page2_ch01.png           # แผ่นมาร์กเกอร์รวมบทที่ 1
   ├── ar_markers_sheet_page3_ch02.png           # แผ่นมาร์กเกอร์รวมบทที่ 2
   ├── ch01/                                     # Target ประจำบทที่ 1 (300 DPI)
   │   ├── target_ch01_fig01_blackbody_spectrum.png
   │   ├── target_ch01_fig02_blackbody_cavity.png
   │   └── ...
   └── ch02/                                     # Target ประจำบทที่ 2 (300 DPI)
       ├── target_ch02_fig01_davisson_germer.png
       ├── target_ch02_fig02_phase_group_velocity.png
       └── ...
   ```

2. **ขั้นตอนการเรนเดอร์ภาพเป้าหมายคมชัดสูง 300 DPI (Direct TikZ-to-Target)**:
   - สกัดเฉพาะโค้ด TikZ หรือเวกเตอร์ของรูปภาพออกมาเป็นเอกสาร `standalone`
   - ใส่กรอบสีดำความหนา $\ge 2.5\text{pt}$ เพื่อสร้าง Gradient Edge ชัดเจนรอบภาพ
   - คอมไพล์ด้วย XeLaTeX แล้วแปลงเป็น PNG ด้วยคำสั่ง:
     ```bash
     pdftoppm -png -r 300 target_chXX_figYY.pdf target_chXX_figYY
     ```
   - คัดลอกภาพไปยัง `targets/chXX/` และสร้าง Alias ใน `webar_simulators/` สำหรับรองรับการโหลดผ่าน HTTP

3. **มาตรฐานการฝังป้าย AR Marker Badge ใน LaTeX (`\armarkerbadge`)**:
   - ทุกภาพในเล่มหนังสือที่มีระบบจำลอง 3 มิติ จะต้องมีคำสั่ง:
     ```latex
     \armarkerbadge{figX_Y}{ภาพที่ X.Y ชื่อหัวข้อการทดลอง}
     ```
   - ภายในคำสั่งจะสร้างรหัส QR เวกเตอร์เจาะจงเป้าหมาย:
     `https://tsanaphysics.github.io/ar-Quantum/ar_universal_tracking.html?target=figX_Y&ar=1`
   - พร้อมกรอบสีเข้มและรหัสประจำภาพ (Target ID) เพื่อให้ผู้เรียนสแกนหรือส่องด้วยกล้อง AR ได้ทันที

4. **การลงทะเบียนใน TARGET_CATALOG พร้อมภาพอ้างอิง (Template Matching)**:
   - ทุกเป้าหมายใน `TARGET_CATALOG` ต้องระบุพร็อพเพอร์ตี `image: 'target_xxx.png'` ชัดเจน (ห้ามตั้งเป็น `null`)
   - ระบบจะโหลดภาพเป้าหมายเข้าสู่ Image Template Matcher ใน Offscreen Canvas เพื่อเปรียบเทียบ Normalized Cross-Correlation (NCC) กับเฟรมกล้องสด

---

### 6. แนวทางบูรณาการเครื่องมือ MCP (MCP Integration & Automation Workflow)

เพื่อเพิ่มความรวดเร็วและแม่นยำในการพัฒนา WebAR และหนังสือตำราเรียน ให้ผสานการทำงานร่วมกับ MCP Servers ที่เกี่ยวข้อง ดังนี้:

1. **GitHub MCP (`github`, `github-tsanaphy2023`, `github-jirapatc-microb`)**:
   - **บทบาท:** จัดการเวอร์ชันและการดีพลอย (Continuous Deployment) ของเว็บแอป WebAR ขึ้นสู่ GitHub Pages
   - **เวิร์กโฟลว์:**
     - ตรวจสอบความถูกต้องของสคริปต์ JavaScript ด้วย Node.js ก่อน push
     - ซิงค์โค้ดของ `webar_simulators` ไปยัง `git@github.com:TsanaPhysics/ar-Quantum.git` บนกิ่ง `main`
     - นำ URL HTTPS (เช่น `https://tsanaphysics.github.io/ar-Quantum/ar_universal_tracking.html`) ไปสร้างเป็น QR Code เวกเตอร์ในไฟล์ LaTeX ของแต่ละบททันที

2. **Filesystem Smartfarm MCP (`filesystem-smartfarm`)**:
   - **บทบาท:** อ่าน เขียน และจัดการไฟล์ข้ามไดเรกทอรีระหว่าง Source Code ของตำรา (`chapters/*.tex`), สคริปต์ TikZ สำหรับเรนเดอร์ภาพเป้าหมาย, และโปรเจกต์ WebAR
   - **เวิร์กโฟลว์:**
     - ตรวจสอบการอ้างอิง `\label{fig:...}` และ `\caption{...}` ในไฟล์บทเรียน เพื่อให้ชื่อและเลขภาพใน `TARGET_CATALOG` ตรงกัน 100%
     - อัปเดต Marker sheets และรูปภาพประกอบใน `webar_simulators/assets/` แบบอัตโนมัติ

3. **3D MCP Tools (`openscad-3d`, `blender-3d`)**:
   - **บทบาท:** ออกแบบและส่งออกเรขาคณิต 3 มิติเชิงกลไกที่ซับซ้อน (เช่น แท่นผลึกนิกเกิล, วงจรควอนตัม, โพรงรังสี, โครงสร้างผลึกอะตอม)
   - **เวิร์กโฟลว์:**
     - ใช้ OpenSCAD หรือ Blender เพื่อทดสอบมุมมอง แสงเงา และสัดส่วนทางเรขาคณิตที่ถูกต้องตามหลักฟิสิกส์
     - สกัดพิกัด (Vertices/Normals) หรือพารามิเตอร์เชิงมิติเพื่อนำมาเขียนเป็น Three.js Parametric Geometries ในโค้ดเว็บแอป




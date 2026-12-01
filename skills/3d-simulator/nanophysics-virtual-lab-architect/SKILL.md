---
name: nanophysics-virtual-lab-architect
description: >-
  สถาปัตยกรรมเว็บแอปนาโนเทคโนโลยีเชิงฟิสิกส์ (Physical Nanotechnology 4014971), ห้องปฏิบัติการเสมือนจริง 3 มิติ NanoLab 3D Hub & NanoScope, ระบบตรวจประเมินผลผู้เรียน OBE Analytics (CLO 1-4, CT Pillars), Dark Glassmorphism Teacher CMS, และระบบความปลอดภัยป้องกัน CSP สไตล์ ผศ.ดร.ชีวะ ทัศนา สาขาวิชาฟิสิกส์ มรภ.รำไพพรรณี
---

# 🔬 RBRU Physical Nanotechnology & NanoLab 3D Architect
## สถาปัตยกรรมเว็บแอปการเรียนรู้ ห้องปฏิบัติการเสมือนจริง 3 มิติ และระบบบริหารจัดการผู้เรียน OBE

**RBRU Physical Nanotechnology Architect** คือกรอบมาตรฐานสถาปัตยกรรมระดับ Masterclass สำหรับการพัฒนาและดูแลระบบนิเวศการเรียนรู้นาโนเทคโนโลยีเชิงฟิสิกส์ รายวิชา **4014971 นาโนเทคโนโลยีเชิงฟิสิกส์ (Physical Nanotechnology)** คณะวิทยาศาสตร์และเทคโนโลยี มหาวิทยาลัยราชภัฏรำไพพรรณี ภายใต้การบริหารจัดการของ **ผู้ช่วยศาสตราจารย์ ดร.ชีวะ ทัศนา** (สาขาวิชาฟิสิกส์) ออกแบบเพื่อนักศึกษาสาขาวิชาฟิสิกส์ (วท.บ. 4 ปี) 100%

---

## 🏛️ 1. ภาพรวมสถาปัตยกรรมระบบ (System Architecture)

```mermaid
graph TD
    User["👨‍🎓 นักศึกษาสาขาวิชาฟิสิกส์"] --> Portal["🌐 Web Portal (index.html)<br>• 15 สัปดาห์เนื้อหาเข้มข้น + MathJax 3<br>• สไลด์ภาพวิทยาศาสตร์ 3D Pixar Style<br>• แบบฝึกหัดและใบงานคำนวณสด"]
    User --> NanoLab["🧊 NanoLab 3D Hub & NanoScope<br>• 12 การทดลองเสมือนจริง 60 FPS<br>• MediaPipe Hands Touchless AR<br>• Web Audio Synthesizer<br>• PVD / XRD / AFM / STM Simulators"]
    
    Instructor["👨‍🏫 ผู้สอน (ผศ.ดร.ชีวะ ทัศนา)"] --> AdminCMS["🔐 Teacher Backend CMS (admin.php)<br>• Dark HUD Glassmorphism<br>• รายงานและคะแนนสด SQLite3<br>• ทะเบียนนักศึกษาฟิสิกส์ 5 ท่าน<br>• 4 CT Pillars & CLO 1–4 Mastery"]
    Instructor --> AdminLab["🧪 ตรวจแล็บ 3D (admin_labs.php)<br>• พารามิเตอร์ตัวอย่างไม่ทราบค่า (HMAC)<br>• ประเมินค่าความคลาดเคลื่อนเทียบโมเดลฟิสิกส์"]

    Portal --> API["🛡️ Secure Backend API (api/...)"]
    NanoLab --> API
    AdminCMS --> API
    AdminLab --> API

    API --> SQLite[("🗄️ SQLite3 Database<br>• course_database.sqlite3<br>• students / learner_analytics<br>• submissions / evaluations")]
    API --> SecurityCore["🔒 Cyber-Security Core<br>• Anti-CSP Leakage Engine<br>• Lax Cookie & Session Management<br>• CSRF Token Validation"]
```

---

## 📚 2. โครงสร้างหลักสูตร 15 สัปดาห์ (TQF-3 Nanotechnology Curriculum)

| สัปดาห์ | หัวข้อการเรียนรู้ (Curriculum Topics) | ทฤษฎีและสมการฟิสิกส์แกนกลาง | ห้องปฏิบัติการเสมือนจริง (NanoLab 3D) |
|:---:|:---|:---|:---|
| **1** | อัตราส่วนพื้นที่ผิวต่อปริมาตรและผลกระทบเชิงขนาด | $S/V = 6/D$, ปรากฏการณ์ดอกบัว, Young-Laplace | **LAB 01:** S/V Ratio & Lotus Hydrophobicity |
| **2** | การกักขังเชิงควอนตัมและโครงสร้างนาโน 0D, 1D, 2D | Infinite Potential Well $E_n = \frac{n^2 h^2}{8mL^2}$, DOS 1D/2D | **LAB 02:** Quantum Dots & Brus Equation ($E_g(R)$) |
| **3** | ทรานซิสเตอร์แบบขีปนาวุธและฟิสิกส์สถิติมีโซสโคปิก | Landauer-Dütt formula $G = \frac{2e^2}{h} M T$, Fermi Dirac | **LAB 08:** STM & Quantum Tunneling Current |
| **4** | พลาสโมนิกส์ระดับนาโนและอันตรกิริยาแสง-สสาร | Drude Model, LSPR Resonance $\omega_{sp} = \frac{\omega_p}{\sqrt{1 + 2\epsilon_m}}$ | **LAB 03:** Localized Surface Plasmon Resonance |
| **5** | อนุภาคนาโนแม่เหล็กและภาวะซูเปอร์พาราแมกเนติก | Néel Relaxation $\tau_N = \tau_0 \exp\left(\frac{K_u V}{k_B T}\right)$, Superparamagnetism | **LAB 09:** Superparamagnetic Fe₃O₄ & Hysteresis |
| **6** | ปรากฏการณ์ส่งผ่านความร้อนระดับนาโนและเทอร์โมอิเล็กทริก | Phonon Mean Free Path, Callaway Model, Figure of Merit $ZT$ | **LAB 12:** Transition Metal Oxide Thermal Physics |
| **7** | การเคลือบฟิล์มบางด้วยเทคนิคสปัตเตอริง PVD | Paschen's Law, Sputter Yield $Y$, Glow Discharge Plasma | **LAB 04:** DC/RF Magnetron Sputtering PVD Lab |
| **8** | การสังเคราะห์โครงสร้างนาโนด้วยไอระเหยสารเคมี CVD | Boundary Layer Transport, Arrhenius Reaction Kinetics | **LAB 04:** Thin Film Thickness & Deposition Rate |
| **9** | การเลี้ยวเบนรังสีเอกซ์และการวิเคราะห์ผลึกศาสตร์ XRD | Bragg's Law $\lambda = 2d\sin\theta$, Scherrer Equation $D = \frac{K\lambda}{\beta\cos\theta}$ | **LAB 05:** XRD Crystal Diffraction & Grain Size |
| **10** | กล้องจุลทรรศน์แรงอะตอม (AFM) และกลศาสตร์นาโน | Hertzian Contact Mechanics $F = \frac{4}{3}E^*\sqrt{R}\delta^{3/2}$, Cantilever | **LAB 06:** AFM Topography & Young's Modulus |
| **11** | เซลล์แสงอาทิตย์ชนิดสีย้อมไวแสง (DSSC) และการเร่งปฏิกิริยา | Semiconductor Bandgap, Dye Injection Kinetics, Photocatalysis | **LAB 10:** DSSC Photovoltaics & TiO₂ Photocatalyst |
| **12** | นาโนเทคโนโลยีชีวภาพและการเกษตรแม่นยำสูง | Nanoparticle Cellular Uptake, Nanobionics, Nanofertilizers | **LAB 11:** ZnO NPs & Plant Cell Wall Mechanics |
| **13** | ความเค้นเชิงกลและสมบัติทางไฟฟ้าภายใต้ความดันสูง | First-Principles LSDA+U, Elastic Strain Tensor, Bulk Modulus | **LAB 12:** NiO Magnetic Moment Collapse Simulation |
| **14** | ความปลอดภัย จริยธรรม และการประเมินความเสี่ยงนาโน | Nanotoxicology, ROS Generation, Aerosol Inhalation Risk | **LAB 07:** Nano-Bio Interface & Surface Energy |
| **15** | โครงงานนวัตกรรมนาโนฟิสิกส์และการบูรณาการวิชาการ | Pitching, Synthesis, Peer-Review Assessment, OBE CLO 1–4 | **NanoScope 3D:** All-in-One Integrated Lab Hub |

---

## 🛡️ 3. มาตรการความปลอดภัยระดับเซิร์ฟเวอร์และการป้องกัน CSP Leakage (Critical)

> [!CAUTION]
> **ข้อผิดพลาดวิกฤตที่ต้องระวังสูงสุด:**
> เมื่อมีการเรียกใช้ไฟล์ API แกนกลาง (เช่น `lab_core.php`) ที่มีฟังก์ชันส่ง HTTP Header:
> `Content-Security-Policy: default-src 'none'; frame-ancestors 'none'`
> **ห้ามให้ Header นี้หลุดออกไปในหน้าเว็บ HTML หรือ Dashboard เด็ดขาด!** เพราะเบราว์เซอร์จะสั่งแบนและบล็อก CSS, Inline Style, Google Fonts, Font Awesome, และ JavaScript ทั้งหมด ส่งผลให้หน้าจอตกกลับไปเป็นกระดาษขาวฟอนต์ Times New Roman ทันที

### 3.1 การออกแบบฟังก์ชัน `nano_boot()` ให้ปลอดภัย
ในไฟล์ `api/security.php` ต้องป้องกันไม่ให้เรียกซ้ำหรือส่ง CSP โหมด API ไปทับโหมด HTML:
```php
function nano_boot($api = true) {
    static $booted = false;
    if ($booted) return;
    $booted = true;

    if (PHP_SAPI !== 'cli' && !headers_sent()) {
        header('X-Content-Type-Options: nosniff');
        header('X-Frame-Options: SAMEORIGIN');
        header('Referrer-Policy: strict-origin-when-cross-origin');
        header('Permissions-Policy: camera=(self), microphone=(self), geolocation=(), payment=()');
        // ส่ง default-src 'none' เฉพาะเมื่อเป็น Endpoint API จริงๆ เท่านั้น
        if ($api) { 
            header('Cache-Control: no-store'); 
            header("Content-Security-Policy: default-src 'none'; frame-ancestors 'none'"); 
        }
        if (nano_is_https()) header('Strict-Transport-Security: max-age=31536000');
    }
    
    // ตั้งค่า Session Cookie ปลอดภัย
    if (session_status() === PHP_SESSION_NONE && PHP_SAPI !== 'cli') {
        @ini_set('session.use_strict_mode', '1');
        @ini_set('session.use_only_cookies', '1');
        @ini_set('session.cookie_httponly', '1');
        @ini_set('session.cookie_samesite', 'Lax');
        @session_name('NANO4014971');
        @session_start();
    }
}
```

### 3.2 กฎความปลอดภัยในหน้า HTML / PHP Dashboards (`admin.php`, `admin_labs.php`)
ก่อนที่จะเริ่มพ่น HTML ออกมา ให้เรียกคำสั่งล้าง CSP เสมอ:
```php
if (function_exists('header_remove') && !headers_sent()) {
    header_remove('Content-Security-Policy');
}
```

---

## 🎨 4. สถาปัตยกรรม Dark HUD Glassmorphism & ป้องกัน Flexbox Collapse

### 4.1 กฎการกำหนดสีแบบ Hex Fallback ชัดเจน
เพื่อไม่ให้หน้าจอขาวเมื่อตัวแปร CSS ของเบราว์เซอร์ล้มเหลว ต้องกำหนดสีพื้นหลังด้วยค่า Hex โดยตรงและกำกับ `!important`:
```css
html, body {
    background: #070b14 !important;
    background-color: #070b14 !important;
    color: #f8fafc !important;
    font-family: 'Prompt', 'Sarabun', system-ui, -apple-system, sans-serif !important;
    min-height: 100vh !important;
    margin: 0 !important;
    padding: 0 !important;
    line-height: 1.5;
    -webkit-font-smoothing: antialiased;
}
```

### 4.2 การล็อคความกว้างขั้นต่ำของหัวเรื่อง ป้องกัน Flexbox บีบจนตัวหนังสือตกเป็นแนวตั้ง
```css
.hud-navbar {
    background: #0b132b !important;
    border-bottom: 1px solid rgba(0, 240, 255, 0.35) !important;
    padding: 0.9rem 2rem !important;
    display: flex !important;
    justify-content: space-between !important;
    align-items: center !important;
    flex-wrap: wrap !important;
    gap: 1rem !important;
    position: sticky !important;
    top: 0 !important;
    z-index: 1000 !important;
    width: 100% !important;
}

/* ล็อคขนาดกล่องโลโก้และชื่อระบบทางซ้าย ไม่ให้ถูกปุ่มขวาบีบ */
.brand-box {
    display: flex !important;
    align-items: center !important;
    gap: 1rem !important;
    flex-shrink: 0 !important;
    min-width: 320px !important;
}

.brand-info h1 {
    font-size: 1.12rem !important;
    font-weight: 700 !important;
    color: #00f0ff !important;
    font-family: 'Chakra Petch', sans-serif !important;
    margin: 0 !important;
    white-space: normal !important;
    line-height: 1.3 !important;
}
```

---

## 👥 5. ข้อมูลทะเบียนนักศึกษาและการประเมินผลสมรรถนะ OBE (Physics Roster Standard)

ในรายวิชา 4014971 ทุกบัญชีผู้เรียนต้องเป็นนักศึกษาสาขาวิชาฟิสิกส์ คณะวิทยาศาสตร์และเทคโนโลยี มหาวิทยาลัยราชภัฏรำไพพรรณี 100%

### ทะเบียนนักศึกษา 5 ท่านหลัก (Official Physics Roster):
1. `6614901002` **นางสาวมุกดา หนองน้ำเย็น** (สาขาวิชาฟิสิกส์ วท.บ.)
2. `6614901003` **นางสาววิดาพร ธนะปฐมชัย** (สาขาวิชาฟิสิกส์ วท.บ.)
3. `6614901004` **นายวุฒิชัย เจริญวงศ์** (สาขาวิชาฟิสิกส์ วท.บ.)
4. `6614901006` **นายนวพล แสงพระจันทร์** (สาขาวิชาฟิสิกส์ วท.บ.)
5. `6614901008` **นางสาวอุไรพร เต็กใจตรง** (สาขาวิชาฟิสิกส์ วท.บ.)

### เสาหลักการประเมิน 4 มิติ (4 Computational Thinking Pillars & CLO Mastery):
* **Decomposition (การแยกย่อยปัญหา):** วิเคราะห์ส่วนประกอบอุปกรณ์นาโน (เช่น ลำอนุภาค, ขั้วไฟฟ้า, ชั้นเคลือบ)
* **Pattern Recognition (การหารูปแบบ):** วิเคราะห์แนวโน้มกราฟสเปกตรัม, พีค XRD, ฮิสเทอรีซิสลูป
* **Abstraction (การคิดเชิงนามธรรม):** สร้างแบบจำลองคณิตศาสตร์จากปรากฏการณ์ (เช่น Brus Model, Scherrer Model)
* **Algorithm Design (การออกแบบอัลกอริทึม):** ลำดับขั้นตอนการจำลอง การสแกนหัวเข็ม และการควบคุมตัวแปรกระบวนการ PVD/CVD

---

## 🚀 6. ขั้นตอนการ Deploy สู่ Server มหาวิทยาลัย (Production Deployment)

การอัปโหลดสู่ `chewa.rbru.ac.th/nanophysics` ดำเนินการผ่าน FTP โดยใช้สคริปต์ Python อัตโนมัติ:
```bash
python3 scratch/ftp_deploy_nanophysics.py
```
* **Host:** `rbu-ubuntu.rbru.ac.th:21`
* **Remote Path:** `/public/nanophysics`
* **Local Path:** `~/Downloads/nanophysics2027`
* **Files Synchronized:** `admin.php`, `admin_labs.php`, `api/*`, `assets/*`, `data/users.json`, `data/submissions.json`, `database/course_database.sqlite3`, `simulations/*`, `tqf3.html`, `index.html`


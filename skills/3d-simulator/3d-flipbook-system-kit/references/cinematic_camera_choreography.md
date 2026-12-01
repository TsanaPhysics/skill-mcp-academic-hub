# การจัดวางมุมกล้องและการเคลื่อนกล้องระดับภาพยนตร์ (Cinematic Camera & Movement Specification)
*มาตรฐานสำหรับ eFlipbook 3D, Virtual Lab และการสร้างสื่อ AI วิชาการ โดย ผศ.ดร.ชีวะ ทัศนา (มรภ.รำไพพรรณี)*

เอกสารอ้างอิงและคู่มือการนำหลักการเคลื่อนกล้องระดับภาพยนตร์ 11 รูปแบบ (01–11) ไปประยุกต์ใช้ใน 2 มิติ:
1. **มิติ AI Prompt Engineering** (Midjourney, Runway Gen-3, Luma Dream Machine, Kling, Sora, Google Veo) สำหรับสร้างวิดีโอนำเสนอโมเดล 3 มิติ และภาพประกอบตำรา
2. **มิติ Three.js WebGL Cinematic Camera Director** สำหรับเขียนโค้ดควบคุมกล้องเสมือนจริงในตำรา 3D eFlipbook และห้องปฏิบัติการเสมือน (Virtual Lab)

---

## สรุป 11 รูปแบบมุมกล้องและการเคลื่อนไหว (Camera Movement Taxonomy)

| รหัส | คำสั่ง (Command) | คำอธิบายภาษาอังกฤษ (Cinematic Prompt) | เหตุผลที่ได้ผล & การประยุกต์ใช้ | การนำไปใช้ใน Three.js / Virtual Lab |
| :---: | :--- | :--- | :--- | :--- |
| **01** | `/filmlook` | `cinematic 35mm film aesthetic, natural fine film grain, shallow depth of field, soft highlight roll-off, subtle organic contrast, realistic lens rendering` | กำหนดเอกลักษณ์ 35mm พร้อม Grain และ Depth of Field ให้ภาพดูสมจริง มีระดับภาพยนตร์ | ใช้ Three.js Post-processing: `UnrealBloomPass`, ACESFilmicToneMapping, FilmPass (grain) |
| **02** | `/skyview` | `aerial drone shot, camera slowly ascending above the subject while gradually revealing the surrounding environment, smooth controlled movement, wide establishing composition` | ดึงกล้องมุมสูงขึ้นเพื่อเปิดเผยบริบทแวดล้อมทั้งหมด (Establishing Shot) | เลื่อนกล้องขึ้นแกน Y พร้อมหักมุมกล้องก้มลง (Top-down Birds-eye Perspective) |
| **03** | `/tightframe` | `extreme close-up, subject filling almost the entire frame, precise focus on the eyes, very shallow depth of field, fine facial detail visible` | โฟกัสระยะประชิด เจาะรายละเอียดชิ้นส่วนสำคัญ ดึงอารมณ์ความลึกซึ้ง | ซูมกล้องเข้าหารายละเอียด เช่น รูเข็มโพรงวัตถุดำ, สเกลหลอดทดลอง, หน้าปัดวัดค่า |
| **04** | `/vastview` | `extreme wide establishing shot, subject occupying only a small portion of the frame, enormous landscape dominating the composition, strong sense of scale and distance` | แสดงสเกลความยิ่งใหญ่ สัดส่วนวัตถุเทียบกับจักรวาล/ห้องทดลอง | ถอยกล้องออกห่าง (`radius = 90`) เห็นโต๊ะทำงานและตำราทั้งเล่ม |
| **05** | `/circleshot` | `smooth 180-degree camera orbit around the subject at constant speed, subject remains centered in frame, stable distance, consistent camera height, continuous single shot` | โคจรรอบวัตถุเป้าหมายแบบ 180°–360° อย่างนุ่มนวล โดยวัตถุอยู่กึ่งกลางภาพเสมอ | อัลกอริทึม Orbit `theta += speed * dt` รอบจุดศูนย์กลางโมเดล 3D |
| **06** | `/pushin` | `slow cinematic dolly-in, beginning from a medium shot and ending on a close-up, straight forward camera path, gradual movement, increasing emotional tension` | ดอลลี่เข้าหาวัตถุอย่างช้าๆ จากระยะกลางสู่ระยะประชิด เพิ่มความสนใจ | Lerp พิกัดกล้องจากระยะห่างเข้าหาป๊อปอัป 3D เมื่อเปิดหน้าใหม่ |
| **07** | `/pullback` | `slow dolly-out beginning on a close-up and ending on a wider shot, gradually revealing the full environment around the subject, continuous uninterrupted movement` | ดอลลี่ถอยหลังจากระยะประชิดเพื่อเปิดเผยฉากหลังและบริบทโดยรอบ | ถอยกล้องหลังการตอบคำถาม POE ถูกต้อง เพื่อโชว์ตราประทับตรวจแล้ว |
| **08** | `/followshot` | `smooth lateral tracking shot moving alongside the walking subject at matching pace, stable medium framing, constant distance from subject` | เคลื่อนกล้องขนานไปพร้อมกับวัตถุด้วยความเร็วที่สอดคล้องกัน | แทร็กกล้องตามการเคลื่อนที่ของแพ็คเก็ตโฟตอน หรือการเลื่อนของยอดคลื่น $\lambda_{max}$ |
| **09** | `/timestretch` | `cinematic slow-motion action at approximately 50% normal speed, natural body physics preserved, smooth motion, fine movement details clearly visible` | ชะลอเวลา (Slow Motion 50%) โดยรักษาฟิสิกส์ธรรมชาติ เห็นรายละเอียดการเคลื่อนไหว | ปรับตัวคูณเวลา `dt *= 0.5` ในลูปแอนิเมชันเพื่อสังเกตการสั่นของคลื่นแม่เหล็กไฟฟ้า |
| **10** | `/fastforward` | `locked-off time-lapse shot, camera completely stationary while clouds, sunlight and moving shadows visibly change across the scene over time` | กล้องตั้งนิ่งบันทึกการเปลี่ยนแปลงของเวลาและแสงเงา (Time-lapse) | จำลองการเพิ่ม/ลดอุณหภูมิ $T$ หรือวงจรการหมุนของดาวฤกษ์อย่างต่อเนื่อง |
| **11** | `/hypershot` | `fast hyperlapse moving continually forward through the environment, accelerated motion with dynamic speed ramping, directional motion strong and cinematic` | เคลื่อนพุ่งไปข้างหน้าอย่างรวดเร็วพร้อม Speed Ramping และ Motion Blur | แอนิเมชันพุ่งทะยานเข้าสู่ใจกลางโพรงวัตถุดำหรือดวงดาว (Warp Transition) |

---

## ตัวอย่างโค้ด Three.js Camera Director Module

```javascript
/**
 * Three.js Cinematic Camera Choreographer
 * Author: Asst. Prof. Dr. Chewa Thassana (RBRU)
 */
class CinematicCameraDirector {
  constructor(camera, target = new THREE.Vector3(0, 2, 0)) {
    this.camera = camera;
    this.target = target;
    this.mode = 'idle'; // 'circleshot', 'pushin', 'pullback', 'vastview', 'tightframe'
    this.spherical = new THREE.Spherical(55, Math.PI / 3.4, 0);
    this.animTime = 0;
  }

  // 05 - /circleshot: หมุนรอบวัตถุแบบคงระยะห่าง
  startCircleShot(duration = 8000, angleRad = Math.PI) {
    this.mode = 'circleshot';
    this.startTheta = this.spherical.theta;
    this.targetAngle = angleRad;
    this.duration = duration;
    this.startTime = performance.now();
  }

  // 06 - /pushin: ซูมเข้าหาวัตถุแบบนุ่มนวล
  pushIn(targetPos, targetRadius = 18, duration = 1200) {
    this.mode = 'pushin';
    this.startRadius = this.spherical.radius;
    this.targetRadius = targetRadius;
    this.startTarget = this.target.clone();
    this.endTarget = targetPos.clone();
    this.duration = duration;
    this.startTime = performance.now();
  }

  // 07 - /pullback: ถอยกลับสู่ภาพกว้าง
  pullBack(overviewRadius = 55, duration = 1400) {
    this.mode = 'pullback';
    this.startRadius = this.spherical.radius;
    this.targetRadius = overviewRadius;
    this.startTarget = this.target.clone();
    this.endTarget = new THREE.Vector3(0, 2, 0);
    this.duration = duration;
    this.startTime = performance.now();
  }

  update(now) {
    if (this.mode === 'circleshot') {
      const elapsed = now - this.startTime;
      const p = Math.min(1, elapsed / this.duration);
      this.spherical.theta = this.startTheta + p * this.targetAngle;
      if (p >= 1) this.mode = 'idle';
    } else if (this.mode === 'pushin' || this.mode === 'pullback') {
      const elapsed = now - this.startTime;
      const p = Math.min(1, elapsed / this.duration);
      // Ease-out cubic
      const ease = 1 - Math.pow(1 - p, 3);
      this.spherical.radius = this.startRadius + (this.targetRadius - this.startRadius) * ease;
      this.target.lerpVectors(this.startTarget, this.endTarget, ease);
      if (p >= 1) this.mode = 'idle';
    }

    // Apply to Three.js camera
    this.camera.position.setFromSpherical(this.spherical).add(this.target);
    this.camera.lookAt(this.target);
  }
}
```


---
name: rbru-latex-textbook-builder
description: >-
  สถาปัตยกรรมและกระบวนการจัดทำตำราวิชาการระดับรองศาสตราจารย์ (รศ.) คุณภาพดีมาก มาตรฐาน มรภ.รำไพพรรณี ด้วย XeLaTeX B5, แผนผัง TikZ, ดัชนีสองภาษา MakeIndex, อภิธานศัพท์, CIP/ISBN, และแบบประเมิน Peer Review
---

# 📚 RBRU LaTeX Textbook Builder (Associate Professor Standard)

## สถาปัตยกรรมและกระบวนการจัดทำตำราวิชาการระดับรองศาสตราจารย์ (รศ.) มาตรฐาน มรภ.รำไพพรรณี

**RBRU LaTeX Textbook Builder** คือกรอบการทำงานและระเบียบวิธีทางเทคนิคระดับสูงสำหรับการสร้าง พัฒนา ขยาย และจัดรูปเล่ม **ตำราวิชาการ หนังสือเรียน และ E-Book คุณภาพระดับ "ดีมาก" (Very Good)** ตามเกณฑ์มาตรฐาน ก.พ.อ. เพื่อขอกำหนดตำแหน่งทางวิชาการระดับ **รองศาสตราจารย์ (รศ.)** ของมหาวิทยาลัยราชภัฏรำไพพรรณี (RBRU) โดยใช้ระบบเรียงพิมพ์ **XeLaTeX** ร่วมกับภาษาไทยสมบูรณ์แบบ (**Thai Unicode & Polyglossia**), แผนผังเวกเตอร์ **TikZ**, ระบบดัชนีคำค้น **MakeIndex**, และเอกสารประกอบการประเมินผู้ทรงคุณวุฒิ (**Peer Review Dossier**)

---

## 🎯 1. วัตถุประสงค์และกรอบเกณฑ์มาตรฐาน ก.พ.อ. ระดับ "ดีมาก"

ตำราที่ยื่นขอตำแหน่งรองศาสตราจารย์ จะต้องผ่านเกณฑ์คุณภาพระดับ "ดีมาก" ของ ก.พ.อ. โดยมีคุณลักษณะแกนกลาง 5 ประการ:

1. **ความถูกต้อง แม่นยำ และทันสมัย (Accuracy & Currency):** อนุกรมวิธาน ศัพท์บัญญัติ กลไกระดับเซลล์และชีวโมเลกุลถูกต้องสมบูรณ์ อ้างอิงงานวิจัยร่วมสมัย (ปี 2020--ปัจจุบัน) มากกว่าร้อยละ 40
2. **การจัดกระบวนการเรียนรู้ตามแนวทาง OBE (Outcome-Based Education):** มีวัตถุประสงค์เชิงพฤติกรรม (CLOs), Worked Examples แสดงโจทย์ วิธีทำ และเฉลยการคำนวณอย่างละเอียด, และคำถามท้ายบท 3 ลำดับชั้นตาม Bloom's Taxonomy
3. **ความลึกซึ้งและการสังเคราะห์งานวิจัยของผู้แต่ง (Depth & Research Integration):** สอดแทรกผลงานวิจัยของตนเองที่ตีพิมพ์ในวารสารวิชาการ (Peer-Reviewed) ผนวกเข้ากับเนื้อหาอย่างกลมกลืน พร้อมสมการจลนศาสตร์และแบบจำลองทางคณิตศาสตร์
4. **นวัตกรรม เทคโนโลยี และการประยุกต์ใช้เชิงพื้นที่ (Innovation & Regional Relevance):** บูรณาการศาสตร์ร่วมสมัย (เช่น AIoT, Machine Learning, Edge AI, โทรมาตรแปลงเกษตร) เชื่อมโยงกับบริบทจริงในพื้นที่ (เช่น จังหวัดจันทบุรีและภาคตะวันออก)
5. **บรรณาธิการกิจและระเบียบวิธีสิ่งพิมพ์สากล (Editorial Rigor & Indexing):** รูปเล่มมาตรฐาน B5, ดัชนีคำค้น (Subject Index) ท้ายเล่ม $\ge 150-300$ คำ, อภิธานศัพท์ (Glossary), สารบัญภาพ/ตาราง, ข้อมูลทางบรรณานุกรมหอสมุดแห่งชาติ (CIP Data), และเลขรหัส ISBN

---

## 📐 2. เรขาคณิตหน้ากระดาษและเลย์เอาต์มาตรฐาน (Standard Academic B5)

ตำราวิชาการระดับสูงต้องจัดพิมพ์บนขนาด **Academic B5 (176 × 250 มม.)** ซึ่งเป็นขนาดมาตรฐานของสำนักพิมพ์มหาวิทยาลัยชั้นนำ:

```latex
% ---------- 1. Page geometry (Standard Academic B5: 176 x 250 mm) ----------
\usepackage[
    paperwidth=176mm,
    paperheight=250mm,
    top=24mm,
    bottom=24mm,
    inner=25mm,     % ขอบในสำหรับเข้าเล่มสันกาว/เย็บกี่ (Gutter Margin)
    outer=20mm,     % ขอบนอก
    headsep=8mm,
    footskip=12mm
]{geometry}
\setlength{\headheight}{14.5pt}
```

### การจัดหัวกระดาษ-ท้ายกระดาษสลับหน้าคู่-คี่ (Two-Page Spread Header/Footer)

```latex
\usepackage{fancyhdr}
\pagestyle{fancy}
\fancyhf{}
\renewcommand{\headrulewidth}{0pt}
\renewcommand{\footrulewidth}{0pt}
\fancyfoot[C]{\displayfont\small\color{primaryColor!70}\thepage}
\fancyhead[LE]{\displayfont\footnotesize\color{primaryColor!55}\leftmark}
\fancyhead[RO]{\displayfont\footnotesize\color{primaryColor!55}ชื่อตำราวิชาการย่อ}
\renewcommand{\chaptermark}[1]{\markboth{#1}{}}

\fancypagestyle{plain}{
    \fancyhf{}
    \fancyfoot[C]{\displayfont\small\color{primaryColor!70}\thepage}
}
```

---

## 🇹🇭 3. การตั้งค่าภาษาไทยและการตัดคำด้วย XeLaTeX (Thai Typography)

ใช้ฟอนต์ **Sarabun** (TH Sarabun New) ร่วมกับ `polyglossia` และเปิดระบบตัดคำภาษาไทยของ XeTeX:

```latex
\usepackage{fontspec}
\usepackage{polyglossia}
\setdefaultlanguage{thai}
\setotherlanguage{english}

% การกำหนดหัวข้อส่วนหน้าและสารบัญภาษาไทยมาตรฐาน
\gappto\captionsthai{%
    \renewcommand{\contentsname}{สารบัญ}%
    \renewcommand{\listfigurename}{สารบัญภาพ}%
    \renewcommand{\listtablename}{สารบัญตาราง}%
    \renewcommand{\bibname}{เอกสารอ้างอิงและบรรณานุกรม}%
    \renewcommand{\indexname}{ดัชนีคำค้นและศัพท์วิชาการ (Subject Index)}%
    \renewcommand{\figurename}{ภาพที่}%
    \renewcommand{\tablename}{ตารางที่}%
    \renewcommand{\appendixname}{ภาคผนวก}%
}

% ฟอนต์ภาษาไทย Sarabun
\setmainfont{Sarabun}[
    UprightFont = * Regular,
    BoldFont = * Bold,
    ItalicFont = * Italic,
    BoldItalicFont = * Bold Italic,
    Scale = 1.0
]
\newfontfamily\thaifont{Sarabun}[Script=Thai,
    UprightFont = * Regular,
    BoldFont = * Bold,
    ItalicFont = * Italic,
    BoldItalicFont = * Bold Italic,
    Scale = 1.0
]
\newfontfamily\displayfont{Sarabun}[
    UprightFont = * Regular,
    BoldFont = * Bold,
    Scale = 1.0
]

% ระบบตัดคำภาษาไทยและการจัดย่อหน้ามาตรฐานตำราวิชาการไทย
\usepackage{indentfirst}
\usepackage[indentafter]{titlesec}
\usepackage{caption}
\captionsetup[table]{labelsep=space} % หัวตารางใช้เว้นวรรค ไม่ใช้เครื่องหมาย :
\captionsetup{labelsep=space} % หัวภาพและหัวตารางใช้เว้นวรรค ไม่ใช้เครื่องหมาย :

\XeTeXlinebreaklocale "th"
\XeTeXlinebreakskip = 0pt plus 1pt minus 0.5pt
\linespread{1.22}
\setlength{\parindent}{1.5em}
\setlength{\parskip}{4pt plus 1.5pt minus 0.5pt}
% การเยื้องหัวข้อย่อยมาตรฐานตำราไทย (ใช้ร่วมกับ titlesec + etoolbox)
% \titlespacing{\subsection}{1.5em}{10pt plus 2pt minus 2pt}{4pt plus 1pt}
% \titlespacing{\subsubsection}{2.5em}{8pt plus 2pt minus 1pt}{3pt plus 1pt}
% \pretocmd{\chapter}{\setlength{\parindent}{1.5em}}{}{}
% \pretocmd{\section}{\setlength{\parindent}{1.5em}}{}{}
% \pretocmd{\subsection}{\setlength{\parindent}{3.0em}}{}{}
% \pretocmd{\subsubsection}{\setlength{\parindent}{4.0em}}{}{}

% ป้องกันปัญหา Overfull / Underfull
\tolerance=2000
\emergencystretch=3em
\hbadness=10000
\clubpenalty=10000
\widowpenalty=10000
```

---

## 🎨 4. ศิลปกรรมหน้าปกและหน้าลิขสิทธิ์สากล (Cover & CIP/ISBN)

### 4.1 ปกหน้า 3D Full-Bleed พร้อมสัญลักษณ์ AI/Technology

* ใช้ `\begin{tikzpicture}[remember picture, overlay]` ร่วมกับ `\includegraphics[width=\paperwidth, height=\paperheight]{...}`
* **ชื่อเรื่องภาษาไทยและอังกฤษ:** ใช้เทคนิคตัวอักษรเงาสองชั้น (Dual-Layer Micro Shadow) ป้องกันการกลืนกับพื้นหลังอาร์ตเวิร์ก
* **องค์ประกอบ HUD / Insignia:** วาดโครงข่ายประสาทเทียม หรือสัญลักษณ์ AI Reticle ขนาดย่อมด้านบนหรือกึ่งกลาง
* **รายนามผู้เขียน:** จัดวางด้านล่างแบบเปิดโปร่ง ไร้กล่อง ไร้กรอบทึบแสง พร้อมระบุคุณวุฒิและคณะ/มหาวิทยาลัย

### 4.2 หน้าลิขสิทธิ์ทางการ (Copyright & National CIP Block)

สร้างกล่องข้อมูลทางบรรณานุกรมของสำนักหอสมุดแห่งชาติตามระเบียบสากล:

```latex
\newpage
\thispagestyle{empty}
\vspace*{\fill}

\begin{center}
\textbf{\large ข้อมูลทางบรรณานุกรมของสำนักหอสมุดแห่งชาติ}\\
\textbf{National Library of Thailand Cataloging in Publication Data}
\end{center}

\vspace{0.2cm}
\begin{tcolorbox}[colback=white, colframe=black, boxrule=0.8pt, arc=0pt, left=10pt, right=10pt, top=8pt, bottom=8pt]
\small
ชื่อผู้แต่งคนแรก.\\
\hspace*{1.5em}\textbf{ชื่อหนังสือภาษาไทย} = ชื่อหนังสือภาษาอังกฤษ / ชื่อผู้แต่งคนที่หนึ่ง และ ชื่อผู้แต่งคนที่สอง. -- พิมพ์ครั้งที่ 1. -- จันทบุรี : คณะวิทยาศาสตร์และเทคโนโลยี มหาวิทยาลัยราชภัฏรำไพพรรณี, 2569.\\
\hspace*{1.5em}XXX หน้า : ภาพประกอบ (บางภาพเป็นสี), แผนภูมิ, ตาราง ; 25 ซม. (มาตรฐาน B5)

\vspace{0.3cm}
\hspace*{1.5em}1. คำสำคัญหัวเรื่องที่ 1. 2. คำสำคัญหัวเรื่องที่ 2. I. ชื่อผู้แต่งคนที่สอง, ผู้แต่งร่วม. II. ชื่อเรื่อง.

\vspace{0.3cm}
\noindent\textbf{LC Code (เช่น QR51)} \hfill \textbf{Dewey Code (เช่น 630.276)}\\
\textbf{ISBN 978-616-XXXXX-X-X (e-book : PDF)}
\end{tcolorbox}
```

---

## 🗺️ 5. แผนแม่บท 5 เฟสเพื่อยกระดับสู่เกณฑ์ รศ. คุณภาพ "ดีมาก" (The 5-Phase Upgrade Framework)

```mermaid
flowchart TD
    A["เฟส 1: แก้ไขเชิงโครงสร้าง & รวบรวมบรรณานุกรม"] --> B["เฟส 2: ขยายเนื้อหาเชิงลึก 11 บท & Worked Examples"]
    B --> C["เฟส 3: ปรับแต่งรูปแบบ B5 & วาดแผนผังเวกเตอร์ TikZ"]
    C --> D["เฟส 4: สังเคราะห์ผลงานวิจัยผู้ขอตำแหน่ง & บูรณาการเชิงพื้นที่"]
    D --> E["เฟส 5: บรรณาธิการกิจ ดัชนีคำค้น อภิธานศัพท์ & แบบประเมิน Peer Review"]
```

### รายละเอียดการปฏิบัติการแต่ละเฟส

#### 🔹 เฟส 1: ตรวจสอบโครงสร้างและการเชื่อมโยงระบบ (Structural Audit)

1. ตรวจสอบลำดับหัวข้อในไฟล์บทเรียนทุกบท ย้ายหัวข้อเทคโนโลยีหรือเนื้อหาที่หลุดไปอยู่หลัง `\section{บทสรุป}` กลับเข้าสู่เนื้อหาหลัก
2. รวบรวมรายการอ้างอิงจากไฟล์แยกส่วนให้มารวมในไฟล์บรรณานุกรมกลาง `references_apa7.tex` หรือ `references.bib`
3. จัดหมวดหมู่ภาคผนวกออกเป็น 3 ส่วนชัดเจน:
   * **ภาคผนวก ก:** สคริปต์โค้ดโปรแกรมสำหรับการจำลองและการวิเคราะห์ (Python / Microcontroller C++)
   * **ภาคผนวก ข:** แผนผังวงจรอิเล็กทรอนิกส์ สถาปัตยกรรมฮาร์ดแวร์ และโครงข่ายโทรมาตร
   * **ภาคผนวก ค:** ชุดคำสั่งพร้อมท์สำหรับการประยุกต์ใช้ Generative AI ในการเรียนรู้

#### 🔹 เฟส 2: ขยายเนื้อหาเชิงลึก 11 บทเรียน (In-Depth Expansion)

1. **วัตถุประสงค์การเรียนรู้ (CLOs):** กำหนดตาม Bloom's Taxonomy ทุกบท
2. **สมการและจลนศาสตร์ชีวภาพ/ฟิสิกส์ (Quantitative Modeling):** สอดแทรกสมการคณิตศาสตร์ เช่น สมการ Monod, Haldane, Modified Gompertz, AUDPC, หรือ $k_L a$
3. **Worked Examples:** สร้างตัวอย่างโจทย์คำนวณและวิธีแก้ปัญหาอย่างละเอียดทีละขั้นตอน พร้อมบทวิเคราะห์ผล
4. **วรรณกรรมวิจัยร่วมสมัย:** เพิ่มการอ้างอิงบทความวิจัยระดับนานาชาติ (2020--2026)
5. **คำถามท้ายบท 3 ระดับ:**
   * ระดับความรู้ความเข้าใจ (Remembering & Understanding)
   * ระดับการวิเคราะห์และการคำนวณ (Analyzing & Calculating)
   * ระดับการประยุกต์ใช้และการแก้ปัญหาในแปลงจริง (Application & Synthesis)
6. **คู่มือปฏิบัติการทดลองมาตรฐาน (Lab Manual):** จัดทำเป็นบทเอกเทศ (เช่น บทที่ 11) รวบรวม 8--10 การทดลองที่ปฏิบัติได้จริง พร้อมระเบียบความปลอดภัยทางชีวภาพ (Biosafety BSL-1/2)

#### 🔹 เฟส 3: รูปเล่ม Academic B5 และแผนผังเวกเตอร์ TikZ

1. แปลงเลย์เอาต์หน้ากระดาษเป็น **Standard Academic B5 (176 × 250 มม.)**
2. จัดการความกว้างของตารางและรูปภาพ เพื่อขจัดปัญหา `Overfull \hbox` และ `Underfull \vbox`
3. วาดแผนผังกลไกชีววิทยา/ฟิสิกส์ด้วย **TikZ 100% Vector Crispness** แทนภาพบิตแมปความละเอียดต่ำ

#### 🔹 เฟส 4: การสังเคราะห์ผลงานวิจัยของผู้แต่ง (Author's Research Synthesis)

1. สอดแทรกผลงานวิจัยของตนเองที่ได้รับการตีพิมพ์ในวารสารวิชาการระดับชาติและนานาชาติอย่างน้อย 5--8 เรื่อง โดยสำหรับ **ผู้ช่วยศาสตราจารย์ ดร.ชีวะ ทัศนา** (`https://scholar.google.com/citations?user=jJz3B6AAAAAJ&hl=en`) มีผลงานวิจัยด้านนาโนเทคโนโลยี ฟิสิกส์สสารควบแน่น ฟิล์มบาง และฟิสิกส์เกษตรดิจิทัลที่ต้องอ้างอิงตามข้อมูลจริง ดังนี้
   * **Thassana, C., Phuengkum, N., Srikongrug, S., Petpaiboon, J., & Noenrimnong, W. (2018).** *The Effect of Zinc Oxide Nanoparticles on Growth of Sweet Chilli.* ASEAN Journal of Scientific and Technological Reports (AJSTR), 21(3), 51–57. (ความเข้มข้นเหมาะสมที่สุด $20\text{ mg}$ $\text{ZnO NPs}$ ให้ความยาวลำต้น $22.36 \pm 0.70\text{ cm}$ เพิ่มขึ้น $+12.93\%$ และลด $\%\text{CV}$ จาก $13.23\%$ เหลือ $3.13\%$)
   * **Thassana, C., & Techitdheera, W. (2011).** *The Coulomb interaction and volume compression effect on spin and orbital magnetic moment of NiO.* Journal of Nanoscience and Nanotechnology, 11(12), 10900–10903. `https://doi.org/10.1166/jnn.2011.4101` (คำนวณ $\text{LSDA}+U$ ใน $\text{FP-LMTO}$ พบว่า $U = 6.0\text{ eV}$ สอดคล้องกับการทดลองที่ความดันบรรยากาศ และโมเมนต์สปินยุบตัวเป็นศูนย์ที่การบีบอัดปริมาตร $80\%$)
   * **Techitdheera, W., Thassana, C., Pecharapa, W., & Nukaew, J. (2010).** *Growth and characterization of $\text{Ni}_3\text{FeN}$ thin films by reactive gas timing RF magnetron sputtering.* 2010 3rd International Nanoelectronics Conference (INEC), IEEE, 1151–1152. `https://doi.org/10.1109/INEC.2010.5424982` (เคลือบฟิล์มบาง $\text{Ni}_3\text{FeN}$ ที่อุณหภูมิห้อง โครงสร้างผลึก $\text{fcc}$ ระนาบเด่น $(200)$)
   * **Thassana, C., & Techitdheera, W. (2010).** *The Coulomb interaction and volume compress effect on spin and orbital moment of NiO.* 2010 3rd International Nanoelectronics Conference (INEC), IEEE, 894–895.
   * **Thassana, C., & Techitdheera, W. (2010).** *Effect of exchange interaction $J$ on magnetic moment of MnO.* World Academy of Science, Engineering and Technology (WASET), 62, 686–689.
   * **Thassana, C., et al. (2017).** *Effect of carbon black on thermal properties of charcoal and salacca leafstalk briquettes.* AIP Conference Proceedings, 1868(1), 060006.
2. บูรณาการบริบทเชิงพื้นที่ (เช่น ดินภาคตะวันออก สวนผลไม้เศรษฐกิจ การเกษตรแม่นยำ) ให้เป็นกรณีศึกษาเชิงประจักษ์
3. ตรวจทานชื่อวิทยาศาสตร์ จุลินทรีย์ ยีน และโปรตีนตามมาตรฐานสากล (ICTV / LPSN / NCBI)
4. บังคับใช้ขนาดฟอนต์ `Sarabun` มาตรฐานที่อ่านสบายตา (`h1` หัวข้อบท `16.0–18.0 pt`, `h2` หัวข้อหลัก `13.0–14.0 pt`, `h3` หัวข้อย่อย `11.0–12.0 pt`, เนื้อหาบรรยาย `11.0–11.5 pt`, สมการ `12.0–12.5 pt`, กล่องตัวอย่าง `10.5 pt`, ตาราง `9.6–10.0 pt`, โค้ด `8.6–9.2 pt`)

#### 🔹 เฟส 5: บรรณาธิการกิจ ดัชนีคำค้น อภิธานศัพท์ และเกณฑ์ประเมิน

1. สร้าง **สารบัญภาพ (`\listoffigures`)** และ **สารบัญตาราง (`\listoftables`)**
2. รวบรวม **อภิธานศัพท์วิชาการ (Glossary)** นิยามศัพท์เทคนิคสองภาษา 50--100 คำ
3. สร้าง **ดัชนีคำค้น (Subject Index)** สองคอลัมน์ผ่าน MakeIndex ครอบคลุมทั้งไทยและอังกฤษ $\ge 150-300$ คำ
4. กำหนดข้อมูล CIP และรหัส ISBN ทางการ
5. จัดทำเอกสารเกณฑ์และแบบประเมินผู้ทรงคุณวุฒิ 3 ท่าน (`PEER_REVIEW_EVALUATION_CRITERIA.md`)

---

## 📦 6. คลังสภาพแวดล้อมกล่องเนื้อหาวิชาการ (Tcolorbox Palette)

กำหนดในไฟล์สไตล์ (เช่น `agri_style.sty`) เพื่อสร้างจุดเน้นทางการศึกษาที่สวยงาม:

```latex
% กล่องแนวคิดสำคัญ (Key Concept - เขียวมรกต)
\newtcolorbox{keyconcept}[1][แนวคิดสำคัญ]{
    enhanced, breakable,
    colback=agriGrayBox, colframe=agriGreen,
    boxrule=0.6pt, arc=3pt, left=10pt, right=10pt, top=8pt, bottom=8pt,
    fonttitle=\displayfont\bfseries\color{white},
    attach boxed title to top left={yshift=-2mm, xshift=8pt},
    boxed title style={colback=agriGreen, arc=2pt, boxrule=0pt},
    title={#1}
}

% กล่องการประยุกต์ใช้ทางการเกษตรและอุตสาหกรรม (Application - น้ำตาลดิน)
\newtcolorbox{application}[1][การประยุกต์ใช้]{
    enhanced, breakable,
    colback=agriBrown!6, colframe=agriBrown,
    boxrule=0.6pt, arc=3pt, left=10pt, right=10pt, top=8pt, bottom=8pt,
    fonttitle=\displayfont\bfseries\color{white},
    attach boxed title to top left={yshift=-2mm, xshift=8pt},
    boxed title style={colback=agriBrown, arc=2pt, boxrule=0pt},
    title={#1}
}

% กล่องตัวอย่างคำนวณและวิธีทำ (Worked Example - เทาขอบเขียว)
\newtcolorbox{worked}[1][ตัวอย่าง]{
    enhanced, breakable,
    colback=white, colframe=agriGrayLine,
    boxrule=0.8pt, arc=3pt, left=10pt, right=10pt, top=8pt, bottom=8pt,
    fonttitle=\displayfont\bfseries\color{agriGreen},
    attach boxed title to top left={yshift=-2mm, xshift=8pt},
    boxed title style={colback=white, arc=0pt, boxrule=0pt},
    title={#1}
}

% กล่องคำเตือนเชื้อก่อโรค/ความปลอดภัย (Pathogen / Alert - แดงเลือดหมู)
\newtcolorbox{pathogen}[1][ข้อควรระวัง]{
    enhanced, breakable,
    colback=agriRed!6, colframe=agriRed,
    boxrule=0.6pt, arc=3pt, left=10pt, right=10pt, top=8pt, bottom=8pt,
    fonttitle=\displayfont\bfseries\color{white},
    attach boxed title to top left={yshift=-2mm, xshift=8pt},
    boxed title style={colback=agriRed, arc=2pt, boxrule=0pt},
    title={#1}
}

% กล่องสถาปัตยกรรม AI & Deep Learning (Deep Learning Box - ไซแอน)
\newtcolorbox{deeplearningbox}[1][โครงสร้างแบบจำลอง AI \& Deep Learning]{
    enhanced, breakable,
    colback=mbCyan!6, colframe=mbCyan!85!black,
    boxrule=0.7pt, arc=3pt, left=10pt, right=10pt, top=8pt, bottom=8pt,
    fonttitle=\displayfont\bfseries\color{white},
    attach boxed title to top left={yshift=-2mm, xshift=8pt},
    boxed title style={colback=mbCyan!85!black, arc=2pt, boxrule=0pt},
    title={#1}
}

% กล่องชุดคำสั่งพรอมพ์สำหรับปัญญาประดิษฐ์ (Generative AI Prompt - เขียวอ่อน)
\newtcolorbox{promptbox}[1][ชุดคำสั่งพรอมพ์สำหรับปัญญาประดิษฐ์]{
    enhanced, breakable,
    colback=mbLightGreen!40, colframe=mbGreen!90!black,
    boxrule=0.7pt, arc=3pt, left=10pt, right=10pt, top=8pt, bottom=8pt,
    fonttitle=\displayfont\bfseries\color{white},
    attach boxed title to top left={yshift=-2mm, xshift=8pt},
    boxed title style={colback=mbGreen!90!black, arc=2pt, boxrule=0pt},
    title={#1}
}
```

---

## 🔍 7. การจัดทำดัชนีคำค้นสองภาษาด้วย MakeIndex (Subject Indexing)

### การตั้งค่าแพ็กเกจในไฟล์สไตล์

```latex
\usepackage{imakeidx}
\makeindex[columns=2, title={ดัชนีคำค้นและศัพท์วิชาการ (Subject Index)}, intoc]
```

### กฎการแทรกแท็กคำค้น (`\index{...}`) ในเนื้อหา

1. **คำศัพท์ภาษาอังกฤษ:** `\index{Biofilm}`, `\index{Deep Learning!MobileNetV4}`
2. **คำศัพท์ภาษาไทย:** `\index{ปุ๋ยชีวภาพ}`, `\index{การตรึงไนโตรเจนทางชีวภาพ}`
3. **คำศัพท์แบบสองภาษา:** `\index{Confusion Matrix (เมทริกซ์ความสับสน)}`, `\index{Disease Severity Index (DSI)}`
4. **ชื่อวิทยาศาสตร์จุลินทรีย์:** `\index{\textit{Bacillus velezensis}}`, `\index{\textit{Trichoderma harzianum}}`
5. **คำศัพท์ในอภิธานศัพท์:** ติดแท็ก `\index{...}` กำกับทุกรายการคำศัพท์ใน `glossary.tex` เพื่อให้ผู้เรียนเปิดกลับมาดูหน้านิยามศัพท์ได้อย่างรวดเร็ว

---

## 📑 8. การจัดทำเอกสารเกณฑ์และแบบประเมินผู้ทรงคุณวุฒิ (`PEER_REVIEW_EVALUATION_CRITERIA.md`)

ทุกผลงานตำราที่พร้อมยื่นขอตำแหน่ง รศ. ต้องมีเอกสารประกอบการประเมินผู้ทรงคุณวุฒิ 3 ท่าน ซึ่งประกอบด้วย 5 องค์ประกอบหลัก:

1. **ข้อมูลทั่วไปของผลงาน:** ชื่อเรื่องสองภาษา, คณะผู้เขียน, สัดส่วนการมีส่วนร่วม, เลข ISBN, และข้อมูล CIP
2. **รูบริกการให้คะแนน 5 มิติ (100 คะแนนเต็ม):**
   * มิติที่ 1: ความถูกต้อง แม่นยำ และทันสมัยของเนื้อหา (20 คะแนน)
   * มิติที่ 2: ความเป็นระบบของโครงสร้างและหลักการ OBE (20 คะแนน)
   * มิติที่ 3: ความลึกซึ้งและการสังเคราะห์งานวิจัยของผู้แต่ง (25 คะแนน) — *จุดชี้ขาดระดับ รศ.*
   * มิติที่ 4: นวัตกรรม เทคโนโลยี และการประยุกต์ใช้เชิงพื้นที่ (20 คะแนน)
   * มิติที่ 5: บรรณาธิการกิจ ดัชนีคำค้น และรูปแบบสิ่งพิมพ์สากล (15 คะแนน)
3. **ตารางสรุปหลักฐานเชิงประจักษ์ (Evidence Matrix):** ชี้พิกัดเลขหน้าที่ตำราเล่มนี้ตอบสนองต่อเกณฑ์แต่ละข้ออย่างชัดเจน
4. **แบบฟอร์มการประเมินพร้อมช่องลงความเห็น:** สำหรับผู้เชี่ยวชาญ 3 ด้าน (ผู้เชี่ยวชาญตรงสาขา, ผู้เชี่ยวชาญด้านเทคโนโลยี/วิศวกรรม, ผู้เชี่ยวชาญประยุกต์/สภาวิชาชีพ)
5. **แบบสรุปมติการประเมิน:** ระดับ "ดีมาก" (Very Good: 85--100 คะแนน) สมควรได้รับแต่งตั้งให้ดำรงตำแหน่งรองศาสตราจารย์

---

## ⚙️ 9. ไปป์ไลน์การคอมไพล์และการแก้ปัญหาอัตโนมัติ (Compilation Pipeline)

### คำสั่งคอมไพล์แบบครบวงจร (Multi-Pass Clean Build)

```bash
# 1. รัน XeLaTeX รอบแรกเพื่อเก็บโครงสร้างและสร้างไฟล์ .idx
/Library/TeX/texbin/xelatex -interaction=nonstopmode main.tex

# 2. ประมวลผลดัชนีคำค้นภาษาไทยและอังกฤษด้วย MakeIndex
/Library/TeX/texbin/makeindex main.idx

# 3. รัน XeLaTeX รอบที่สองเพื่อผสานเนื้อหาดัชนี สารบัญภาพ และสารบัญตาราง
/Library/TeX/texbin/xelatex -interaction=nonstopmode main.tex

# 4. รัน XeLaTeX รอบสุดท้ายเพื่อให้เลขหน้าและการอ้างอิงไขว้ (Cross-references) สมบูรณ์ 100%
/Library/TeX/texbin/xelatex -interaction=nonstopmode main.tex
```

### การตรวจสอบและแก้ไขปัญหาทั่วไป (Troubleshooting)

* **Undefined control sequence `\XeLaTeX`:** ไม่ต้องใช้แบ็กสแลช ให้พิมพ์ข้อความ `XeLaTeX` โดยตรง หรือกำหนด `\newcommand{\XeLaTeX}{Xe\LaTeX}`
* **Grep หา Error:** ใช้คำสั่ง `grep -n "^!" main.log` เพื่อระบุตำแหน่งบรรทัดที่มีข้อผิดพลาดทันที
* **Overfull `\hbox` ในตาราง:** ใช้ `p{ความกว้าง}` หรือ `longtable` ร่วมกับ `\arraybackslash` แทนคอลัมน์ `l`, `c`, `r` แบบไม่จำกัดความกว้าง
* **ตรวจอักขระสี่เหลี่ยม (Missing Character □):** ตรวจด้วย `grep "Missing character" main.log` และแปลงอักขระยูนิโคดกรีก/คณิตศาสตร์/ตัวยก-ตัวห้อยให้เป็น LaTeX Math Mode (`$...$`) ทั้งหมด รวมถึงตั้ง `commentstyle=\thaifonttt...` ใน `\lstset` หากมีคอมเมนต์ภาษาไทยในบล็อกโค้ด
* **ตรวจเลขหัวข้อและแคปชันซ้ำซ้อน (กรณีแปลงจาก `.docx`/Pandoc):** ลบเลขหัวข้อที่ฝังใน `\section{1.1 ...}` และลบคำนำหน้า `รูปที่ x.y` / `ภาพที่ x.y` / `ตารางที่ x.y` ที่ซ้ำซ้อนภายใน `\caption{...}`
* **การซิงค์ไฟล์ PDF มาสเตอร์:** หลังคอมไพล์เสร็จ ให้สำเนา `main.pdf` ไปยังชื่อไฟล์ภาษาไทยที่เป็นทางการ ทั้งในโฟลเดอร์ทำงานและโฟลเดอร์แม่ข่ายทันทีเสมอ

---

## 🏛️ 10. การบูรณาการกับระบบตำแหน่งทางวิชาการ มรภ.รำไพพรรณี (`rbru-academic-position-architect`)

เมื่อจัดทำตำราหรือเอกสารคำสอนเพื่อใช้ยื่นขอกำหนดตำแหน่งทางวิชาการระดับรองศาสตราจารย์ (รศ.) ให้ผสานการทำงานร่วมกับสกิล **`rbru-academic-position-architect`** สำหรับ:

1. **การเตรียมเอกสารคำสอนและประเมินผลการสอน:** เอกสารคำสอนต้องผ่านการประเมินจากคณะอนุกรรมการประเมินผลการสอน (แบบ บป.ส.๔-๒) ในระดับ **"ดีขึ้นไป" ($\ge 30.0$ คะแนน)** และการสอนจริงในชั้นเรียน (แบบ บป.ส.๓) ในระดับ **"มีความชำนาญพิเศษในการสอนขึ้นไป" ($\ge 35.1$ คะแนน)**
2. **การบรรจุ มคอ.๓ และแผนการสอน:** หากยื่นในฐานะเอกสารคำสอน ต้องบรรจุแผนการสอนประจำวิชาและแผนการจัดการเรียนรู้รายบท/รายสัปดาห์ตามโครงสร้าง มรภ.รำไพพรรณี ให้ครบถ้วนทั้ง 15--16 สัปดาห์
3. **การจัดเตรียมชุดเอกสาร 7 ชุด:** รวบรวมเล่มพิมพ์ฉบับสมบูรณ์ 7 ชุด, ไฟล์ดิจิทัล 1 ชุด, แบบ ก.พ.อ. ๐๓, แบบ ก.พ.อ. ๐๔, และแบบคำขอรับการประเมินผลการสอน (บป.ส.๑) เพื่อยื่นต่อคณะกรรมการพิจารณาตำแหน่งทางวิชาการ
4. **การขอรับทุนสนับสนุนผลงานวิชาการ:** เมื่อได้รับแต่งตั้งตำแหน่งแล้ว สามารถยื่นแบบขอรับทุนสนับสนุนการผลิตตำรา/เอกสารคำสอนตามระเบียบมหาวิทยาลัยฯ พ.ศ. 2555 ได้ทันที

---

## 🔬 11. สถาปัตยกรรมตำรานาโนเทคโนโลยีเชิงฟิสิกส์ 15 บท ผสานห้องปฏิบัติการเสมือนจริง 3 มิติ (`nanophysics2027`)

ในการจัดทำตำราวิชาการ **"นาโนเทคโนโลยีเชิงฟิสิกส์ (Physical Nanotechnology)"** รหัสวิชา **4014971** ตามหลักสูตร วท.บ. สาขาวิชาฟิสิกส์ คณะวิทยาศาสตร์และเทคโนโลยี มหาวิทยาลัยราชภัฏรำไพพรรณี ให้ปฏิบัติตามแบบแผนบูรณาการดังนี้:

### 11.1 โครงสร้างเนื้อหา 15 บทมาตรฐานระดับรองศาสตราจารย์ (รศ.)

1. **บทที่ 1 ปฐมบทแห่งมิตินาโนและผลกระทบเชิงขนาด (Foundations of Nanoscale and Size Effects):** อัตราส่วนพื้นที่ผิวต่อปริมาตร ($S/V = 6/D$), พลังงานพื้นผิว, และปรากฏการณ์ดอกบัว
2. **บทที่ 2 การกักขังเชิงควอนตัมและโครงสร้างนาโนมิติต่ำ (Quantum Confinement in Low-Dimensional Structures):** บ่อศักย์ลึกอนันต์, จุดควอนตัม 0D, สายนาโน 1D, และแผ่นแกรฟีน 2D
3. **บทที่ 3 การส่งผ่านอิเล็กตรอนแบบขีปนาวุธและฟิสิกส์มีโซสโคปิก (Ballistic Transport & Mesoscopic Physics):** กฎการนำไฟฟ้าของแลนดาวเออร์-ดึตต์ ($G = \frac{2e^2}{h}MT$) และสถิติแฟร์มี-ดิแรก
4. **บทที่ 4 พลาสโมนิกส์ระดับนาโนและอันตรกิริยาแสง-สสาร (Nanoplasmonics & Light-Matter Interaction):** แบบจำลองดรูด, การสั่นพ้องพลาสโมนที่ผิวระดับเฉพาะที่ (LSPR), และเซนเซอร์ชีวภาพ
5. **บทที่ 5 อนุภาคนาโนแม่เหล็กและภาวะซูเปอร์พาราแมกเนติก (Magnetic Nanoparticles & Superparamagnetism):** พลังงานกั้นแอนไอโซโทรปี ($K_u V$), การผ่อนคลายแบบเนล ($\tau_N$), และการแพทย์แม่เหล็ก
6. **บทที่ 6 การส่งผ่านความร้อนระดับนาโนและวัสดุเทอร์โมอิเล็กทริก (Nanoscale Heat Transport & Thermoelectrics):** ระยะทางอิสระเฉลี่ยของโฟนอน, แบบจำลองคัลลาเวย์, และดัชนีชี้วัด $ZT$
7. **บทที่ 7 การเคลือบฟิล์มบางเชิงกายภาพด้วยเทคนิคสปัตเตอริง (Physical Vapor Deposition by Sputtering):** พลาสมาดีซีและอาร์เอฟแมกนีตรอน, กฎของพาชเชน, และอัตราการปลดปล่อยสปัตเตอร์
8. **บทที่ 8 การสังเคราะห์โครงสร้างนาโนด้วยไอระเหยสารเคมี (Chemical Vapor Deposition of Nanostructures):** กลไกการถ่ายโอนมวล, จลนพลศาสตร์ปฏิกิริยาตามกฎอาร์เรเนียส, และการปลูกท่อคาร์บอนนาโน
9. **บทที่ 9 การเลี้ยวเบนรังสีเอกซ์และการวิเคราะห์โครงสร้างผลึกนาโน (X-ray Diffraction & Nanocrystallography):** กฎของแบร็กก์, สมการเชอร์เรอร์ ($D = \frac{K\lambda}{\beta\cos\theta}$), และการคำนวณความเค้นด้วย Williamson-Hall
10. **บทที่ 10 กล้องจุลทรรศน์แรงอะตอมและกลศาสตร์นาโนสัมผัส (Atomic Force Microscopy & Contact Nanomechanics):** กลศาสตร์สัมผัสแบบเฮิรตซ์ ($F = \frac{4}{3}E^*\sqrt{R}\delta^{3/2}$) และโหมดการสแกนแบบเคาะ
11. **บทที่ 11 เซลล์แสงอาทิตย์ชนิดสีย้อมไวแสงและการเร่งปฏิกิริยาด้วยแสง (DSSC & Nanophotocatalysis):** แถบพลังงานสารกึ่งตัวนำ $\text{TiO}_2$, สารสกัดแอนโทไซยานินธรรมชาติ, และการบำบัดสารพิษ
12. **บทที่ 12 นาโนเทคโนโลยีชีวภาพและเกษตรกรรมแม่นยำสูง (Bionanotechnology & Precision Agriculture):** การดูดซึมอนุภาคนาโนในเซลล์พืช, ปุ๋ยนาโนควบคุมการปลดปล่อย, และงานวิจัย $\text{ZnO NPs}$ (Thassana et al., 2018)
13. **บทที่ 13 ฟิสิกส์สถิติและสมบัติทางฟิสิกส์ภายใต้ความดันสูง (High-Pressure Physics of Nanomaterials):** ทฤษฎีฟังก์ชันนอลความหนาแน่น $\text{LSDA}+U$, การยุบตัวของโมเมนต์แม่เหล็ก $\text{NiO}$ (Thassana & Techitdheera, 2011)
14. **บทที่ 14 พิษวิทยานาโนและความปลอดภัยทางเทคโนโลยี (Nanotoxicology & Safety Protocols):** การเกิดอนุมูลอิสระ (ROS), ความเสี่ยงการสูดดมละอองลอย, และมาตรฐาน ISO/TS 80004
15. **บทที่ 15 โครงงานนวัตกรรมและการประยุกต์ใช้นาโนเทคโนโลยีขั้นสูง (Nanotechnology Capstone Innovation):** การบูรณาการสะเต็มศึกษา, การออกแบบอุปกรณ์เซนเซอร์, และการยื่นจดทรัพย์สินทางปัญญา

### 11.2 การผสาน QR Code และลิงก์สู่ห้องปฏิบัติการเสมือนจริง (Interactive 3D Virtual Lab Integration)

ในทุกบทเรียน ต้องมีกล่องข้อความ Interactive Lab Alert กำกับ QR Code และ URL เชื่อมโยงไปยังระบบจำลองเสมือนจริงของรายวิชา (`https://chewa.rbru.ac.th/nanophysics/`):

```latex
\begin{tcolorbox}[colback=cyan!5!white,colframe=cyan!75!black,title=\textbf{ห้องปฏิบัติการเสมือนจริง 3 มิติ (NanoLab 3D Virtual Simulation)}]
นักศึกษาสามารถเข้าทดลองปรับเปลี่ยนขนาดอนุภาค ($R$) เพื่อสังเกตการเปลี่ยนสีและคำนวณช่องว่างแถบพลังงานตามสมการของบรูส (Brus Equation) ได้ทันทีผ่านการจำลองเสมือนจริง 60 FPS:
\begin{center}
\url{https://chewa.rbru.ac.th/nanophysics/simulations/chapter02_quantum_confinement_cnt.html}
\end{center}
\end{tcolorbox}
```

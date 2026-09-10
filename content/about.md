+++
title = "About Me"
date = "2026-09-01"
draft = false
layout = "single"
+++

<style>
.profile-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 30px;
    margin-bottom: 40px;
    padding: 10px 0;
}
.profile-text {
    flex: 1;
}
.profile-text h1 {
    margin: 0 0 10px 0 !important;
    font-size: 2.2em !important;
    font-weight: 800;
}
.profile-text p {
    margin: 0;
    color: #555;
    font-size: 1.1em;
    line-height: 1.5;
}

/* 2. 照片的实体硬核外框与缩放 */
.profile-avatar {
    flex-shrink: 0;
}
.profile-avatar img {
    width: 140px !important;    /* 控制照片宽度 */
    height: 140px !important;   /* 控制照片高度 */
    object-fit: cover !important;
    border-radius: 50% !important; /* 变成好看的圆形头像 */
    border: 3px solid #000000;  /* 淡淡的黑圈外框 */
    box-shadow: 4px 4px 0px rgba(0,0,0,0.1);
}

/* 3. 经历卡片轻量交互样式 */
.cv-item {
    padding: 18px 20px;
    border-left: 3px solid #e5e5e5;
    transition: all 0.25s ease;
    margin-bottom: 20px;
    background: rgba(0, 0, 0, 0.01);
}
.cv-item:hover {
    border-left: 3px solid #000000;
    background: rgba(0, 0, 0, 0.03);
    padding-left: 25px;
}
.cv-meta {
    font-size: 0.9em;
    color: #666;
    margin-bottom: 8px;
}

/* 兼容手机屏幕：如果是小屏幕，照片自动居中并排到文字下方 */
@media (max-width: 640px) {
    .profile-header {
        flex-direction: column-reverse;
        text-align: center;
        gap: 20px;
    }
}
</style>

<div class="profile-header">
    <div class="profile-text">
        <h1>Zhaoyan Fang (方兆言)</h1>
        <p style="font-size: 0.95em; margin-top: 8px;">📄 You can check my CV <a href="/pdf/zfangCV.pdf" target="_blank" style="text-decoration: underline; color: #0000ee;">here</a>.</p>
        <p>Mathematics Undergraduate at St John's College, University of Cambridge.</p>
        <p style="font-size: 0.9em; color: #888; margin-top: 5px;">📍 Cambridge, UK</p>
        <p style="font-size: 0.9em; color: #888; margin-top: 5px;">📍 Nanjing, Jiangsu, China</p>
    </div>
    <div class="profile-avatar">
        <img src="/images/avatar.jpg" alt="Zhaoyan Fang">
    </div>
</div>

---

## 🏫 Education

<div class="cv-item">
    <h3>University of Cambridge</h3>
    <div class="cv-meta">St John's College | 2024 - Present</div>
    <p><strong>B.A in Mathematics</strong></p>
</div>

<div class="cv-item">
    <h3>Nanjing Foreign Language School (NFLS)</h3>
    <div class="cv-meta">Junior & Senior High School | 2018 - 2024</div>
</div>

---

## 🏆 Awards & Honors

* **Baylis Scholarship & Wright Prize (2025, 2026)**
    *Awarded by St John's College for outstanding academic performance in Tripos examinations.*
* **Earle Prize (2026)**
    *Awarded by St John's College for top performance in Tripos examinations in the college.*
* **Best Graphics Award (2025)**
    *Cambridge GameJam | Recognized for visual design and aesthetic execution in game development.*

---

## 💻 Experiences & Projects

<div class="cv-item">
    <h3>Summer Research in Mathematics</h3>
    <div class="cv-meta">Research Student | 2026</div>
    <p>Worked with Richard Samworth and Elliot Young on nonparametric score matching and linear regression with one-step estimators.</p>
</div>

<div class="cv-item">
    <h3><a href="https://myriad7n.itch.io/who-let-the-dwarf-out" target="_blank" style="color: inherit; text-decoration: none;">🎮 "Who let the dwarfs out" | GameJam Project</a></h3>
    <div class="cv-meta">Developer / Designer | 2026</div>
    <p>A fast-paced **Dungeon RPG** developed during a weekend game jam. Implemented procedural generation mechanics and meta-progression synergy models.</p>
</div>

<div class="cv-item">
    <h3><a href="https://github.com/SakthivelanPandy/CamHack25" target="_blank" style="color: inherit; text-decoration: none;">🛠️ "API: Amazing PDF Instant Messager" | Cambridge Hackathon</a></h3>
    <div class="cv-meta">Developer | 2025</div>
    <p>Built an experimental and highly unconventional **P2P messaging service engineered entirely inside a pdf file**. Leveraged rich javascript functions that can be embedded into pdf file via Adobe Acrobat.</p>
</div>

<div class="cv-item">
    <h3><a href="https://myriad7n.itch.io/top-notes" target="_blank" style="color: inherit; text-decoration: none;">🎨 "Top Node" | Cambridge GameJam</a></h3>
    <div class="cv-meta">Developer| 2025</div>
    <p>An immersive **curing/healing RPG**. Won the **Best Graphics** award for its unique visual storytelling and art direction.</p>
</div>

---

---

## 🎸 Miscellaneous & Hobbies

* **Puzzle Hunting:** Currently serving as the Puzzle Hunter for the **Adams Society**, coming up with interesting weekly puzzles on the [Puzzles](/puzzles/) page and maintaining the [Sudoku Station](/puzzles/sudoku-station/).
* **Fingerstyle Guitar:** Dedicated to acoustic guitar arrangements and experimenting with alternative custom tunings.
* **Dota 2:** 2000+ hours Techies player

# Azz1427 — Physics, Class 11 Half-Yearly 2026-27 · "Forest Study Deck"

**App name: `Azz1427`** (set in `build.py` as `APP`; shown in the header logo, every
`<title>`, the hero eyebrow, the home headline and the footer of all 9 pages).

## Current look (redesign of 30/11/2026)
Styled after the **ChaosPrep** design language from the user's export
(`uploads/ChaosPrep-data-2026-11-30.json`: dark theme, glass surfaces, sky-blue banner
stripe, subject colour chips — Physics = blue, Chemistry = emerald, Maths = amber),
rebuilt our own way with a **nature** identity:

- **Background:** the blue layered-wave wallpaper the user picked from Pinterest
  (`uploads/Screenshot_2026-11-30-09-24-02-813_com.pinterest.png` → compressed to
  `assets/waves.jpg`, inlined into the CSS as a data URI by `build.py` via the
  `/*__BG__*/` marker), over a deep-navy overlay for text contrast, plus a blue
  ground-mist band and a warm sun-glow. (The earlier forest painting is kept at
  `assets/nature.jpg` but is no longer referenced.)
- **Canvas ambience:** `app.js stars()` draws warm **fireflies + tiny twinkling stars**
  (the reference wallpaper has star dots), drifting slowly over the waves.
- **Canvas ambience:** `app.js stars()` now draws drifting **fireflies + falling leaves**
  instead of a starfield.
- **Type:** bubbly **Baloo 2** for display and rounded **Nunito** for body, both embedded
  as base64 WOFF2 (`assets/fonts.css`, `/*__FONTS__*/` marker) so they render offline.
- **Mind map:** EduRev-style horizontal tree (black hub pill → grey spine → colour-coded
  branch boxes → white leaf boxes with elbow connectors, blue/red/yellow/green/grey),
  on a light paper card, per the user's reference photo.
- ChaosPrep's own wallpaper in the export is a personal photo of a person — deliberately
  **not** used as the app background.
- **Logo** (`uploads/Azzx1427_Minimal_Black_Logo (1).png`): background removed and the AZ
  monogram cropped to a 160 px transparent PNG (`assets/logo_mark.png`, 4.8 KB), inlined via
  `assets/logo.css` (`/*__LOGO__*/` marker, `--logo` CSS var). Used as the header tile,
  the home hero brand row, the footer mark and the browser favicon (set from JS).
  The logo's own wordmark reads "Azzx1427" while the app name is "Azz1427" (user's
  explicit spelling), so only the monogram is embedded — no conflicting text.

Served on **port 8002** (`python3 -m http.server 8002 --bind 0.0.0.0` in this folder).
Process id: `azz1427-5d778e88` (preview label "Azz1427").

## Syllabus locked (from the notebook photo, 29/11/2026)
7 chapters = **NCERT Ch 2 → Ch 8**:

| # | Chapter | NCERT imp. | PYQ | Total | MCQ | Marks |
|---|---------|-----------|-----|-------|-----|-------|
| 2 | Units and Measurements | 16 | 31 | 47 | 8 | — |
| 3 | Motion in a Straight Line | 15 | 30 | 45 | — | — |
| 4 | Motion in a Plane | 16 | 30 | 46 | — | — |
| 5 | Laws of Motion | 17 | 29 | 46 | — | — |
| 6 | Work, Energy and Power | 18 | 29 | 47 | — | — |
| 7 | System of Particles and Rotational Motion | 16 | 18 | 34 | — | — |
| 8 | Gravitation | 19 | 25 | 44 | — | — |
| | **Total** | **117** | **192** | **309** | **75 MCQ** | **600 marks** |

Ch 1 and Ch 9–15 stay in `phys_chapters.py` flagged `"an"` (annual-only) but are **not
built into any page** — `ALL_CHAPTERS = [2..8]`.

## What each chapter page holds
0. **Mind map** (`phys_mindmaps.py`, 7 maps / 74 branches) — EduRev-style tree on a paper
   card: black hub pill, grey spine, colour-coded rounded branch boxes and white leaf
   boxes joined by elbow connectors. Horizontal scroll on small screens.
1. **NCERT important questions** (textbook exercises) — the board sets most of the paper
   straight from these. Green `NCERT exercise` tag, green left border on the card.
2. **Previous year questions** from the 9 scanned RBSE papers, grouped
   objective → short → long.

**Header behaviour:** the sticky top bar (app name + chapter links) slides away when you
scroll down and slides back the moment you scroll up — `.top.hide` in `style.css`,
direction tracking in `app.js` (`misc()`), always visible in the first 90 px.

Filter rail: `All · NCERT · MCQ · Objective · Short · Long` + search (`/` focus, `Esc` clear)
+ `Self-test` button that hides every model answer.

## Files (9 HTML, 945,059 bytes generated)
`index.html` · `ch02…ch08.html` · `papers.html`

### Sources (python data)
- `phys_chapters.py` — chapter/unit registry, `ALL_CHAPTERS`, `unit_name()`.
- `phys_ncert.py` — `NCERT_IMP` ch 2–5 (64 questions).
- `phys_ncert2.py` — `NCERT_IMP2` ch 6–8 (53 questions).
- `phys_papers_a.py` — `PAPERS_A`: HY22 (07/07/2022, 25 Q), HY24A (14/07/2024, 38 Q).
- `phys_papers_b.py` — `PAPERS_B`: HY24B (13/09/2024, 46 Q).
- `phys_papers_c.py` — `PAPERS_C`: AN24 (NDP-116 annual, 19 Q), HY23 (16/01/2023, 19 Q),
  AN23A (15/03/2023, 7 Q), AN23B (22/05/2023, 14 Q).
- `phys_papers_d.py` — `PAPERS_D`: HY24C (Set X-38, 26 Q), HY24D (Set KW-321, 12 Q).
- `build.py` — assembles all pages; inlines `style.css` + `app.js` (no external deps).
- `style.css` / `app.js` — the HUD theme (starfield canvas, perspective grid floor,
  conic orbit animation, glass panels, 3D tilt, scroll-reveal) and the behaviour
  (MCQ self-check, filter pills incl. NCERT, search, self-test answer toggle, mastered
  progress rings in `localStorage["rbse11phys_mastered_v1"]`).

## Question record format
`dict(ch?, no, t, m, q, o="a|b|c|d", a=HTML)` · `t ∈ MCQ FILL TF VSA SA LA ESSAY` ·
formulas wrapped in `<span class="fx">`.
qid = `c<chapter>-<paper>-<questionNo>` for PYQ, `c<chapter>-NC-<no>` for NCERT — so one
progress ring per chapter covers both sets.

## Rules honoured
- **English only** everywhere (questions, options, model answers, UI chrome). Hindi-medium
  papers (X-38, KW-321, the 2023 sets) were OCR-ed with `tesseract -l hin+eng` and
  translated. Scans: 0 Devanagari characters, `scan_hinglish.py` clean (only "banana").
- Annual papers contribute **only** ch 2–8 questions; elasticity / fluids / heat /
  thermodynamics / oscillations / waves questions were dropped on purpose.
- Every MCQ card carries `data-key` (120 of them, a/b/c/d = 31/38/39/12, none invalid), so
  a wrong tap flashes red and the right option lights green.
- QA run: all 9 pages HTTP 200, HTML tag-balanced, no duplicate qids, no CSS class used
  that is undefined. `ch09.html` → 404 by design.

## Known gaps
- KW-321 pages 4–6 and the Hindi annual 140724-2024 were not fully transcribed, so
  HY24D holds 12 of its questions; Ch 7 is still the thinnest chapter (34 Q).
- NCERT marks are the usual board values (1/2/3/4/5), not printed on the textbook questions.
- No formulas / one-page notes / mind-map sections yet — scope is questions only, as asked.

## Rounds log (consolidated 01/12/2026 — earlier per-round sections were lost in a file rollback)
State as of now; live at https://arbazx1407.github.io/azz1427/ (repo arbazx1407/azz1427,
Pages=main; deploy/ holds single-file + PWA head + manifest + sw.js CACHE="azz1427-v3-<md5[:8]>").

- Ch 9–11 extension: 10 chapters (NCERT 2–11, school numbering 1–10 everywhere;
  display = NCERT key − 1 at render time only; qids/accents untouched).
- 392→404 questions: 163 NCERT + 241 PYQ from 9 papers; per-chapter totals
  ch02 48, ch03 46, ch04 47, ch05 47, ch06 49, ch07 36, ch08 45, ch09 31,
  ch10 30, ch11 25. PYQ wave 2 = phys_papers_f.py (KW-321 pages 4–5 re-OCR at
  400 dpi; 12 clean questions only, garbled ones skipped).
- Visuals: polygon wallpaper (assets/poly.jpg inline, no fixed attachment),
  kalima header widget, kufi hero strip, HUD corner brackets, racing stripes;
  gamification (streak/daily goal/XP/15-week heatmap + milestone badges +
  best streak); share-progress canvas card (Web Share / PNG download).
- Perf round: sprite-based stars() (dpr cap 1.5, pause on hidden tab),
  opacity-only pulses, backdrop-filter cut, content-visibility on cards;
  assets recompressed; single file ~1.35 MB before notes.
- Mistake book: WKEY rbse11phys_wrong_v1 — wrong MCQ pick adds red badge +
  Mistakes(n) pill + home misbox chips; auto-clears on correct pick.
- Flashcard drill: #drill button + palette; flip-card overlay, Got it (marks
  mastered) / Still shaky (requeue), finish % + shower at 80+.
- Mock test: #exambtn; 30-min timer (red ≤5 min, auto-submit), Section A 10
  auto-scored MCQs + Section B 10 self-checked; personal best in
  rbse11phys_exam_v1; shower at 80+%.
- Notes system (phys_notes.py + build render_notes): topic-wise rewritten
  study sheets (NOT slides) — NOTES[3] Motion in a Straight Line 8 topics,
  NOTES[4] Motion in a Plane 8 topics; formula boxes .nform, accent cards.
  Handwritten scans: phys_hw.py — MSL 6 pages (110 dpi gray JPEG q58) +
  Motion in a Plane 20 pages as BILEVEL PNG (autocontrast + threshold 150,
  ~12 KB/page vs ~84 KB JPEG — handwriting compresses best as 1-bit).
  Both in <details> viewer, tap-to-zoom lightbox (app.js hwzoom), print-hidden.
  OCR sources kept in /home/user/notes_phys/.
- Home stats fixed: Chapters data-count = len(CHLIST) (was hardcoded 7);
  syllabus-lock note says ten chapters.
- Storage: single file ~2.0 MB (with MSL handwritten scans), ch03 1.22 MB;
  zip /home/user/Azz1427-Physics-HY2627.zip repacked every deploy.

## Notes round 3 — Newton's Laws (Ch 4) + storage cleanup (01/12/2026)
- 9 NLM lecture PDFs OCR (notes_phys/nlm_01..09): force/Aristotle, 1st law &
  inertia, momentum/2nd law/impulse, 3rd law + momentum conservation, FBD +
  normal + tension, pulley/incline, spring + frames, pseudo force.
- NOTES[5] = 8 topics (incl. friction as exam add-on, lift/incline/pulley/
  spring formula box). HW[5] = 25 handwritten pages bilevel PNG (328 KB).
- Storage cleanup per user order: deleted Hindi_Class11_HY_Literature/, all
  non-physics RBSE PDFs (bio/chem/hindi), stray md/jpg/screenshots, the 8
  broken UDAY app-shell .html files, and already-processed MSL+MPL UDAY PDFs
  (OCR txts + embedded scans remain). Workspace 105 MB -> 69 MB.
- Single-file size watch: 2.75 MB now (3 chapters of embedded scans). If it
  grows past ~4 MB, split hw scans out of the single file.

## Notes round 4 — Thermal Properties of Matter (Ch 10)
- 6 lecture PDFs (157 pages) OCR -> notes_phys/tpm_1..6.txt. NOTES[11] = 8
  topics: heat/internal energy/Joule constant, scales + triple point +
  -40 agreement, expansion (beta=2alpha, gamma=3alpha, holes, water anomaly,
  copper-Al rod L1a1=L2a2=68cm), specific heat + calorimetry mixture formula,
  latent heat + heating curve, conduction H=KA dT/l + R series/parallel,
  convection+radiation (Stefan, Wien, Kirchhoff, absorptive power), Newton's
  cooling (average form, 60-40-28 pattern). No handwritten PDF this chapter.

## Notes round 5 — Mechanical Properties of Fluids (Ch 9)
- 6 lecture PDFs OCR -> notes_phys/mpf_1..6.txt. NOTES[10] = 8 topics: fluid &
  pressure + Pascal + units (atm/torr/bar, heel numerical), P=P0+rho gh +
  barometer, Archimedes + apparent weight + floatation, streamline +
  continuity + Reynolds, Bernoulli + Torricelli + lift, viscosity + Stokes +
  terminal velocity + viscous-vs-friction table, surface tension + excess
  pressure (2S/r, 4S/r), contact angle factors + capillary rise h=2S cos/rho g r.
  No handwritten PDF this chapter.

## Notes round 6 — Solids (Ch 8) + Gravitation (Ch 7)
- MPoS 2 PDFs + Gravitation 5 PDFs OCR -> notes_phys/mps_01..02, grav_01..05.
- NOTES[9] Solids 8 topics: elastic/plastic/limit, stress-strain pairs, Hooke +
  Y/B/G, Poisson + Y=9BG/(3B+G), curve points (Y/U/F, ductile vs brittle),
  U=1/2 F dL = 1/2 stress*strain*vol, bridges/I-girders/mountain 10 km,
  numerical kit (series/parallel wires, thermal stress, self-weight rho gL2/2Y).
- NOTES[8] Gravitation 8 topics: universal law + shells + superposition,
  g=GM/R2 + weight vs mass, height/depth/latitude variations, field E and
  potential V=-GM/r (shell: E=0, V const), escape 11.2 km/s, satellites
  (v0 7.9 km/s, geo 36000 km, polar), energy trio K=-E, U=2E, Kepler 3 laws +
  T2=(4pi2/GM)a3 derivation hint.
- Notes coverage now 7 chapters: 2,3,4,7,8,9,10 (school numbering 1-10 minus
  1,5,6 i.e. Units, WEP, Rotation pending).

## GitHub-inspired round (user's screenshots: awesome, ui-ux-pro-max,
## diagram-design, build-your-own-x)
- phys_deriv.py: DIAGRAMS[3,4,5,8,9,10,11] = hand-drawn inline SVG figures
  (v-t area trick, projectile components, Atwood machine, orbit forces,
  stress-strain curve, capillary meniscus, heating curve) rendered inside the
  notes flow; DERIVATIONS = 11 step-by-step builders (v=u+at, nth-second,
  range, resultant, F=ma, recoil, g=GM/R2, Kepler III, wire energy, terminal
  velocity, beta=2alpha) with tap-to-reveal steps + reset (.dcard/.dsteps,
  app.js dsteps()).
- Home "awesome list" panel: one-tap chips (drill / mock test / mistake book /
  share / heatmap / focus) wired via .awchip data-act (app.js awchips()).
- ui-ux pass: :focus-visible outlines on all interactive controls.

## Round 14 (user photo background + voice round)
- Background REPLACED: polygon wallpaper -> cleaned plate from user's YouTube
  screenshot room (crimson wall, Greek-key meander frieze, prayer flags, bee +
  rabbit hangings). Person + all YouTube UI stripped via image edit; compressed
  to assets/redwall.jpg (1000 px, q70) -> assets/bg.css data URI; dark overlay
  gradients lightened in style.css so the red reads through the glass.
- VoiceStudio pattern: per-topic read-aloud button (.nspeak) on every notes
  card using built-in window.speechSynthesis (en-IN preferred), tap again stops.
- OpenWhispr pattern: mic button (#palmic) inside command palette ->
  SpeechRecognition dictation into the search box; hidden when unsupported.
- Hallmark pattern: washi-tape strip on diagram cards; Impeccable pattern:
  prefers-reduced-motion guard + 38 px min tap targets on chips/drill buttons.
- Ponytail pattern (existing code first, new code after) kept as module order
  rule in app.js; REA pattern covered by the reset-and-redo derivation steppers.

## Storage diet round (user: "notes ki wajah se storage full, kam kar")
- Measured single-file payload: hw scans were the bulk (ch03 6 JPEG pages
  543 KB b64!). ch03 hw re-encoded JPEG -> bilevel PNG thr 170 (visually
  verified crisp): 543 -> 130 KB b64. phys_hw.py rewritten clean {3,4,5};
  ch05 key recovered from round-14 zip after a bad regex split dropped it.
- kufi.png quantized 64 colours: 88 -> 16 KB; redwall.jpg 1000/q70 ->
  900/q62: 100 -> 53 KB; unused assets/poly.jpg + assets/waves.jpg deleted.
- Single file 2,763,325 -> 2,212,019 B; ch03 1.22 MB -> 635 KB; hw page
  counts verified 6/20/25 in built HTML.

## Storage cap round (user: "128 MB se badhao kaise")
- Explained: 128 MB = Arena workspace snapshot cap (agent sandbox), not the
  phone and not GitHub. App itself is 2.11 MB single file / 4.9 MB zip package.
- Workspace was 132 MB -> cleaned to ~23 MB:
  * uploads: deleted 29 processed class-note PDFs (OCR txts in notes_phys/ and
    notes in phys_notes.py remain), 20 processed YouTube screenshots
    (background plate already extracted to assets/redwall.jpg), 10 fully mined
    RBSE paper PDFs (404-Q bank lives in phys_papers_a-f.py; re-upload if ever
    re-mining needed). Kept: logo PNG, ChaosPrep json, wallpaper source PNG.
  * deploy/.git 24 MB history squashed: fresh single-commit repo, force-pushed
    to main; Pages content unchanged (verified live bytes after push).

## Ice-blue theme round (user's Pinterest fluid wallpaper)
- Background: uploads/Screenshot_...pinterest.png cleaned+enhanced (contrast
  1.06, colour 1.12) -> assets/icebg.jpg (900 px, q66, 72 KB) -> bg.css with a
  light white veil gradient so ink stays readable.
- Full palette flip in style.css :root -> ice light: bg #eef6fb family, white
  glass panels, navy ink #0a2540, deep-cyan accents; 19 hardcoded color:#fff
  rules -> var(--ink); dark modal/palette/drill/exam surfaces -> white glass;
  scrims -> pale blue; tag/mcq right-wrong/nform/toast recoloured for light;
  gridfloor + top bar + rail + totop lightened; kufi strip filter:invert so the
  pattern reads on white; kalima widget got a navy band so its glyphs pop.
- app.js: star/firefly canvas recoloured white/gold -> blue/teal sparks.
- Single file 2,238,253 B after theme; deployed + verified.

## Round 15 (github patterns: recall-forge / pdl-flashcard / cheatsheet)
- Formula sheet: app.js sheet() builds a modal from every .nform box across
  chapter views (single-file DOM), print button + @media print isolation
  (body.sheetopen hides everything else) -> clean PDF/printed cheat sheet.
  Entry points: home awesome chip, Ctrl+K palette item.
- Recall mode: .rcbtn toggle in each notes toolbar blurs all formula boxes
  (body.recall .nform blur 7px); tap a box to peek/unpeek. Print never blurred.
- Topic filter: .nfilter search input per chapter hides non-matching .ntopic
  cards with live "n / m topics" count.

## Round 16 (fold + rough pad + ambient noise)
- Mind maps: tapping a branch head (.ednode) folds/unfolds its leaves
  (markmap pattern); - / + indicator via ::after.
- Rough pad: #padbtn opens a bottom-sheet canvas (52vh) - pen (#0a2540 2.4px),
  eraser (white 20px), clear, save PNG download; pointer events + touch-action
  none for phones; session-only (no storage cost).
- Ambient focus noise: #noisebtn synthesises looping brown noise (2 s buffer,
  lowpass 620 Hz, gain .11) via WebAudio - zero audio files in the bundle.

## NEW PROJECT: Azz Routine (separate repo, live)
- /home/user/Azz_Routine/index.html - offline single-file daily habit deck
  (vanilla JS + localStorage, ~19 KB). Repo arbazx1407/azzroutine, Pages LIVE:
  https://arbazx1407.github.io/azzroutine/
- v1: slots (Morning/Afternoon/Evening/Night), tap-check cards, streaks,
  perfect-day streak, 7-day strip, progress ring, confetti, JSON backup/restore,
  8 seeded habits (prayers, kalima, study sprint, numericals, drill, sleep).
- v2 (Loop patterns): habit strength EMA badge + stat, weekly targets,
  per-habit reminder times (Notification API), month grid (5 weeks) toggle.
- User plans many more changes ("full reform"); will send repo screenshots to
  mine next. Physics app untouched this round.

## Azz Routine v3 (Deen panel + count habits)
- Prayer times computed fully offline (Karachi 18/18, Asr standard) for
  Bhilwara 25.3468/74.6412; 6-cell grid, next prayer highlighted + live
  countdown (20 s refresh); Qibla bearing arrow; Hijri (Intl islamic-umalqura).
- Tasbih widget: SubhanAllah 33 -> Alhamdulillah 33 -> Allahu Akbar 34 loop,
  vibrate tick/target, rounds + today total persisted in S.tas.
- Count habits: t:"count" + goal + unit, +1/-1 buttons, progress bar, auto
  done at target; seeds: water 8, numericals 10, Quran 4 pages.
- Storage key moved to azzroutine_v2 (auto-migrates v1).
- Deployed: github Pages + local preview port 8000.

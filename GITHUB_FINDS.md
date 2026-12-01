# GitHub finds for Azz1427 (searched 2026-11-30)

Public GitHub repo search, sorted by stars. Only things that could actually
help THIS app are kept. Verdict = what I recommend doing with it.

## 1. Spaced repetition ("review due" brain) — STRONG YES
- open-spaced-repetition/ts-fsrs — 896*, updated 2026-11-27 — the FSRS
  algorithm (what modern Anki uses) as a tiny TS/UMD package.
  https://github.com/open-spaced-repetition/ts-fsrs
- open-spaced-repetition/fsrs4anki — 4153* — the Anki integration (reference).
- open-spaced-repetition/py-fsrs — 541* — Python reference.
- open-spaced-repetition/leitner-box — 13* — dead-simple Leitner boxes.
USE: upgrade "Mark mastered" into a review scheduler — app opens with
"Today review: Ch 4 (12 q) · Ch 6 (5 q)" on expanding intervals
(1 → 3 → 7 → 16 → 35 days). Verdict: implement vanilla Leitner/FSRS-lite in
app.js (~60 lines, zero dependency, stays offline) — or inline ts-fsrs UMD.

## 2. Installable app (PWA) — STRONG YES (no repo needed, web standard)
- Vanilla PWA examples exist (ninuannvarghese/giphy etc.) but it is just
  manifest.webmanifest + service worker + icon.
USE: on the GitHub Pages deployment add manifest + sw.js + AZ-logo icons →
phone shows "Add to Home Screen", app opens full-screen like a native app and
works fully offline from cache. Perfect for the "give it to a friend" goal.
Caveat: only possible on the Pages hosting (multi-file), not inside the
single WhatsApp file.

## 3. Mind maps, interactive — MAYBE
- markmap/markmap — 13,313* — markdown → collapsible interactive mind maps.
  https://github.com/markmap/markmap
USE: optional "interactive" toggle next to each EduRev-style map. Cost:
+d3/markmap bundle (~350 KB) in the single file. Current static maps already
match the EduRev reference the user chose, so this is additive only.

## 4. Formula typesetting — MAYBE / LATER
- KaTeX/KaTeX — 20,557* — fast offline math typesetting.
  https://github.com/KaTeX/KaTeX
USE: render `.fx` formula spans as real maths. Cost: ~270 KB JS + font subset
(~+0.6 MB single file). Current plain-text formulas are readable; do only if
the file size growth is acceptable.

## 5. Focus timer — SMALL YES
- schmich/marinara — 2,453* (Chrome ext, too heavy) — concept only.
USE: ChaosPrep had a pomodoro; add a vanilla 25/5 focus-timer chip in the
header (~40 lines, no dependency).

## 6. Future content sources
- gadepall/ncert-textbooks — 10* — raw NCERT Physics/Chem/Math textbook PDFs
  (Class 11 & 12). https://github.com/gadepall/ncert-textbooks
  USE: source material when extending to full-year / Class 12 later.
- RBSE-specific search: ZERO repos. Our OCR'd RBSE half-yearly paper bank
  (192 PYQs, 9 papers) has no equivalent anywhere on GitHub — the app's
  question bank is genuinely unique content.

## Recommended build order
1. PWA install on Pages (manifest + sw + icons) — biggest share-win, ~1 h.
2. Review-due scheduler (FSRS-lite/Leitner in app.js) — real study science.
3. Focus-timer chip.
4. (optional) KaTeX formulas, markmap interactive toggle.

## UI round 2 (2026-11-30 evening) — searched, then built vanilla
- canvas-confetti (catdad, 12,876*) — concept taken; implemented as a ~50-line
  zero-dependency confetti engine on its own canvas: small burst at the button
  when a question is mastered, full-screen shower + gold toast at 100% chapter.
- notyf (caroso1222, 2,875*) — concept taken; mini toast system (#toasts,
  max 3 stacked, 2.6 s) for milestones (25/50/75/100%) and timer switches.
- View Transitions API (native, no repo) — single-file router now wraps view
  swaps in document.startViewTransition with fade/slide keyframes; instant
  fallback on old browsers.
- lenis (17,552*) — skipped on purpose: hijacked scroll would fight the
  auto-hide header and scrollTo; native smooth scroll stays.
- animate.css (83,089*) / vanta.js — skipped: reveal() + own firefly/star
  canvas already cover it at 0 KB cost.
- hover.css / bootstrap-print-css (coliff) — concepts taken: press-scale
  micro-interactions, :focus-visible rings, extended @media print so any
  chapter prints as clean white revision notes (answers force-shown).

## Nav round 3 (2026-12-01) — menu reform
- GitHub's own **command palette (Ctrl+K)** pattern — implemented vanilla:
  fuzzy jump list (7 chapters + papers + home + 3 actions), arrow/enter/esc keys.
- Segmented top bar with **sliding pill indicator** (animated transform) replacing
  the 9-link wrap nav; "Chapters (7)" opens a glass **dropdown** listing all seven
  chapters with unit, question count and live mastered % (green at 100%).
- Mobile (<560 px): hamburger opens the same list as a **slide-in sheet** with
  Home/Papers rows; palette button collapses to icon.
- Repos surveyed: react-command-palette (645*), CmdPalGitHubExtension (93*),
  TW-commandpalette (43*), CSS sliding-tab indicators — all concepts, zero deps used.

## Gamification round (standing-order round 1)
- Duolingo patterns (streak flame, daily goal ring/bar, XP levels) implemented
  vanilla: localStorage `rbse11phys_act_v1` = {day: master-events}; streak counts
  consecutive active days (today grace), goal = 10 masters/day, XP = 10/master,
  level every 150 XP with gradient bar.
- GitHub's own contribution-graph pattern: 15-week Monday-aligned heatmap of
  study activity on home (`.hm` grid, 4 intensity tiers, date tooltips).
- Next rounds queued: KaTeX formula typesetting (optional, size cost),
  markmap interactive toggle, DONE: flashcard drill mode from mind-map leaves,
  DONE: share-progress card generator.


## Research round 6 (2026-12-01) — mistake book
Searched: mistake book study app / wrong answer tracker quiz / error notebook
revision / exam revision tracker / study streak habit tracker / progress
dashboard vanilla. All repos small (≤10★) but the *pattern* is standard in
CN exam-prep apps: Smart-Quiz-Tutor (AI quiz + SM-2 + wrong-answer tracking +
heatmap), wuliao00/StudyKit (offline-first 错题本). Implemented our own
vanilla mistake book (see _INVENTORY.md). Queued next: KaTeX-style formula
rendering check, new PYQs, markmap toggle.

## Round 7 finds (from user's 20 new screenshots)
- moriluto/rea (REA): reverse-engineer anything -> mapped to derivation
  steppers (redo-from-scratch learning); no separate feature needed.
- DietrichGebert/ponytail: existing code first, new code after -> adopted as
  app.js module ordering rule (core init, then enhancement hooks).
- Nutlope/hallmark: sites that don't look AI-generated -> washi-tape + hand
  drawn SVG accents instead of stock gradients.
- pbokaus/impeccable: one-command interface polish -> reduced-motion media
  query, tap-target minimums, focus-visible (previous round) = our polish pass.
- debpaish/VoiceStudio (ElevenLabs alt): TTS -> built-in speechSynthesis
  read-aloud on notes (zero deps, offline on Android with Google TTS).
- OpenWhispr (Wispr Flow alt): dictation -> built-in SpeechRecognition mic in
  the command palette.
- Not adopted (infra, not study): open-higgsfield, AppFlowy, OpenProject,
  cal.com, Chatwoot, Cap - server products, would break the offline single-file
  rule; noted only.

## Round 8 finds (active-recall / cheatsheet patterns)
- jackson9413/recall-forge: cloze deletion + atomic cards -> our recall mode
  (blur formula boxes, tap to peek) brings cloze-style active recall to notes
  without a card authoring UI.
- SKA999/recall-flashcards: offline FSRS web app (confirms our offline
  single-file + service-worker direction); cloze note type noted.
- LuongPham16/pdl-flashcard: type-the-answer cloze with letter hints ->
  peek-instead-of-type chosen for cheap-Android speed (one tap, no keyboard).
- Cheatsheet pattern (printable one-pager): formula sheet modal compiles every
  .nform box from all chapters in the single-file DOM, print CSS isolates it.
- Docs-search pattern: in-notes topic filter input (hide non-matching cards +
  live count) instead of a heavy full-text index.

## Round 9 finds (canvas + fold patterns)
- zxdr4gon/vectorboard: zero-dep vanilla canvas whiteboard (pointer events,
  touch) -> inspired the rough pad, trimmed to pen/erase/clear/save for speed.
- jakecernet/Whiteboard + Ellon-M/sketchpad: draw + save-as-image loops ->
  our pad's save-png export.
- markmap folding UX: click a branch head to collapse/expand its leaves ->
  .edbr.folded on our EduRev-style maps (queue item closed).

## Round 10 finds (habit-tracker patterns, for Azz Routine project)
- iSoron/uhabits (Loop Habit Tracker, ~14k stars) + forks (kfkhalili/khabits):
  * habit strength = exponential smoothing (reps build, misses decay gently,
    a bad week after a good month does not wipe progress) -> strength(hid)
    120-day EMA, decay .97 / +.03 per check, shown as badge + 4th stat.
  * flexible schedules (3x/week etc.) -> per-habit weekly target wk 7/5/3/2,
    week score = mean(min(1, checks/wk)); perfect-day counts daily habits only.
  * per-habit reminders at chosen hour -> Notification API ping while app open
    (20 s poll, once per habit per day).
  * detailed history graphs -> 5-week contribution-style month grid toggle.

## Round 11 finds (Islamic-app references for Azz Routine v3)
- batoulapps/adhan-js (+ goharanwar/namaz fork): calculation methods doc ->
  Karachi method (Fajr/Isha 18 deg) implemented from scratch in vanilla JS
  (praytimes solar maths: julian day, declination, eqt, angle-based times,
  Asr shadow-factor 1), next-prayer countdown + Qibla bearing formula.
- rahlouni/prayer_calculator: next-prayer countdown + Hijri via Intl
  umalqura + qibla compass UI patterns.
- NirochiCode/flipper-dhikr + slowmoe17/sibhati + iamfaraz/tasbih:
  33/33/34 auto-advancing sequence, vibration tick per count + pattern at
  target, round counting, daily/all-time totals -> our tasbih widget.
- Count-type habits (Quran pages / water glasses) patterned after Quran
  companion page-per-day trackers.

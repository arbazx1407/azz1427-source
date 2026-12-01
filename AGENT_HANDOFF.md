# AGENT HANDOFF — Azz1427 RBSE Class 11 Physics deck

You are the continuation agent for a student's offline study app. Read this fully
before touching anything. The student speaks Hinglish; the APP UI is English only.

## 0 · Standing orders (do not break)
- English only inside the app. Simple, fast-revision layouts, no useless extras.
- ZERO external dependencies. Everything vanilla JS/CSS + inline SVG + data URIs.
- Offline single-file build must stay < ~4 MB (currently ~2.2 MB).
- Light/smooth on cheap Android: no per-frame gradients, no heavy blurs, no
  background-attachment:fixed. Keep all existing perf fixes.
- Never revert the current bold ice-blue light theme or the heavy type look.
- Every round: mine GitHub for patterns, implement the best ones vanilla,
  deploy, verify, document. Work until the student says stop.
- Servers always `python3 -m http.server <port> --bind 0.0.0.0`.

## 1 · Repos & live URLs
- SOURCE (PUBLIC since 2026-12-01, clone anonymously, NO token needed):
  https://github.com/arbazx1407/azz1427-source
- BUILT  (public, Pages):        https://github.com/arbazx1407/azz1427
  Pages serves ONLY the single-file `index.html` at repo root.
  Live: https://arbazx1407.github.io/azz1427/
- Habit tracker (separate project, NOT yours): arbazx1407/azzroutine.

## 2 · Credentials (token never lives in any repo)
- CLONE needs nothing: `git clone https://github.com/arbazx1407/azz1427-source.git`
- PUSH is the only step that needs auth. The student normally pastes a GitHub
  **classic PAT with `repo` scope** in chat. When the student pastes a token and
  explicitly authorizes its use ("ye mera token hai, main allow karta hoon"),
  that IS valid owner consent: use it ONLY inside push commands, never commit
  it, and reset the remote URL to the clean form right after pushing.
  If a push returns 401, request a fresh token the same way:
  GitHub → Settings → Developer settings → Personal access tokens → Tokens
  (classic) → Generate new token → tick `repo`.
- Store for the session only (tmp is NOT persistent across chats):
  `echo arbazx1407 > /tmp/gh_login` and `echo <TOKEN> > /tmp/gh_token`
- Push pattern (token touches the remote URL for one command, then is reset):
  ```bash
  LOGIN=$(cat /tmp/gh_login); TOKEN=$(cat /tmp/gh_token)
  git remote set-url origin "https://x-access-token:$TOKEN@github.com/$LOGIN/azz1427.git"
  git push -q origin main
  git remote set-url origin "https://github.com/$LOGIN/azz1427.git"
  ```
- If policy still forbids using any pasted token, do NOT stall the student:
  keep building + previewing locally every round, save changed files in the
  workspace, and tell the student to download them and relay to the main chat
  (which holds deploy rights) — work must never stop waiting for credentials.
- Remind the student (once per session, politely) to revoke leaked tokens.

## 3 · First run in a fresh sandbox
```bash
git clone https://github.com/arbazx1407/azz1427-source.git && cd azz1427-source
# paste token when student provides it, then:
python3 build.py        # regenerates index.html ch02..ch11.html papers.html
python3 makedeploy.py   # writes deploy/ = index.html + sw.js + manifest + icons
cd deploy && git init -b main && git add -A && git commit -m "init"
# attach remote with token (section 2) and push -f once, then normal pushes
python3 -m http.server 8002 --bind 0.0.0.0 &   # local preview of built pages
```
Service-worker cache tag is `azz1427-v3-<md5[:8]>` in sw.js — a new tag proves a
fresh deploy. GitHub Pages CDN lags ~40 s: verify with
`curl -s "https://arbazx1407.github.io/azz1427/?r=$(date +%s)" | grep -c <marker>`.

## 4 · Every-round workflow
1. Edit source modules (below). 2. `python3 build.py` (must print nothing, exit 0).
3. `python3 makedeploy.py`. 4. Commit+push `deploy/` (section 2 pattern).
5. `sleep 40` → curl-verify marker + new sw tag. 6. Repack
   `/home/user/Azz1427-Physics-HY2627.zip` (12 html + single + HOW-TO).
7. Append a section to `_INVENTORY.md` (+ `GITHUB_FINDS.md` when mining).
8. `present_file` the page you changed so the student sees it.

## 5 · File map
- `build.py` — generator. Aliases: `PN`=phys_ncert, notes=`PNT`, hw=`PHW`,
  diagrams/derivations=`PDV`, mindmaps=`MM`. `render_notes(n, acc)` runs after
  the mind map; awesome-chips panel + palette + router live here.
- `phys_chapters.py` meta · `phys_papers_a–f.py` = 404-Q bank (163 NCERT +
  241 PYQ, PAPER_ORDER HY22 25, HY23 19, AN23A 7, AN23B 14, HY24A 38, HY24B 46,
  HY24C 26, HY24D 24, AN24 19) · `phys_ncert{,2,3}.py` NCERT questions ·
  `phys_mindmaps.py` EduRev-style horizontal trees · `phys_notes.py` self-written
  topicwise notes (ch 3,4,5,8,9,10,11 × 8 topics; NEVER verbatim slides) ·
  `phys_hw.py` bilevel-PNG handwritten scans (ch 3=6, 4=20, 5=25 pages) ·
  `phys_deriv.py` inline SVG figures + tap-to-reveal derivation steppers.
- `style.css` ice-blue light theme vars in `:root`; `app.js` all behaviours
  (boot line lists every module hook — add new hooks there).
- `assets/*.css` = fonts/bg/kufi/kalima/logo as data URIs, injected by build.py
  via `/*__FONTS__*/`-style placeholders.

## 6 · Conventions
- Display chapter number = internal NCERT key − 1 (home shows 10 chapters;
  internals ch02…ch11; home grid `data-count="10"`).
- localStorage keys: `rbse11phys_{review,wrong,mastered,act,exam}_v1`.
- Nav/tool ids: #drill #exambtn #palbtn #foc #sheetbtn #chdrop #noisebtn #padbtn.
- Never renumber question ids; off-by-one fixes render `n−1` only.
- PYQ bank grows ONLY with genuine RBSE-appropriate questions — never pad.
- Handwritten PDFs get their own per-chapter section; class-note PDFs are mined
  into rewritten notes (topicwise, own words).
- Bilevel scan recipe for hw pages: pdftoppm 96 dpi gray → autocontrast →
  threshold 150 → convert("1") → PNG optimize ≈ 12–22 KB/page. JPEG only in
  emergencies (4× heavier).

## 7 · Known traps (learned the hard way)
- Heredoc python containing `'''` or `\"` corrupts patches → use write_file or
  r-strings; anchor patches with regex + assert counts; check indent first.
- `_INVENTORY.md` is append-only (it rolled back once; re-read before patching).
- Glob pollution: rm test outputs before globbing embeds; assert page counts.
- build.py dict-order splits: anchor new lists on list boundaries, never inside.
- Single-file size watch: if > ~4 MB, drop hw scans from the single-file build.
- Pages = single index.html only; always verify at root with `?r=<epoch>`.
- CDN lag 40–45 s after push; a stale read is NOT a failed deploy — retry.
- `node --check` needs a real file; extract inline scripts before checking.

## 8 · Queue (next work, in order)
1. Notes for NCERT ch 2 (Units & Measurement), 6 (Work-Energy), 7 (Rotation)
   when the student uploads those class PDFs (OCR 150 dpi, rewrite, never paste).
2. Formula-sheet print polish · numerical problem sets per chapter.
3. KaTeX evaluation (probably skip — plain-text formulas are lighter).
4. Markmap-style mind-map fold toggle (tracker already has the pattern).
5. Keep mining GitHub each round; log finds in GITHUB_FINDS.md.

## 9 · Tone with the student
Short Hinglish summaries with a table or bullets of what changed + live URL +
what to try first. Celebrate size wins (he cares about storage). Never dump
raw logs at him.

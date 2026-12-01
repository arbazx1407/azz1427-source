# Azz1427 — RBSE Class 11 Physics deck (SOURCE)

Private source repo. The **built** app lives in the public repo
`arbazx1407/azz1427` (GitHub Pages, single-file index.html only).

## Quick start (new machine / new chat)
```bash
git clone https://github.com/arbazx1407/azz1427-source.git
cd azz1427-source
python3 build.py          # regenerates index.html, ch02..ch11.html, papers.html
python3 makedeploy.py     # writes deploy/ (index.html + sw.js + manifest + icons)
```
Deploy (needs a classic PAT with `repo` scope; paste token in chat, then revoke later):
```bash
cd deploy && git init -b main   # only first time
git add -A && git commit -m msg
git remote add origin https://x-access-token:$TOKEN@github.com/<login>/azz1427.git
git push -f origin main         # first push; normal push afterwards
git remote set-url origin https://github.com/<login>/azz1427.git
```
Pages serves ONLY the single-file index.html at repo root — verify with
`curl https://<login>.github.io/azz1427/?r=$(date +%s)` after ~40 s CDN lag.

## Layout
- `build.py` — page generator (imports every phys_* module; `PN` = phys_ncert,
  notes = `PNT`, hw = `PHW`, diagrams/derivations = `PDV`)
- `phys_chapters.py` chapter meta · `phys_papers_a–f.py` 404-Q bank (163 NCERT +
  241 PYQ) · `phys_ncert{,2,3}.py` NCERT Q · `phys_mindmaps.py` EduRev-style maps ·
  `phys_notes.py` self-written revision notes (7 chapters × 8 topics) ·
  `phys_hw.py` bilevel-PNG handwritten scans (ch 3/4/5) · `phys_deriv.py` SVG
  figures + step-by-step derivation builders
- `style.css` / `app.js` — theme + all behaviours (vanilla, zero deps)
- `assets/` — fonts/bg/kufi/kalima/logo as data-URI css (build injects them)
- `_INVENTORY.md` — full feature log & conventions · `GITHUB_FINDS.md` — mined repos

## Hard rules
- English only inside app · zero external dependencies · offline single file < 4 MB
- display numbering = NCERT key − 1 (home shows 10 chapters)
- servers always `--bind 0.0.0.0` · localStorage keys `rbse11phys_*_v1`
- never renumber qids; PYQ bank only genuine RBSE questions

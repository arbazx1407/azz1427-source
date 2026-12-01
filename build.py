# -*- coding: utf-8 -*-
"""RBSE Class 11 Physics — HALF-YEARLY 2026-27 deck (build script).

Syllabus (student's notebook, 29/11/2026): Units & Measurement, Motion in a Straight
Line, Motion in a Plane, Laws of Motion, Work Energy & Power, System of Particles &
Full HY syllabus  =  NCERT Ch 2-11 (10 chapters, school numbering 1-10).

Content per chapter:
  1. NCERT important questions (textbook exercises) — phys_ncert.py, phys_ncert2.py
  2. Previous year questions of RBSE papers     — phys_papers_a..d.py

Output: index.html · ch02..ch08.html · papers.html   (self-contained: CSS + JS inlined)
Server: python3 -m http.server 8002 --bind 0.0.0.0
"""
import os
import re

import phys_chapters as PC
import phys_papers_a as PA
import phys_papers_b as PB
import phys_papers_c as PCc
import phys_papers_d as PD
import phys_mindmaps as MM
import phys_notes as PNT
import phys_hw as PHW
import phys_deriv as PDV
import phys_ncert as PN
import phys_ncert2 as PN2
import phys_ncert3 as PN3
import phys_papers_e as PE

APP = "Azz1427"          # app name chosen by the student
HERE = os.path.dirname(os.path.abspath(__file__))
CSS = open(os.path.join(HERE, "style.css"), encoding="utf-8").read()
FONTS = open(os.path.join(HERE, "assets", "fonts.css"), encoding="utf-8").read()
BGIMG = open(os.path.join(HERE, "assets", "bg.css"), encoding="utf-8").read()
LOGO = open(os.path.join(HERE, "assets", "logo.css"), encoding="utf-8").read()
KAL = open(os.path.join(HERE, "assets", "kalima.css"), encoding="utf-8").read()
KUF = open(os.path.join(HERE, "assets", "kufi.css"), encoding="utf-8").read()
CSS = CSS.replace("/*__FONTS__*/", FONTS).replace("/*__BG__*/", BGIMG).replace("/*__LOGO__*/", LOGO).replace("/*__KALIMA__*/", KAL).replace("/*__KUFI__*/", KUF)
JS = open(os.path.join(HERE, "app.js"), encoding="utf-8").read()

ALL_PAPERS = {}
for mod in (PA.PAPERS_A, PB.PAPERS_B, PCc.PAPERS_C, PD.PAPERS_D):
    ALL_PAPERS.update(mod)
for _k, _qs in PE.PAPERS_E.items():
    if _k in ALL_PAPERS:
        ALL_PAPERS[_k]["qs"].extend(_qs)
import phys_papers_f as PF
for _k, _qs in PF.PAPERS_F.items():
    if _k in ALL_PAPERS:
        ALL_PAPERS[_k]["qs"].extend(_qs)
PAPER_ORDER = ["HY22", "HY23", "AN23A", "AN23B", "HY24A", "HY24B", "HY24C", "HY24D", "AN24"]
PAPER_ORDER = [k for k in PAPER_ORDER if k in ALL_PAPERS] + [k for k in ALL_PAPERS if k not in PAPER_ORDER]

NCERT = dict(PN.NCERT_IMP)
NCERT.update(PN2.NCERT_IMP2)
NCERT.update(PN3.NCERT_IMP3)

CHLIST = PC.ALL_CHAPTERS          # [2..8]


def chapter_qs(n):
    """PYQ of chapter n across every paper, in paper order."""
    out = []
    for pk in PAPER_ORDER:
        for q in ALL_PAPERS[pk]["qs"]:
            if q["ch"] == n:
                out.append((pk, q))
    return out


def ncert_qs(n):
    """NCERT textbook important questions of chapter n."""
    return [("NC", q) for q in NCERT.get(n, [])]


def _grp(t):
    return "obj" if t in ("MCQ", "FILL", "TF") else ("short" if t in ("VSA", "SA") else "long")


GROUPS = [("obj", "Objective drill \u2014 MCQ, fill-ups, true/false (1 mark)"),
          ("short", "Short answer \u2014 1 to 3 marks"),
          ("long", "Long & essay \u2014 4 to 5 marks")]

TN = {"MCQ": "MCQ", "FILL": "Fill-up", "TF": "True/False", "VSA": "Very short",
      "SA": "Short", "LA": "Long", "ESSAY": "Essay"}


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def _txt(q):
    t = re.sub(r"<[^>]+>", " ", q["q"]) + " " + q.get("o", "")
    return re.sub(r"\s+", " ", t).strip().lower()


def qcard(pk, q, n, idx, src="pyq"):
    t = q["t"]
    g = _grp(t)
    ncert = src == "ncert"
    head = ['<div class="qcard rv%s" data-t="%s" data-g="%s" data-src="%s" data-txt="%s"'
            % (" nc" if ncert else "", t, g, src, esc(_txt(q)))]
    if t == "MCQ":
        key = q["a"].split("<b>(")[1][0].lower() if "<b>(" in q["a"] else "a"
        head.append(' data-key="%s"' % key)
    head.append('>')
    qid = "c%d-%s-%d" % (n, "NC" if ncert else pk, q["no"])
    tag0 = '<span class="tag nc">NCERT exercise</span>' if ncert else \
           '<span class="tag yr">%s</span>' % esc(ALL_PAPERS[pk]["label"])
    foot = ('NCERT Class 11 \u00b7 Ch %d \u00b7 textbook question %d' % (n, q["no"])) if ncert else \
           ('%s \u00b7 %s' % (esc(ALL_PAPERS[pk]["kind"]), ALL_PAPERS[pk]["year"]))
    h = ['<div class="qh"><span class="no">Q%d</span>' % idx,
         tag0,
         '<span class="tag">%s</span>' % TN[t],
         '<span class="tag mk">%d mark%s</span>' % (q["m"], "" if q["m"] == 1 else "s"),
         '</div>']
    b = ['<div class="qb"><p class="q">%s</p>' % q["q"]]
    if q.get("o"):
        b.append('<ul class="opts">')
        for i, op in enumerate(q["o"].split("|")):
            b.append('<li><b>(%s)</b><span>%s</span></li>' % ("abcd"[i], op))
        b.append('</ul>')
        b.append('<p class="hintline">Tap an option to check it \u2014 a wrong pick flashes red and the right one lights up.</p>')
    b.append('<div class="ans"><span class="lbl">\u2714 Model answer</span>%s</div>' % q["a"])
    b.append('<div class="qfoot"><button type="button" class="btn" data-qid="%s">Mark mastered</button>'
             '<span class="count">%s</span></div>' % (qid, esc(foot)))
    b.append('</div>')
    return "".join(head) + "".join(h) + "".join(b) + '</div>'


# ---------------------------------------------------------------- nav v2
def topbar(active):
    ch_on = isinstance(active, int)
    seg = ['<span class="segpill" id="segpill"></span>',
           '<a class="seg-a%s" href="index.html" data-v="index" data-seg="home">Home</a>'
           % (' on' if active == "home" else ''),
           '<button class="seg-a%s" id="chbtn" data-seg="ch" type="button">Chapters '
           '<b class="cnt">%d</b><i class="car"></i></button>'
           % (' on' if ch_on else '', len(CHLIST)),
           '<a class="seg-a%s" href="papers.html" data-v="papers" data-seg="papers">Papers</a>'
           % (' on' if active == "papers" else '')]
    rows = ['<a class="chrow mobonly" href="index.html" data-v="index"><span class="cn">\u2302</span>'
            '<span class="ct">Home<b>stats &amp; overview</b></span></a>']
    for n in CHLIST:
        tt, unit, _sc, _hint, acc = PC.CHAPTERS[n]
        tot = len(chapter_qs(n)) + len(ncert_qs(n))
        rows.append('<a class="chrow%s" href="ch%02d.html" data-v="ch%02d">'
                    '<span class="cn" style="--c:%s">%02d</span>'
                    '<span class="ct">%s<b>Unit %d \u00b7 NCERT Ch %d \u00b7 %d questions</b></span>'
                    '<span class="cp" data-cpct="c%d-" data-ctot="%d">0%%</span></a>'
                    % (' on' if active == n else '', n, n, acc, n - 1, esc(tt), unit, n, tot, n, tot))
    rows.append('<a class="chrow%s mobonly" href="papers.html" data-v="papers"><span class="cn">\u25a4</span>'
                '<span class="ct">Papers<b>all %d RBSE papers in order</b></span></a>'
                % (' on' if active == "papers" else '', len(ALL_PAPERS)))
    return ('<header class="top"><div class="topin">'
            '<a class="logo" href="index.html"><span class="mark" aria-hidden="true"></span>'
            '%s <span>Physics \u00b7 HY 26-27</span></a>'
            '<div class="kalima" aria-hidden="true"><div class="ktrack"><i></i><i></i><i></i><i></i></div></div>'
            '<nav class="seg" id="seg">%s</nav>'
            '<div class="tools">'
            '<button class="tbtn" id="palbtn" type="button" title="Jump anywhere (Ctrl+K)">'
            '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            'stroke-width="2.4" stroke-linecap="round"><circle cx="11" cy="11" r="7"/>'
            '<path d="m20 20-3.5-3.5"/></svg><kbd>Ctrl K</kbd></button>'
            '<button id="drill" class="foc" type="button" title="Flashcard drill \u2014 flip-card revision of this page">\u26a1 Drill</button>'
            '<button id="exambtn" class="foc" type="button" title="Mock test \u2014 timed 20-question exam simulator">\U0001f4dd Test</button>'
            '<button id="foc" class="foc" type="button" title="Focus timer \u2014 25 min sprint, 5 min break">'
            '\u25b6 25:00</button>'
            '<button id="noisebtn" class="foc" type="button" title="Ambient focus noise \u2014 soft brown noise, zero files">\U0001f3a7</button>'
            '<button id="padbtn" class="foc" type="button" title="Rough pad \u2014 scratch working for numericals">\u270d Pad</button>'
            '<button class="tbtn mob" id="sheetbtn" type="button" aria-label="Menu">'
            '<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            'stroke-width="2.4" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>'
            '</div></div>'
            '<div class="chdrop" id="chdrop">%s</div></header>' % (APP, "".join(seg), "".join(rows)))


def palette():
    return ('<div class="palwrap" id="pal" hidden><div class="pal">'
            '<input id="palin" placeholder="Jump to a chapter, paper or action\u2026" '
            'autocomplete="off" spellcheck="false">'
            '<button type="button" id="palmic" title="Voice search" '
            'aria-label="Voice search">\U0001f3a4</button>'
            '<div id="palres"></div>'
            '<div class="palhint"><kbd>\u2191\u2193</kbd> navigate \u00b7 <kbd>\u21b5</kbd> open \u00b7 '
            '<kbd>esc</kbd> close</div></div></div>')


# ---------------------------------------------------------------- page shell
def page(fname, title, body, active, shell=True):
    title = "%s \u00b7 %s" % (APP, title)
    top = topbar(active)
    html = ('<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width,initial-scale=1">\n'
            '<title>%s</title>\n<style>%s</style></head>\n<body>\n'
            '<div class="bgfix"></div><canvas id="stars"></canvas><div class="gridfloor"></div>'
            '<div class="spot"></div><div class="progwrap"><i></i></div>\n%s\n'
            '<div class="wrap">%s\n<footer><span class="footmark"></span><b>%s</b> \u00b7 RBSE Class 11 Physics \u2014 Half-Yearly 2026-27 mission deck '
            '\u00b7 NCERT textbook exercises + %d scanned RBSE papers (OCR \u2192 English)<br>'
            'Syllabus = Units &amp; Measurement \u2192 Thermal Properties of Matter (NCERT Ch 2\u201311) \u00b7 every model answer '
            'follows NCERT \u2014 cross-check once with your textbook.'
            '<span class="fb">Progress lives in this browser only (offline). Press / to search, Esc to clear.</span>'
            '</footer>\n</div>\n'
            '<button id="totop" title="Back to top"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" '
            'stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M12 19V5M5 12l7-7 7 7"/></svg></button>\n%s\n'
            '<script>%s</script>\n</body></html>' % (title, CSS, top, body, APP, len(ALL_PAPERS), palette(), JS))
    if not shell:
        return body
    open(os.path.join(HERE, fname), "w", encoding="utf-8").write(html)
    return len(html)


ORBIT = ('<div class="orbit"><svg viewBox="0 0 250 250">'
         '<defs><radialGradient id="ng"><stop offset="0" stop-color="#7df3ff"/><stop offset="1" stop-color="#22d3ee" stop-opacity="0"/></radialGradient></defs>'
         '<circle cx="125" cy="125" r="16" fill="url(#ng)"/><circle cx="125" cy="125" r="6" fill="#eafcff"/>'
         '<g class="o1"><ellipse cx="125" cy="125" rx="105" ry="38" fill="none" stroke="rgba(125,243,255,.55)" stroke-width="1.2"/>'
         '<circle cx="230" cy="125" r="4.4" fill="#7df3ff"/></g>'
         '<g class="o2"><ellipse cx="125" cy="125" rx="88" ry="88" fill="none" stroke="rgba(167,139,250,.42)" stroke-width="1.1" '
         'transform="rotate(60 125 125)"/><circle cx="125" cy="37" r="3.6" fill="#c4b5fd" transform="rotate(60 125 125)"/></g>'
         '<g class="o3"><ellipse cx="125" cy="125" rx="70" ry="70" fill="none" stroke="rgba(244,114,182,.38)" stroke-width="1" '
         'transform="rotate(120 125 125)"/><circle cx="195" cy="125" r="3" fill="#f9a8d4" transform="rotate(120 125 125)"/></g>'
         '</svg></div>')


def ring(prefix, tot, main=False):
    """Progress ring. app.js fills it from the mastered-question keys starting with
    `prefix` (qids are c<chapter>-<paper|NC>-<no>); the main ring on the home page
    sums every ring present on the page."""
    rr = 26 if main else 15
    d = rr * 2 + 8
    attrs = ' data-mainring' if main else ' data-ring="%s" data-total="%d"' % (prefix, tot)
    return ('<div class="ring"%s><svg width="%d" height="%d" viewBox="0 0 %d %d">'
            '<circle class="bgc" cx="%d" cy="%d" r="%d" fill="none" stroke-width="3"/>'
            '<circle class="fgc" cx="%d" cy="%d" r="%d" fill="none" stroke-width="3"/></svg><b></b></div>'
            % (attrs, d, d, d, d, rr + 4, rr + 4, rr, rr + 4, rr + 4, rr))


# ---------------------------------------------------------------- index
def build_index(shell=True):
    pq = [chapter_qs(n) for n in CHLIST]
    nq = [ncert_qs(n) for n in CHLIST]
    tot_pyq = sum(len(x) for x in pq)
    tot_nc = sum(len(x) for x in nq)
    tot_q = tot_pyq + tot_nc
    tot_mcq = sum(1 for lst in pq + nq for _p, q in lst if q["t"] == "MCQ")
    tot_mk = sum(q["m"] for lst in pq + nq for _p, q in lst)
    b = ['<div class="hero rv"><span class="kufi" aria-hidden="true"></span>%s'
         '<div class="brandrow"><span class="heromark"></span><span class="brandword">%s</span></div>'
         '<span class="eyebrow"><span class="led"></span>%s \u00b7 RBSE \u00b7 BSER Ajmer \u00b7 Class 11 \u00b7 English medium</span>'
         '<h1 class="big"><em>Physics</em> Half-Yearly<br>Mission Deck \u00b7 2026-27</h1>'
         '<p class="lede">Your syllabus, nothing extra: <b>Units &amp; Measurement \u2192 Thermal Properties of Matter</b> '
         '(Chapters 1\u201310 \u00b7 NCERT Ch 2\u201311). Two question sets per chapter \u2014 the <b>NCERT textbook '
         'exercises</b> that the board picks from, and the <b>previous year questions</b> read out of the '
         'scanned RBSE papers you uploaded. Everything in English, every one with a full model answer.</p>'
         '<div class="chips"><span class="chip cy">10 chapters</span><span class="chip">%d questions</span>'
         '<span class="chip hot">%d NCERT</span><span class="chip">%d PYQ</span>'
         '<span class="chip">%d MCQs</span><span class="chip">%d marks of practice</span>'
         '<span class="chip">%d real papers</span></div>'
         '<div style="display:flex;align-items:center;gap:12px;margin-top:16px">'
         '%s<span class="count" style="font-size:12.4px">mastered <b data-mastered-count>0 / %d</b></span></div>'
         '</div>' % (ORBIT, APP, APP, tot_q, tot_nc, tot_pyq, tot_mcq, tot_mk, len(ALL_PAPERS),
                     ring("", 0, True), tot_q)]
    b.append('<div id="revbox" class="revbox rv"></div>')
    b.append('<div id="misbox" class="revbox mis rv" hidden></div>')
    b.append('<div id="gamewrap" class="gamewrap rv"></div>')
    b.append('<div class="awesome rv"><span class="awt">awesome list</span>'
             '<span class="aws">curated one-tap shortcuts to everything this deck does</span>'
             '<div class="awchips">'
             '<button type="button" class="awchip" data-act="drill">\u26a1 Flashcard drill</button>'
             '<button type="button" class="awchip" data-act="test">\U0001f4dd Mock test</button>'
             '<button type="button" class="awchip" data-act="sheet">\U0001f4cb Formula sheet</button>'
             '<button type="button" class="awchip" data-act="mis">\u274c Mistake book</button>'
             '<button type="button" class="awchip" data-act="share">\u2934 Share progress</button>'
             '<button type="button" class="awchip" data-act="heat">\U0001f525 Streak &amp; heatmap</button>'
             '<button type="button" class="awchip" data-act="foc">\u23f1 Focus timer</button>'
             '</div></div>')

    b.append('<div class="deck">'
             '<div class="stat rv" style="--acc:#22d3ee"><div class="k">Chapters</div><div class="v" data-count="%d">0</div>'
             '<small>school Ch 1\u201310 \u00b7 NCERT 2\u201311</small></div>'
             '<div class="stat rv" style="--acc:#f472b6"><div class="k">NCERT imp.</div><div class="v" data-count="%d">0</div>'
             '<small>textbook exercises</small></div>'
             '<div class="stat rv" style="--acc:#a78bfa"><div class="k">PYQ</div><div class="v" data-count="%d">0</div>'
             '<small>from %d papers</small></div>'
             '<div class="stat rv" style="--acc:#a3e635"><div class="k">MCQ drill</div><div class="v" data-count="%d">0</div>'
             '<small>tap to self-check</small></div>'
             '<div class="stat rv" style="--acc:#fbbf24"><div class="k">Practice marks</div><div class="v" data-count="%d">0</div>'
             '<small>%d questions total</small></div>'
             '</div>' % (len(CHLIST), tot_nc, tot_pyq, len(ALL_PAPERS), tot_mcq, tot_mk, tot_q))

    b.append('<div class="sech rv"><span class="no">01</span><h2>Chapters \u2014 open one and drill it</h2>'
             '<p>Syllabus order. Each chapter holds the NCERT important questions first, then the previous '
             'year questions. The ring on each card is your mastered-question progress.</p></div>'
             '<div class="rule"></div><div class="chgrid">')
    for i, n in enumerate(CHLIST):
        qs, nc = pq[i], nq[i]
        tt, unit, _sc, hint, acc = PC.CHAPTERS[n]
        nmcq = sum(1 for _p, q in qs + nc if q["t"] == "MCQ")
        mk = sum(q["m"] for _p, q in qs + nc)
        b.append('<a class="chcard %s rv" data-tilt data-ringed href="ch%02d.html">'
                 '<div class="top-row"><span class="chno">%02d</span>'
                 '<span class="unit">NCERT Ch %d \u00b7 %s</span>%s</div>'
                 '<h3>%s</h3><p class="hint">%s</p>'
                 '<div class="metrics"><span class="mchip q">%d Q</span>'
                 '<span class="mchip mm">mind map</span>'
                 '<span class="mchip nc">%d NCERT</span><span class="mchip">%d PYQ</span>'
                 '<span class="mchip">%d MCQ</span><span class="mchip">%d marks</span>'
                 '<span class="go">open \u2192</span></div></a>'
                 % (acc, n, n - 1, n, PC.UNITS[unit], ring("c%d-" % n, len(qs) + len(nc)), esc(tt), esc(hint),
                    len(qs) + len(nc), len(nc), len(qs), nmcq, mk))
    b.append('</div>')

    b.append('<div class="sech rv"><span class="no">02</span><h2>Where the questions come from</h2>'
             '<p>NCERT Class 11 exercises (the board sets most of the paper straight from these) plus nine '
             'scanned RBSE papers from 2022\u20132025, OCR-ed and translated. Annual papers contribute only '
             'the chapters that are in your half-yearly syllabus.</p></div><div class="rule"></div>'
             '<div class="tw rv"><table><thead><tr><th>Paper</th><th>Kind</th><th class="c">Year</th>'
             '<th class="c">Q in syllabus</th><th class="c">Marks</th></tr></thead><tbody>')
    for pk in PAPER_ORDER:
        p = ALL_PAPERS[pk]
        qs = [q for q in p["qs"] if q["ch"] in CHLIST]
        b.append('<tr><td><b>%s</b></td><td>%s</td><td class="c">%d</td><td class="c">%d</td>'
                 '<td class="c">%d</td></tr>' % (esc(p["label"]), esc(p["kind"]), p["year"], len(qs),
                                                 sum(q["m"] for q in qs)))
    b.append('<tr><td><b>NCERT Class 11 textbook</b></td><td>Important exercises</td><td class="c">\u2014</td>'
             '<td class="c">%d</td><td class="c">%d</td></tr></tbody></table></div>'
             % (tot_nc, sum(q["m"] for lst in nq for _p, q in lst)))

    b.append('<div class="sech rv"><span class="no">03</span><h2>How to run this deck</h2>'
             '<p>Three passes are enough for a half-yearly.</p></div><div class="rule"></div>'
             '<div class="ctas">'
             '<a class="cta rv" href="papers.html"><span class="k">Pass 0</span><h3>Papers view</h3>'
             '<p>Solve a whole paper in one sitting, question by question, with answers.</p></a>'
             '<div class="cta rv"><span class="k">Pass 1</span><h3>NCERT + MCQ drill</h3>'
             '<p>On a chapter page press the <b>NCERT</b> pill for the textbook questions, or <b>MCQ</b> and '
             'tap options \u2014 wrong picks flash red, the right one glows green.</p></div>'
             '<div class="cta rv"><span class="k">Pass 2</span><h3>Self-test mode</h3>'
             '<p>Hit <b>Self-test</b> to hide every model answer, write yours, then reveal and compare.</p></div>'
             '</div>')
    b.append('<div class="note cy rv"><span class="t">Syllabus lock</span>Only the ten chapters of your '
             'extended syllabus (Units &amp; Measurement \u2192 Thermal Properties of Matter, school Ch 1\u201310, '
             'NCERT Ch 2\u201311) are in this deck \u2014 every one with its PYQ set, NCERT set and mind map.</div>')
    b.append('<div class="note lm rv"><span class="t">NCERT first</span>The board paper is built largely out of '
             'the NCERT exercise questions, so the NCERT set is placed at the top of every chapter page. Do those '
             'first, then run the PYQ to see how the same ideas were actually asked in previous years.</div>')
    return page("index.html", "Physics Class 11 \u00b7 Half-Yearly 2026-27 Mission Deck \u00b7 RBSE", "".join(b), "home", shell)


def render_notes(n, acc):
    tops = PNT.NOTES.get(n)
    hw = PHW.HW.get(n)
    if not tops and not hw:
        return ""
    out = ['<div class="sech rv"><span class="no">\u270e</span>'
           '<h2>Revision notes \u2014 topic by topic</h2>'
           '<p>Rewritten from your class lectures into one study sheet. Formula boxes are the '
           'must-remember lines; everything else is exam-language.</p></div><div class="rule"></div>'
           '<div class="ntools"><input class="nfilter" type="search" '
           'placeholder="Filter topics in this chapter\u2026" aria-label="Filter topics">'
           '<span class="nfcnt"></span>'
           '<button type="button" class="rcbtn">recall mode</button></div>'
           '<div class="notes">']
    for i, tp in enumerate(tops or []):
        out.append('<div class="ntopic rv" style="--nacc:%s"><span class="nno">%02d</span>'
                   '<button type="button" class="nspeak" aria-label="Read this topic aloud" '
                   'title="Read aloud">\U0001f50a</button>'
                   '<h3>%s</h3>%s</div>' % (acc, i + 1, tp["t"], tp["b"]))
    for title, svg in PDV.DIAGRAMS.get(n, []):
        out.append('<div class="diagram rv" style="--nacc:%s"><span class="dtitle">%s</span>%s</div>'
                   % (acc, title, svg))
    dvs = PDV.DERIVATIONS.get(n, [])
    if dvs:
        out.append('<div class="sech rv" style="margin-top:6px"><span class="no">\u2692</span>'
                   '<h2>Build the derivation</h2><p>Tap through each step yourself &mdash; '
                   'the build-your-own-x way of learning. Reset and redo before the exam.</p></div>')
        for d in dvs:
            out.append('<div class="dcard rv" style="--nacc:%s"><div class="dchead">%s'
                       '<button type="button" class="dnext">next step \u2192</button>'
                       '<button type="button" class="dreset" hidden>reset \u21bb</button></div>'
                       '<ol class="dsteps">%s</ol></div>'
                       % (acc, d["t"], "".join("<li>%s</li>" % st for st in d["steps"])))
    out.append("</div>")
    if hw:
        out.append('<details class="hwwrap rv" id="hwnotes"><summary>'
                   '<span class="hwic">\u270d</span> Your handwritten notes '
                   '<b>%d scanned pages</b> \u2014 tap to open, tap again to zoom out</summary>'
                   '<div class="hwgrid">' % len(hw))
        for i, u in enumerate(hw):
            out.append('<figure class="hwp"><img src="%s" alt="Handwritten notes page %d" '
                       'loading="lazy"><figcaption>page %d</figcaption></figure>' % (u, i + 1, i + 1))
        out.append("</div></details>")
    return "".join(out)


# ---------------------------------------------------------------- chapter
def build_chapter(n, shell=True):
    tt, unit, _sc, hint, acc = PC.CHAPTERS[n]
    qs, nc = chapter_qs(n), ncert_qs(n)
    nmcq = sum(1 for _p, q in qs + nc if q["t"] == "MCQ")
    mk = sum(q["m"] for _p, q in qs + nc)
    npap = len({pk for pk, _q in qs})
    b = ['<div class="hero %s rv"><span class="kufi" aria-hidden="true"></span>'
         '<span class="eyebrow"><span class="led"></span>%s \u00b7 Chapter %d (NCERT %d) \u00b7 %s \u00b7 %s</span>'
         '<h1 class="big">%s</h1><p class="lede">%s</p>'
         '<div class="chips"><span class="chip hot">%d NCERT imp.</span><span class="chip cy">%d PYQ</span>'
         '<span class="chip">%d MCQ</span><span class="chip">%d marks</span><span class="chip">from %d papers</span>'
         '<span class="chip">model answers inside</span></div></div>'
         % (acc, APP, n - 1, n, "Unit %d" % unit, esc(PC.UNITS[unit]), esc(tt), esc(hint),
            len(nc), len(qs), nmcq, mk, npap)]

    b.append(MM.render(n, tt, accent=acc))
    b.append(render_notes(n, acc))

    b.append('<div class="rail" id="rail"><span class="lab">Filter</span><div class="pills">'
             '<span class="pill on" data-f="all">All</span>'
             '<span class="pill" data-f="due" style="display:none">Due</span>'
             '<span class="pill" data-f="wrong" style="display:none">Mistakes</span>'
             '<span class="pill" data-f="ncert">NCERT</span>'
             '<span class="pill" data-f="mcq">MCQ</span>'
             '<span class="pill" data-f="obj">Objective</span>'
             '<span class="pill" data-f="short">Short</span>'
             '<span class="pill" data-f="long">Long</span></div>'
             '<button class="btn" id="anstog">Self-test: answers ON</button>'
             '<label class="search"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#6d7fa6" '
             'stroke-width="2.2"><circle cx="11" cy="11" r="7"/><path d="M21 21l-4.3-4.3"/></svg>'
             '<input type="search" placeholder="search this chapter\u2026"><kbd>/</kbd></label>'
             '<span class="count" id="qcount"></span></div>')

    idx = 0
    if nc:
        b.append('<div class="grpwrap"><div class="grp rv"><h3>NCERT important questions \u2014 textbook exercises</h3>'
                 '<span class="tag nc">NCERT</span><span class="tag mk">%d Q</span>'
                 '<span class="tag mk">%d marks</span><span class="bar"></span></div>'
                 % (len(nc), sum(q["m"] for _p, q in nc)))
        for _pk, q in nc:
            idx += 1
            b.append(qcard("NC", q, n, idx, "ncert"))
        b.append('</div>')

    for g, gtitle in GROUPS:
        items = [(pk, q) for pk, q in qs if _grp(q["t"]) == g]
        if not items:
            continue
        b.append('<div class="grpwrap"><div class="grp rv"><h3>Previous year \u2014 %s</h3>'
                 '<span class="tag mk">%d Q</span><span class="bar"></span></div>' % (gtitle, len(items)))
        for pk, q in items:
            idx += 1
            b.append(qcard(pk, q, n, idx))
        b.append('</div>')
    b.append('<div class="empty" id="empty" style="display:none">No question matches that filter \u2014 clear the search or pick another pill.</div>')

    pv = CHLIST
    ix = pv.index(n)
    b.append('<div class="prevnext">')
    b.append('<a href="ch%02d.html"><span class="d">\u2190 Previous</span><b>Ch %d \u00b7 %s</b></a>'
             % (pv[ix - 1], pv[ix - 1] - 1, esc(PC.CHAPTERS[pv[ix - 1]][0])) if ix else
             '<a href="index.html"><span class="d">\u2190 Back</span><b>Mission deck home</b></a>')
    b.append('<a href="ch%02d.html"><span class="d">Next \u2192</span><b>Ch %d \u00b7 %s</b></a>'
             % (pv[ix + 1], pv[ix + 1] - 1, esc(PC.CHAPTERS[pv[ix + 1]][0])) if ix + 1 < len(pv) else
             '<a href="papers.html"><span class="d">Next \u2192</span><b>All papers</b></a>')
    b.append('</div>')
    return page("ch%02d.html" % n, "Ch %d \u00b7 %s \u00b7 Physics HY 2026-27" % (n - 1, tt), "".join(b), n, shell)


# ---------------------------------------------------------------- papers
def build_papers(shell=True):
    b = ['<div class="hero rv">%s'
         '<span class="eyebrow"><span class="led"></span>%s \u00b7 Source material \u00b7 OCR \u2192 English</span>'
         '<h1 class="big">The <em>papers</em>, as they came</h1>'
         '<p class="lede">Every question of every uploaded paper that falls inside your half-yearly syllabus, '
         'kept in paper order with its original numbering and a model answer. Use this view when you want to '
         'solve a whole paper in one sitting. The NCERT textbook questions live on the chapter pages.</p>'
         '<div class="chips"><span class="chip cy">%d papers</span><span class="chip">2022 \u2013 2025</span>'
         '<span class="chip hot">answers verified vs NCERT</span></div></div>' % (ORBIT, APP, len(ALL_PAPERS))]
    b.append('<nav class="jump"><span class="jlab">Jump</span>%s</nav>'
             % "".join('<a href="#p-%s">%s</a>' % (pk, esc(ALL_PAPERS[pk]["label"])) for pk in PAPER_ORDER))
    for pk in PAPER_ORDER:
        p = ALL_PAPERS[pk]
        items = [(pk, q) for q in p["qs"] if q["ch"] in CHLIST]
        if not items:
            continue
        b.append('<div class="grpwrap" id="p-%s"><div class="grp rv"><h3>%s</h3>'
                 '<span class="tag yr">%s</span><span class="tag mk">%d Q \u00b7 %d marks</span>'
                 '<span class="bar"></span></div>' % (pk, esc(p["label"]), esc(p["kind"]), len(items),
                                                      sum(q["m"] for _p, q in items)))
        for i, (pk2, q) in enumerate(items, 1):
            b.append(qcard(pk2, q, q["ch"], i))
        b.append('</div>')
    b.append('<div class="note am rv"><span class="t">Note on annual papers</span>The annual / semester papers '
             'also ask elasticity, fluids, heat, thermodynamics, oscillations and waves \u2014 those questions are '
             'not shown here because they are outside your half-yearly syllabus.</div>')
    return page("papers.html", "Papers \u00b7 Physics Class 11 HY 2026-27", "".join(b), "papers", shell)




# ---------------------------------------------------------------- single file
ROUTER = '\n/* ---- single-file view router ---- */\n(function () {\n  var views = [].slice.call(document.querySelectorAll(".view"));\n  if (!views.length) return;\n  function show(name, push) {\n    var found = false;\n    views.forEach(function (v) {\n      var on = v.getAttribute("data-v") === name;\n      if (on) found = true;\n      v.classList.toggle("on", on);\n    });\n    if (!found) { name = "index";\n      views.forEach(function (v) { v.classList.toggle("on", v.getAttribute("data-v") === "index"); }); }\n    if (window.segSync) window.segSync(name);\n    if (window.menuClose) window.menuClose();\n    window.scrollTo({ top: 0 });\n    if (push !== false) { try { history.replaceState(null, "", "#" + name); } catch (e) { location.hash = name; } }\n  }\n  document.addEventListener("click", function (e) {\n    var t = e.target;\n    var a = t && t.closest ? t.closest(\'a[href$=".html"]\') : null;\n    if (!a) return;\n    e.preventDefault();\n    var nm = a.getAttribute("href").replace(/\\.html$/, "");\n    if (document.startViewTransition) document.startViewTransition(function () { show(nm); });\n    else show(nm);\n  });\n  show((location.hash || "").replace("#", "") || "index", false);\n})();\n'


def build_single():
    """One self-contained .html with every page as a switchable view —
    the file you can WhatsApp to a friend and open straight in a browser."""
    views = [("index", build_index(shell=False))]
    for n in CHLIST:
        views.append(("ch%02d" % n, build_chapter(n, shell=False)))
    views.append(("papers", build_papers(shell=False)))
    top = topbar("home")
    foot = ('<footer><b>%s</b> \u00b7 RBSE Class 11 Physics \u2014 Half-Yearly 2026-27 mission deck '
            '\u00b7 NCERT textbook exercises + %d scanned RBSE papers (OCR \u2192 English)<br>'
            'Syllabus = Units &amp; Measurement \u2192 Thermal Properties of Matter (NCERT Ch 2\u201311) \u00b7 every model answer '
            'follows NCERT \u2014 cross-check once with your textbook.'
            '<span class="fb">Progress lives in this browser only (offline). Press / to search, Esc to clear.'
            ' Single-file build \u2014 every page is one tap away in the top bar.</span>'
            '</footer>' % (APP, len(ALL_PAPERS)))
    body = '<div class="wrap">' + "".join(
        '<section class="view%s" data-v="%s">%s</section>' % (" on" if k == "index" else "", k, vb)
        for k, vb in views) + foot + '</div>'
    html = ('<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width,initial-scale=1">\n'
            '<title>%s \u00b7 Physics Class 11 \u00b7 Half-Yearly 2026-27 \u00b7 all-in-one</title>\n'
            '<style>%s</style></head>\n<body>\n'
            '<div class="bgfix"></div><canvas id="stars"></canvas><div class="gridfloor"></div>'
            '<div class="spot"></div><div class="progwrap"><i></i></div>\n%s\n%s\n'
            '<button id="totop" title="Back to top"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" '
            'stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M12 19V5M5 12l7-7 7 7"/></svg></button>\n%s\n'
            '<script>%s</script>\n<script>%s</script>\n</body></html>'
            % (APP, CSS, top, body, palette(), JS, ROUTER))
    open(os.path.join(HERE, "Azz1427-single.html"), "w", encoding="utf-8").write(html)
    return len(html)


def main():
    sizes = [build_index()]
    for n in CHLIST:
        sizes.append(build_chapter(n))
    sizes.append(build_papers())
    sizes.append(build_single())
    for f, s in zip(["index"] + ["ch%02d" % n for n in CHLIST] + ["papers", "Azz1427-single"], sizes):
        print("  %-10s %7d bytes" % (f + ".html", s))
    print("TOTAL %d bytes across %d files" % (sum(sizes), len(sizes)))
    for n in CHLIST:
        print("  ch%02d: NCERT %2d + PYQ %2d = %2d" % (n, len(ncert_qs(n)), len(chapter_qs(n)),
                                                      len(ncert_qs(n)) + len(chapter_qs(n))))


if __name__ == "__main__":
    main()

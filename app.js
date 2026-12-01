/* ============================================================================
   PHYSICS Class 11 — HUD interactions
   nature ambience (fireflies + twinkling stars) · cursor spotlight · scroll reveal · 3D tilt · filters · search
   MCQ self-check · mastered toggle + progress rings (localStorage)
   ========================================================================== */
(function () {
  "use strict";
  var KEY = "rbse11phys_mastered_v1";

  /* ---------- nature ambience: fireflies + drifting leaves ---------- */
  function stars() {
    var c = document.getElementById("stars");
    if (!c || !c.getContext) return;
    var ctx = c.getContext("2d"), W = 0, H = 0, F = [], L = [], dpr = Math.min(1.5, window.devicePixelRatio || 1);
    var STCOL = ["37,99,235", "14,165,233", "20,184,166"];
    var spr = document.createElement("canvas");
    spr.width = spr.height = 32;
    (function () {
      var x = spr.getContext("2d");
      var g = x.createRadialGradient(16, 16, 0, 16, 16, 16);
      g.addColorStop(0, "rgba(56,189,248,.9)");
      g.addColorStop(.35, "rgba(45,212,191,.4)");
      g.addColorStop(1, "rgba(45,212,191,0)");
      x.fillStyle = g; x.fillRect(0, 0, 32, 32);
    })();
    function resize() {
      W = c.width = Math.floor(innerWidth * dpr);
      H = c.height = Math.floor(innerHeight * dpr);
      c.style.width = innerWidth + "px"; c.style.height = innerHeight + "px";
      var nf = Math.min(34, Math.round(innerWidth / 34));
      var nl = Math.min(14, Math.round(innerWidth / 70));
      F = []; L = [];
      for (var i = 0; i < nf; i++) F.push({ x: Math.random() * W, y: Math.random() * H, z: Math.random() * .7 + .3,
        p: Math.random() * 6.283, dx: (Math.random() - .5) * .35 * dpr, dy: (Math.random() - .5) * .22 * dpr,
        s: (Math.random() * 10 + 8) * dpr });
      for (var j = 0; j < nl; j++) L.push({ x: Math.random() * W, y: Math.random() * H, a: Math.random() * 6.283,
        va: (Math.random() - .5) * .03, s: (Math.random() * 4.5 + 3.5) * dpr,
        col: STCOL[(Math.random() * 3) | 0], tw: Math.random() * 6.283 });
    }
    var raf = 0;
    function frame() {
      raf = 0;
      ctx.clearRect(0, 0, W, H);
      var i, f, l;
      for (i = 0; i < F.length; i++) {
        f = F[i];
        f.p += .016 + f.z * .012;
        f.x += f.dx + Math.sin(f.p * .7) * .22 * dpr;
        f.y += f.dy + Math.cos(f.p * .5) * .16 * dpr;
        if (f.x < -20) f.x = W + 20; if (f.x > W + 20) f.x = -20;
        if (f.y < -20) f.y = H + 20; if (f.y > H + 20) f.y = -20;
        var tw = Math.max(0, Math.sin(f.p));
        ctx.globalAlpha = .1 + .55 * tw * tw * f.z;
        ctx.drawImage(spr, f.x - f.s / 2, f.y - f.s / 2, f.s, f.s);
      }
      ctx.globalAlpha = 1;
      ctx.lineWidth = 1.1 * dpr;
      for (i = 0; i < L.length; i++) {
        l = L[i];
        l.tw += .03; l.a += l.va;
        var k = .5 + .5 * Math.sin(l.tw);
        ctx.strokeStyle = "rgba(" + l.col + "," + (.2 + .55 * k).toFixed(2) + ")";
        var r = l.s * (.6 + .4 * k);
        ctx.beginPath();
        ctx.moveTo(l.x - r, l.y); ctx.lineTo(l.x + r, l.y);
        ctx.moveTo(l.x, l.y - r); ctx.lineTo(l.x, l.y + r);
        ctx.stroke();
      }
      if (!document.hidden) raf = requestAnimationFrame(frame);
    }
    document.addEventListener("visibilitychange", function () {
      if (!document.hidden && !raf) raf = requestAnimationFrame(frame);
    });
    addEventListener("resize", resize);
    resize();
    raf = requestAnimationFrame(frame);
  }

  /* ---------- cursor spotlight ---------- */
  function spotlight() {
    var sp = document.querySelector(".spot"), raf = null, x = 50, y = 20;
    if (!sp) return;
    addEventListener("pointermove", function (e) {
      x = (e.clientX / innerWidth) * 100; y = (e.clientY / innerHeight) * 100;
      if (!raf) raf = requestAnimationFrame(function () {
        sp.style.setProperty("--mx", x + "%"); sp.style.setProperty("--my", y + "%"); raf = null;
      });
    }, { passive: true });
  }

  /* ---------- scroll reveal ---------- */
  function reveal() {
    var els = document.querySelectorAll(".rv");
    if (!("IntersectionObserver" in window)) {
      for (var i = 0; i < els.length; i++) els[i].classList.add("in");
      return;
    }
    var io = new IntersectionObserver(function (en) {
      en.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.06 });
    for (var j = 0; j < els.length; j++) io.observe(els[j]);
  }

  /* ---------- 3D tilt ---------- */
  function tilt() {
    if (matchMedia("(hover:none)").matches) return;
    var cards = document.querySelectorAll("[data-tilt]");
    for (var i = 0; i < cards.length; i++) {
      (function (el) {
        el.addEventListener("pointermove", function (e) {
          var r = el.getBoundingClientRect();
          var px = (e.clientX - r.left) / r.width - 0.5, py = (e.clientY - r.top) / r.height - 0.5;
          el.style.transform = "perspective(900px) rotateX(" + (-py * 5.2).toFixed(2) + "deg) rotateY("
            + (px * 6.4).toFixed(2) + "deg) translateY(-3px)";
        });
        el.addEventListener("pointerleave", function () { el.style.transform = ""; });
      })(cards[i]);
    }
  }

  /* ---------- count-up numbers ---------- */
  /* ---------- awesome-list chips ---------- */
  function awchips() {
    document.addEventListener("click", function (e) {
      var c = e.target.closest ? e.target.closest(".awchip") : null;
      if (!c) return;
      var act = c.getAttribute("data-act");
      function hit(id) { var x = document.getElementById(id); if (x) { x.click(); return true; } return false; }
      function go(sel) {
        var x = document.querySelector(sel);
        if (x) { x.scrollIntoView({ behavior: "smooth", block: "center" }); return true; }
        return false;
      }
      if (act === "drill") hit("drill");
      else if (act === "test") hit("exambtn");
      else if (act === "sheet") { if (window.__sheetOpen) window.__sheetOpen(); }
      else if (act === "foc") hit("foc");
      else if (act === "share") { if (!hit("gshare")) toast("Share lives in the heatmap card below"); }
      else if (act === "heat") go("#gamewrap");
      else if (act === "mis") {
        var mb = document.getElementById("misbox");
        if (mb && !mb.hidden) go("#misbox");
        else toast("Mistake book is empty \u2014 wrong answers land there automatically");
      }
    });
  }

  /* ---------- formula sheet (cheatsheet pattern: one printable page) ---------- */
  function sheet() {
    var wrap = null;
    function build() {
      var views = [].slice.call(document.querySelectorAll(".view"));
      var html = "";
      views.forEach(function (v) {
        var name = v.getAttribute("data-v") || "";
        if (name.indexOf("ch") !== 0) return;
        var tops = [].slice.call(v.querySelectorAll(".ntopic"));
        if (!tops.length) return;
        var h1 = v.querySelector("h1");
        html += '<div class="shch"><h3>' + (h1 ? h1.textContent : name) + "</h3>";
        tops.forEach(function (t) {
          var fs = [].slice.call(t.querySelectorAll(".nform"));
          if (!fs.length) return;
          var th = t.querySelector("h3");
          html += "<h4>" + (th ? th.textContent : "") + "</h4><ul>";
          fs.forEach(function (f) { html += "<li>" + f.innerHTML + "</li>"; });
          html += "</ul>";
        });
        html += "</div>";
      });
      return html || '<p>no formula boxes found on this page</p>';
    }
    function openS() {
      if (!wrap) {
        wrap = document.createElement("div");
        wrap.className = "sheetwrap"; wrap.id = "sheetw";
        wrap.innerHTML = '<div class="sheetbox"><div class="shtop"><b>Formula sheet</b>' +
          '<span class="shsub">every must-remember box \u00b7 one printable page</span>' +
          '<button type="button" class="shprint">print / pdf</button>' +
          '<button type="button" class="shx" aria-label="Close sheet">\u2715</button></div>' +
          '<div class="shbody"></div></div>';
        document.body.appendChild(wrap);
        wrap.addEventListener("click", function (e) {
          if (e.target === wrap || (e.target.closest && e.target.closest(".shx"))) {
            wrap.hidden = true; document.body.classList.remove("sheetopen");
          } else if (e.target.closest && e.target.closest(".shprint")) { window.print(); }
        });
      }
      wrap.querySelector(".shbody").innerHTML = build();
      wrap.hidden = false;
      document.body.classList.add("sheetopen");
    }
    window.__sheetOpen = openS;
  }

  /* ---------- recall mode: blur formula boxes, tap to peek (cloze pattern) ---------- */
  function recall() {
    document.addEventListener("click", function (e) {
      var b = e.target.closest ? e.target.closest(".rcbtn") : null;
      if (b) {
        var on = document.body.classList.toggle("recall");
        b.textContent = on ? "recall ON \u2014 tap a box to peek" : "recall mode";
        b.classList.toggle("on", on);
        if (!on) [].slice.call(document.querySelectorAll(".nform.peek")).forEach(function (f) { f.classList.remove("peek"); });
        return;
      }
      if (document.body.classList.contains("recall")) {
        var f = e.target.closest ? e.target.closest(".nform") : null;
        if (f) f.classList.toggle("peek");
      }
    });
  }

  /* ---------- in-notes topic filter (docs-search pattern) ---------- */
  function nfilter() {
    document.addEventListener("input", function (e) {
      var inp = e.target.closest ? e.target.closest(".nfilter") : null;
      if (!inp) return;
      var sec = inp.closest(".sech");
      var notesEl = sec ? sec.nextElementSibling : null;
      if (!notesEl || !notesEl.classList.contains("notes")) {
        var tools = inp.closest(".ntools");
        notesEl = tools ? tools.nextElementSibling : null;
      }
      if (!notesEl) return;
      var q = inp.value.trim().toLowerCase();
      var tops = [].slice.call(notesEl.querySelectorAll(".ntopic"));
      var shown = 0;
      tops.forEach(function (t) {
        var hit = !q || t.textContent.toLowerCase().indexOf(q) >= 0;
        t.classList.toggle("hid", !hit);
        if (hit) shown++;
      });
      var cnt = inp.closest(".ntools") ? inp.closest(".ntools").querySelector(".nfcnt") : null;
      if (cnt) cnt.textContent = q ? shown + " / " + tops.length + " topics" : "";
    });
  }

  /* ---------- mind-map branch folding (markmap pattern) ---------- */
  function mmfold() {
    document.addEventListener("click", function (e) {
      var nd = e.target.closest ? e.target.closest(".ednode") : null;
      if (!nd) return;
      var li = nd.closest(".edbr");
      if (li) li.classList.toggle("folded");
    });
  }

  /* ---------- rough pad: scratch canvas for numericals (sketchpad pattern) ---------- */
  function pad() {
    var btn = document.getElementById("padbtn");
    if (!btn) return;
    var wrap = null;
    function make() {
      wrap = document.createElement("div");
      wrap.className = "padwrap"; wrap.hidden = true;
      wrap.innerHTML = '<div class="padbox"><div class="padtop"><b>Rough pad</b>' +
        '<button type="button" class="pd pen on">pen</button>' +
        '<button type="button" class="pd era">erase</button>' +
        '<button type="button" class="pd clr">clear</button>' +
        '<button type="button" class="pd sav">save png</button>' +
        '<button type="button" class="pd px" aria-label="Close pad">\u2715</button></div>' +
        '<canvas id="padcv"></canvas></div>';
      document.body.appendChild(wrap);
      var cv = wrap.querySelector("canvas"), ctx = null, draw = false, erase = false, lx = 0, ly = 0;
      function size() {
        var r = cv.getBoundingClientRect();
        var old = null;
        if (ctx) { try { old = cv.toDataURL(); } catch (e) {} }
        cv.width = Math.max(200, Math.floor(r.width));
        cv.height = Math.max(140, Math.floor(r.height));
        ctx = cv.getContext("2d");
        ctx.fillStyle = "#fdfefe"; ctx.fillRect(0, 0, cv.width, cv.height);
        ctx.lineCap = "round"; ctx.lineJoin = "round";
        if (old) { var im = new Image(); im.onload = function () { ctx.drawImage(im, 0, 0); }; im.src = old; }
      }
      function pos(e) { var r = cv.getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top]; }
      cv.addEventListener("pointerdown", function (e) {
        e.preventDefault(); draw = true; var p = pos(e); lx = p[0]; ly = p[1];
        cv.setPointerCapture && cv.setPointerCapture(e.pointerId);
      });
      cv.addEventListener("pointermove", function (e) {
        if (!draw) return;
        var p = pos(e);
        ctx.strokeStyle = erase ? "#fdfefe" : "#0a2540";
        ctx.lineWidth = erase ? 20 : 2.4;
        ctx.beginPath(); ctx.moveTo(lx, ly); ctx.lineTo(p[0], p[1]); ctx.stroke();
        lx = p[0]; ly = p[1];
      });
      ["pointerup", "pointercancel", "pointerleave"].forEach(function (ev) {
        cv.addEventListener(ev, function () { draw = false; });
      });
      wrap.addEventListener("click", function (e) {
        var b = e.target.closest ? e.target.closest(".pd") : null;
        if (!b) return;
        if (b.classList.contains("px")) { wrap.hidden = true; return; }
        if (b.classList.contains("pen")) { erase = false; }
        else if (b.classList.contains("era")) { erase = true; }
        else if (b.classList.contains("clr")) { ctx.fillStyle = "#fdfefe"; ctx.fillRect(0, 0, cv.width, cv.height); return; }
        else if (b.classList.contains("sav")) {
          var a = document.createElement("a");
          a.download = "azz1427-rough.png"; a.href = cv.toDataURL("image/png"); a.click();
          toast("Rough work saved to Downloads"); return;
        }
        wrap.querySelector(".pen").classList.toggle("on", !erase);
        wrap.querySelector(".era").classList.toggle("on", erase);
      });
      wrap.__size = size;
    }
    btn.addEventListener("click", function () {
      if (!wrap) make();
      wrap.hidden = !wrap.hidden;
      if (!wrap.hidden) setTimeout(function () { wrap.__size(); }, 30);
    });
  }

  /* ---------- ambient focus noise: brown noise via WebAudio, zero files ---------- */
  function noise() {
    var b = document.getElementById("noisebtn");
    if (!b) return;
    var actx = null, src = null;
    b.addEventListener("click", function () {
      if (src) {
        try { src.stop(); actx.close(); } catch (e) {}
        src = null; actx = null;
        b.classList.remove("on");
        toast("Ambient noise off");
        return;
      }
      try { actx = new (window.AudioContext || window.webkitAudioContext)(); } catch (e) { toast("Audio not supported here"); return; }
      var len = Math.floor(actx.sampleRate * 2), buf = actx.createBuffer(1, len, actx.sampleRate),
          d = buf.getChannelData(0), lastv = 0;
      for (var i = 0; i < len; i++) { var w = Math.random() * 2 - 1; lastv = (lastv + 0.02 * w) / 1.02; d[i] = lastv * 3.5; }
      src = actx.createBufferSource(); src.buffer = buf; src.loop = true;
      var flt = actx.createBiquadFilter(); flt.type = "lowpass"; flt.frequency.value = 620;
      var g = actx.createGain(); g.gain.value = 0.11;
      src.connect(flt); flt.connect(g); g.connect(actx.destination);
      src.start();
      b.classList.add("on");
      toast("Soft focus noise on \u2014 tap \U0001f3a7 again to stop");
    });
  }

  /* ---------- read-aloud notes (VoiceStudio pattern, built-in Web Speech) ---------- */
  function speak() {
    document.addEventListener("click", function (e) {
      var b = e.target.closest ? e.target.closest(".nspeak") : null;
      if (!b) return;
      if (!("speechSynthesis" in window)) { toast("Read-aloud needs Google TTS on this phone"); return; }
      var syn = window.speechSynthesis;
      if (b.classList.contains("on")) { syn.cancel(); b.classList.remove("on"); return; }
      var card = b.closest(".ntopic");
      if (!card) return;
      var c2 = card.cloneNode(true);
      [].slice.call(c2.querySelectorAll("button,.nno")).forEach(function (x) { x.parentNode.removeChild(x); });
      var txt = (c2.textContent || "").replace(/\s+/g, " ").trim();
      if (!txt) return;
      syn.cancel();
      [].slice.call(document.querySelectorAll(".nspeak.on")).forEach(function (x) { x.classList.remove("on"); });
      var u = new SpeechSynthesisUtterance(txt);
      u.lang = "en-IN"; u.rate = 1.02;
      var vs = syn.getVoices(), pick = null;
      for (var i = 0; i < vs.length; i++) {
        var L = vs[i].lang || "";
        if (L === "en-IN") { pick = vs[i]; break; }
        if (!pick && L.indexOf("en-GB") === 0) pick = vs[i];
        if (!pick && L.indexOf("en") === 0) pick = vs[i];
      }
      if (pick) u.voice = pick;
      u.onend = u.onerror = function () { b.classList.remove("on"); };
      b.classList.add("on");
      syn.speak(u);
    });
  }

  /* ---------- voice search in palette (OpenWhispr pattern, built-in Web Speech) ---------- */
  function mic() {
    var btn = document.getElementById("palmic"), inp = document.getElementById("palin");
    if (!btn || !inp) return;
    var SR = window.SpeechRecognition || window.webkitSpeechRecognition;
    if (!SR) { btn.hidden = true; return; }
    btn.addEventListener("click", function () {
      var r;
      try { r = new SR(); } catch (e) { return; }
      r.lang = "en-IN"; r.interimResults = false; r.maxAlternatives = 1;
      btn.classList.add("listening");
      r.onresult = function (ev) {
        inp.value = ev.results[0][0].transcript;
        inp.dispatchEvent(new Event("input"));
      };
      r.onend = r.onerror = function () { btn.classList.remove("listening"); };
      try { r.start(); } catch (e) { btn.classList.remove("listening"); }
    });
  }

  /* ---------- derivation stepper (build-your-own-x style) ---------- */
  function dsteps() {
    document.addEventListener("click", function (e) {
      var b = e.target.closest ? e.target.closest(".dnext,.dreset") : null;
      if (!b) return;
      var card = b.closest(".dcard");
      if (!card) return;
      var lis = [].slice.call(card.querySelectorAll(".dsteps li"));
      var nx = card.querySelector(".dnext"), rs = card.querySelector(".dreset");
      if (b.classList.contains("dreset")) {
        lis.forEach(function (li) { li.classList.remove("on"); });
        nx.hidden = false; rs.hidden = true;
        return;
      }
      var next = lis.filter(function (li) { return !li.classList.contains("on"); })[0];
      if (next) next.classList.add("on");
      if (!lis.some(function (li) { return !li.classList.contains("on"); })) {
        nx.hidden = true; rs.hidden = false;
      }
    });
  }

  /* ---------- handwritten notes lightbox ---------- */
  function hwzoom() {
    document.addEventListener("click", function (e) {
      var fig = e.target.closest ? e.target.closest(".hwp") : null;
      if (!fig) return;
      var img = fig.querySelector("img");
      if (!img) return;
      var z = document.createElement("div");
      z.className = "hwzoom";
      var im = document.createElement("img");
      im.src = img.src; im.alt = img.alt;
      z.appendChild(im);
      z.addEventListener("click", function () { document.body.removeChild(z); });
      document.body.appendChild(z);
    });
  }

  function counters() {
    var els = document.querySelectorAll("[data-count]");
    if (!els.length) return;
    var io = new IntersectionObserver(function (en) {
      en.forEach(function (e) {
        if (!e.isIntersecting) return;
        var el = e.target, to = parseFloat(el.getAttribute("data-count")) || 0, t0 = null;
        io.unobserve(el);
        function step(ts) {
          if (!t0) t0 = ts;
          var p = Math.min(1, (ts - t0) / 900), v = to * (1 - Math.pow(1 - p, 3));
          el.textContent = (to % 1 ? v.toFixed(1) : Math.round(v));
          if (p < 1) requestAnimationFrame(step);
        }
        requestAnimationFrame(step);
      });
    }, { threshold: 0.4 });
    for (var i = 0; i < els.length; i++) io.observe(els[i]);
  }

  /* ---------- mastered / progress (localStorage) ---------- */
  function loadDone() {
    try { return JSON.parse(localStorage.getItem(KEY) || "{}") || {}; } catch (e) { return {}; }
  }
  function saveDone(d) { try { localStorage.setItem(KEY, JSON.stringify(d)); } catch (e) {} }

  function progress() {
    var done = loadDone();
    /* per-question buttons */
    var btns = document.querySelectorAll("[data-qid]");
    function paint(btn) {
      var on = !!done[btn.getAttribute("data-qid")];
      btn.classList.toggle("on", on);
      btn.textContent = on ? "Mastered ✓" : "Mark mastered";
      var card = btn.closest(".qcard"); if (card) card.classList.toggle("mastered", on);
    }
    for (var i = 0; i < btns.length; i++) {
      (function (btn) {
        paint(btn);
        btn.addEventListener("click", function () {
          var k = btn.getAttribute("data-qid");
          if (done[k]) delete done[k]; else done[k] = 1;
          saveDone(done); bumpRev(k, !!done[k]); paint(btn); rings(); review(); cpct();
          if (done[k]) { logAct(); game(); }
          if (done[k]) celebrate(btn, k);
        });
      })(btns[i]);
    }
    rings();
  }

  function rings() {
    var done = loadDone();
    var els = document.querySelectorAll("[data-ring]");
    for (var i = 0; i < els.length; i++) {
      var el = els[i], pre = el.getAttribute("data-ring"), tot = parseInt(el.getAttribute("data-total"), 10) || 0;
      var n = 0;
      for (var k in done) if (done.hasOwnProperty(k) && k.indexOf(pre) === 0) n++;
      var C = 2 * Math.PI * 15, pct = tot ? n / tot : 0;
      var fg = el.querySelector(".fgc"), b = el.querySelector("b");
      if (fg) { fg.setAttribute("stroke-dasharray", C.toFixed(1)); fg.setAttribute("stroke-dashoffset", (C * (1 - pct)).toFixed(1)); }
      if (b) b.textContent = tot ? Math.round(pct * 100) + "%" : "—";
      var card = el.closest("[data-ringed]");
      if (card) card.setAttribute("title", n + " / " + tot + " questions mastered");
    }
    var bar = document.querySelector("[data-mainring]");
    if (bar) {
      var t = 0, got = 0;
      var subs = document.querySelectorAll("[data-ring]");
      for (var j = 0; j < subs.length; j++) {
        var pre2 = subs[j].getAttribute("data-ring"), tot2 = parseInt(subs[j].getAttribute("data-total"), 10) || 0;
        t += tot2;
        for (var k2 in done) if (done.hasOwnProperty(k2) && k2.indexOf(pre2) === 0) got++;
      }
      var el2 = bar, C2 = 2 * Math.PI * 26, p2 = t ? got / t : 0;
      var fg2 = el2.querySelector(".fgc"), b2 = el2.querySelector("b");
      if (fg2) { fg2.setAttribute("stroke-dasharray", C2.toFixed(1)); fg2.setAttribute("stroke-dashoffset", (C2 * (1 - p2)).toFixed(1)); }
      if (b2) b2.textContent = (t ? Math.round(p2 * 100) : 0) + "%";
      var cnt = document.querySelector("[data-mastered-count]");
      if (cnt) cnt.textContent = got + " / " + t;
    }
  }

  /* ---------- spaced review (Leitner / FSRS-lite) ---------- */
  var RKEY = "rbse11phys_review_v1";
  var INT = [1, 3, 7, 16, 35];
  function loadRev() { try { return JSON.parse(localStorage.getItem(RKEY) || "{}") || {}; } catch (e) { return {}; } }
  function saveRev(r) { try { localStorage.setItem(RKEY, JSON.stringify(r)); } catch (e) {} }
  function todayN() { return Math.floor(Date.now() / 86400000) - Math.floor(new Date().getTimezoneOffset() / 1440); }
  function bumpRev(k, on) {
    var r = loadRev(), t = todayN(), e = r[k];
    if (!on) { if (e) { delete r[k]; saveRev(r); } return; }
    if (!e) { r[k] = { b: 1, due: t + INT[0] }; saveRev(r); return; }
    if (e.due <= t) { e.b = Math.min(e.b + 1, 5); e.due = t + INT[e.b - 1]; r[k] = e; saveRev(r); }
  }
  function review() {
    var r = loadRev(), done = loadDone(), t = todayN(), due = {}, n = 0;
    for (var k in r) if (r.hasOwnProperty(k) && done[k] && r[k].due <= t) {
      var m = /^c(\d+)-/.exec(k);
      if (m) { due[m[1]] = (due[m[1]] || 0) + 1; n++; }
    }
    var btns = document.querySelectorAll("[data-qid]");
    for (var i = 0; i < btns.length; i++) {
      var k2 = btns[i].getAttribute("data-qid"), card = btns[i].closest(".qcard");
      if (!card) continue;
      var isDue = !!(r[k2] && done[k2] && r[k2].due <= t);
      card.classList.toggle("due", isDue);
      var bd = card.querySelector(".duebadge");
      if (isDue && !bd) card.insertAdjacentHTML("afterbegin", '<span class="duebadge">review today</span>');
      if (!isDue && bd) bd.parentNode.removeChild(bd);
    }
    var pills = document.querySelectorAll('.pill[data-f="due"]');
    for (var p = 0; p < pills.length; p++) {
      pills[p].style.display = n ? "" : "none";
      pills[p].textContent = "Due (" + n + ")";
    }
    var box = document.getElementById("revbox");
    if (box) {
      if (n) {
        var chips = "";
        Object.keys(due).sort().forEach(function (c) {
          var cc = c.length < 2 ? "0" + c : c;
          chips += '<a class="rch" href="ch' + cc + '.html">Ch ' + c + " \u00b7 " + due[c] + "</a>";
        });
        box.innerHTML = '<span class="rt"><i></i>Review due today</span><b class="rn">' + n + "</b>" +
          '<span class="rs">spaced-repetition queue \u2014 redo these, then re-mark mastered to push the next review to day 3, 7, 16, 35\u2026</span>' +
          '<div class="rchips">' + chips + "</div>";
        box.classList.add("hot");
      } else {
        var next = null;
        for (var k3 in r) if (r.hasOwnProperty(k3) && done[k3] && (next === null || r[k3].due < next)) next = r[k3].due;
        box.innerHTML = next === null
          ? '<span class="rt"><i></i>Spaced review</span><span class="rs">mark questions mastered \u2014 the app re-schedules them on day 1, 3, 7, 16, 35 so nothing fades before the exam</span>'
          : '<span class="rt"><i></i>Review queue clear</span><span class="rs">next re-revision in ' + (next - t) + " day" + ((next - t) === 1 ? "" : "s") + " \u2014 nice pacing</span>";
        box.classList.remove("hot");
      }
    }
  }

  /* ---------- focus timer 25/5 ---------- */
  function foc() {
    var b = document.getElementById("foc");
    if (!b) return;
    var st = { mode: "f", left: 1500, run: false, iv: null };
    function fmt(x) { var m = Math.floor(x / 60), q = x % 60; return (m < 10 ? "0" : "") + m + ":" + (q < 10 ? "0" : "") + q; }
    function paint() {
      b.textContent = (st.run ? "\u275a\u275a " : "\u25b6 ") + fmt(st.left) + (st.mode === "b" ? " \u2615" : "");
      b.classList.toggle("run", st.run);
      b.classList.toggle("brk", st.mode === "b");
    }
    function beep() {
      try {
        var A = new (window.AudioContext || window.webkitAudioContext)();
        [0, 0.18].forEach(function (d) {
          var o = A.createOscillator(), g = A.createGain();
          o.type = "sine"; o.frequency.value = st.mode === "f" ? 880 : 660;
          g.gain.setValueAtTime(0.0001, A.currentTime + d);
          g.gain.exponentialRampToValueAtTime(0.22, A.currentTime + d + 0.02);
          g.gain.exponentialRampToValueAtTime(0.0001, A.currentTime + d + 0.16);
          o.connect(g); g.connect(A.destination);
          o.start(A.currentTime + d); o.stop(A.currentTime + d + 0.2);
        });
      } catch (e) {}
    }
    b.addEventListener("click", function () {
      if (st.run) { clearInterval(st.iv); st.run = false; }
      else {
        st.run = true;
        st.iv = setInterval(function () {
          st.left--;
          if (st.left <= 0) {
            beep(); st.mode = st.mode === "f" ? "b" : "f"; st.left = st.mode === "f" ? 1500 : 300;
            toast(st.mode === "b" ? "Sprint complete \u2014 5 min break, stretch a little"
                                  : "Break over \u2014 next 25-min sprint ready");
          }
          paint();
        }, 1000);
      }
      paint();
    });
    paint();
  }

  /* ---------- confetti + toasts (celebration layer) ---------- */
  var CF = { c: null, x: null, ps: [], raf: 0 };
  /* ---------- flashcard drill (flip-card revision, zero deps) ---------- */
  function drill() {
    var b = document.getElementById("drill");
    if (!b) return;
    var st = { deck: [], i: 0, got: 0, again: 0, open: false, el: null };
    function cardsInView() {
      var vw = document.querySelector(".view.on") || document;
      return [].slice.call(vw.querySelectorAll(".qcard[data-t]"))
        .filter(function (c) { return c.style.display !== "none"; });
    }
    function shuffle(a) {
      for (var i = a.length - 1; i > 0; i--) {
        var j = Math.floor(Math.random() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t;
      }
      return a;
    }
    function makeCard(c) {
      var q = c.querySelector(".q"), opts = c.querySelector(".opts"), ans = c.querySelector(".ans");
      var tags = [].slice.call(c.querySelectorAll(".qh .tag")).map(function (t) {
        return '<span class="dtag">' + t.textContent + "</span>";
      }).join("");
      return {
        front: '<div class="dtags">' + tags + '</div><div class="dq">' +
               (q ? q.innerHTML : "") + "</div>" +
               (opts ? '<div class="dopts">' + opts.innerHTML + "</div>" : ""),
        back: ans ? ans.innerHTML : "<p>No model answer for this one.</p>",
        qid: (c.querySelector("[data-qid]") || {}).getAttribute ?
             c.querySelector("[data-qid]").getAttribute("data-qid") : ""
      };
    }
    function buildUI() {
      if (st.el) return st.el;
      var w = document.createElement("div");
      w.className = "drillwrap"; w.id = "drillw"; w.hidden = true;
      w.innerHTML =
        '<div class="drill" role="dialog" aria-label="Flashcard drill">' +
        '<div class="drilltop"><span id="drillct">0 / 0</span>' +
        '<button type="button" id="drillx" aria-label="Close drill">\u2715</button></div>' +
        '<div class="drillgauge"><i id="drillg"></i></div>' +
        '<div class="flipcard" id="flipcard" tabindex="0">' +
        '<div class="fc-in"><div class="fc-face fc-front" id="fcfront"></div>' +
        '<div class="fc-face fc-back" id="fcback"></div></div></div>' +
        '<div class="drillhint" id="drillhint">Tap the card to reveal the answer</div>' +
        '<div class="drillbtns">' +
        '<button type="button" class="dbtn dnext" id="drillnext" hidden>Next card</button>' +
        '<button type="button" class="dbtn dagain" id="drillagain" hidden>Still shaky \u21bb</button>' +
        '<button type="button" class="dbtn dgot" id="drillgot" hidden>Got it \u2713</button>' +
        '</div><div class="drillscore" id="drillscore"></div></div>';
      document.body.appendChild(w);
      st.el = w;
      w.addEventListener("click", function (e) { if (e.target === w) close(); });
      w.querySelector("#drillx").addEventListener("click", close);
      w.querySelector("#flipcard").addEventListener("click", function () {
        if (!st.open) return;
        var fc = w.querySelector("#flipcard");
        if (!fc.classList.contains("flipped")) { fc.classList.add("flipped"); revealBtns(true); }
      });
      w.querySelector("#drillnext").addEventListener("click", function () { next(); });
      w.querySelector("#drillagain").addEventListener("click", function () {
        st.again++;
        var cur = st.deck[st.i];
        st.deck.push(cur);                       /* retry at the end of the deck */
        logAct(); game();
        next();
      });
      w.querySelector("#drillgot").addEventListener("click", function () {
        st.got++;
        var cur = st.deck[st.i];
        if (cur.qid) {                           /* mark mastered too */
          var mb = document.querySelector('[data-qid="' + cur.qid + '"]');
          if (mb && !mb.classList.contains("on")) mb.click();
        }
        logAct(); game();
        next();
      });
      document.addEventListener("keydown", function (e) {
        if (w.hidden) return;
        if (e.key === "Escape") close();
        else if (e.key === " " || e.key === "Enter") {
          e.preventDefault();
          var fc = w.querySelector("#flipcard");
          if (!fc.classList.contains("flipped")) { fc.classList.add("flipped"); revealBtns(true); }
          else next();
        }
      });
      return w;
    }
    function revealBtns(show) {
      var w = st.el;
      w.querySelector("#drillagain").hidden = !show;
      w.querySelector("#drillgot").hidden = !show;
      w.querySelector("#drillnext").hidden = show;
      w.querySelector("#drillhint").textContent = show ? "How did it go?" : "Tap the card to reveal the answer";
    }
    function paint() {
      var w = st.el, card = st.deck[st.i];
      var fc = w.querySelector("#flipcard");
      fc.classList.remove("flipped");
      w.querySelector("#fcfront").innerHTML = card.front;
      w.querySelector("#fcback").innerHTML = card.back;
      w.querySelector("#drillct").textContent = Math.min(st.i + 1, st.deck.length) + " / " + st.deck.length;
      var p = st.deck.length ? (st.i / st.deck.length) * 100 : 0;
      w.querySelector("#drillg").style.width = p + "%";
      w.querySelector("#drillscore").textContent = "\u2713 " + st.got + "  \u21bb " + st.again;
      revealBtns(false);
    }
    function next() {
      st.i++;
      if (st.i >= st.deck.length) { finish(); return; }
      paint();
    }
    function finish() {
      var w = st.el;
      w.querySelector("#flipcard").classList.remove("flipped");
      var tot = st.got + st.again;
      var pct = tot ? Math.round((st.got / tot) * 100) : 0;
      w.querySelector("#fcfront").innerHTML =
        '<div class="dtags"><span class="dtag">Drill complete</span></div>' +
        '<div class="dq">You got <b>' + st.got + "</b> of <b>" + tot + "</b> flips first-time confident \u2014 <b>" + pct + "%</b>.</div>" +
        '<div class="dopts"><p>' + (pct >= 80 ? "Rock solid. Run the review box before the exam." :
                                     pct >= 50 ? "Good shape. Do another round focusing on the shaky ones." :
                                     "Keep going \u2014 re-drill this chapter and watch the streak grow.") + "</p></div>";
      w.querySelector("#fcback").innerHTML = "";
      w.querySelector("#drillct").textContent = "Done";
      w.querySelector("#drillg").style.width = "100%";
      w.querySelector("#drillagain").hidden = true;
      w.querySelector("#drillgot").hidden = true;
      w.querySelector("#drillnext").textContent = "Close drill";
      w.querySelector("#drillnext").hidden = false;
      w.querySelector("#drillnext").onclick = function () { close(); w.querySelector("#drillnext").onclick = null; };
      w.querySelector("#drillhint").textContent = "";
      w.querySelector("#drillscore").textContent = "";
      if (pct >= 80) shower();
      toast("Drill complete \u2014 " + pct + "% first-time confident");
    }
    function close() {
      if (!st.el) return;
      st.el.hidden = true; st.open = false;
      document.body.classList.remove("drillon");
      var nx = st.el.querySelector("#drillnext");
      nx.hidden = false; nx.textContent = "Next card"; nx.onclick = null;
    }
    b.addEventListener("click", function () {
      var cs = cardsInView();
      if (!cs.length) { toast("No questions on this page to drill"); return; }
      buildUI();
      st.deck = shuffle(cs.map(makeCard));
      st.i = 0; st.got = 0; st.again = 0; st.open = true;
      st.el.hidden = false;
      document.body.classList.add("drillon");
      paint();
    });
  }

  function confettiCanvas() {
    if (CF.c) return CF;
    var c = document.createElement("canvas");
    c.id = "confx";
    c.style.cssText = "position:fixed;inset:0;width:100%;height:100%;pointer-events:none;z-index:80";
    document.body.appendChild(c);
    CF.c = c; CF.x = c.getContext("2d");
    return CF;
  }
  function cfLoop() {
    var x = CF.x, w = CF.c.width = innerWidth, h = CF.c.height = innerHeight;
    x.clearRect(0, 0, w, h);
    for (var i = CF.ps.length - 1; i >= 0; i--) {
      var p = CF.ps[i];
      p.vy += 0.12; p.x += p.vx; p.y += p.vy; p.r += p.vr; p.life--;
      if (p.y > h + 20 || p.life <= 0) { CF.ps.splice(i, 1); continue; }
      x.save(); x.translate(p.x, p.y); x.rotate(p.r);
      x.globalAlpha = Math.min(1, p.life / 30);
      x.fillStyle = p.col;
      x.fillRect(-p.w / 2, -p.h / 2, p.w, p.h * (0.6 + 0.4 * Math.sin(p.r * 2)));
      x.restore();
    }
    if (CF.ps.length) CF.raf = requestAnimationFrame(cfLoop);
    else { CF.raf = 0; x.clearRect(0, 0, w, h); }
  }
  function burst(x0, y0, n, spread) {
    confettiCanvas();
    var cols = ["#38bdf8", "#7dd3fc", "#fbbf24", "#34d399", "#a78bfa", "#fb7185", "#f2f7ff"];
    for (var i = 0; i < n; i++) {
      var a = Math.random() * Math.PI * 2, sp = 2 + Math.random() * (spread || 5);
      CF.ps.push({ x: x0, y: y0, vx: Math.cos(a) * sp, vy: Math.sin(a) * sp - 3,
        w: 5 + Math.random() * 5, h: 3 + Math.random() * 4, r: Math.random() * 6,
        vr: (Math.random() - 0.5) * 0.3, col: cols[i % cols.length], life: 70 + Math.random() * 40 });
    }
    if (!CF.raf) CF.raf = requestAnimationFrame(cfLoop);
  }
  function shower() {
    confettiCanvas();
    for (var i = 0; i < 90; i++) burst(Math.random() * innerWidth, -10 - Math.random() * 60, 1, 3);
  }
  function toast(msg, cls) {
    var w = document.getElementById("toasts");
    if (!w) { w = document.createElement("div"); w.id = "toasts"; document.body.appendChild(w); }
    while (w.children.length > 2) w.removeChild(w.firstChild);
    var t = document.createElement("div");
    t.className = "toast" + (cls ? " " + cls : "");
    t.textContent = msg;
    w.appendChild(t);
    setTimeout(function () {
      t.classList.add("out");
      setTimeout(function () { if (t.parentNode) t.parentNode.removeChild(t); }, 350);
    }, 2600);
  }
  function celebrate(btn, k) {
    var r = btn.getBoundingClientRect();
    burst(r.left + r.width / 2, r.top + r.height / 2, 14, 4);
    var m = /^c(\d+)-/.exec(k);
    if (!m) return;
    var pre = "c" + m[1] + "-";
    var all = document.querySelectorAll('[data-qid^="' + pre + '"]');
    if (!all.length) return;
    var done = loadDone(), n = 0;
    for (var i = 0; i < all.length; i++) if (done[all[i].getAttribute("data-qid")]) n++;
    var pct = Math.round(n / all.length * 100);
    if (pct === 100) { shower(); toast("Chapter " + m[1] + " complete \u2014 every question mastered. Legend.", "gold"); }
    else if (pct === 25 || pct === 50 || pct === 75) toast("Chapter " + m[1] + " \u00b7 " + pct + "% mastered \u2014 keep going");
  }

  /* ---------- gamification: streak, daily goal, XP level, heatmap ---------- */
  var AKEY = "rbse11phys_act_v1";
  function loadAct() { try { return JSON.parse(localStorage.getItem(AKEY) || "{}") || {}; } catch (e) { return {}; } }
  function logAct() {
    var a = loadAct(), t = todayN();
    a[t] = (a[t] || 0) + 1;
    try { localStorage.setItem(AKEY, JSON.stringify(a)); } catch (e) {}
  }
  function game() {
    var w = document.getElementById("gamewrap");
    if (!w) return;
    var a = loadAct(), done = loadDone(), t = todayN();
    var streak = 0;
    for (var d = t; d > t - 4000; d--) { if (a[d]) streak++; else if (d !== t) break; }
    /* best streak ever, from the activity log */
    var days = Object.keys(a).map(Number).sort(function (x, y) { return x - y; });
    var best = 0, run = 0, prev = -99;
    for (var bi = 0; bi < days.length; bi++) {
      run = (days[bi] === prev + 1) ? run + 1 : 1;
      if (run > best) best = run;
      prev = days[bi];
    }
    var tn = a[t] || 0, goal = 10;
    var mc = 0; for (var k in done) if (done.hasOwnProperty(k)) mc++;
    var LVL = 150, xp = mc * 10, lvl = Math.floor(xp / LVL) + 1, into = xp % LVL;
    var MILES = [3, 7, 14, 30, 50, 100];
    var flame = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none"><path d="M12 2c1 4-4 6-4 11a4.5 4.5 0 0 0 9 0c0-2-1-3.5-2-5-.4 1.6-1.5 2.3-2.3 2.3C13.6 8.6 15 5 12 2z" fill="url(#fg1)"/><defs><linearGradient id="fg1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fbbf24"/><stop offset="1" stop-color="#fb7185"/></linearGradient></defs></svg>';
    var h = '<div class="gcard">' + flame + '<div><b>' + streak + '</b><span class="gl">day streak' +
      (streak ? " \u00b7 keep it going!" : " \u00b7 start today") + '</span></div></div>' +
      '<div class="gcard"><div style="flex:1"><b>' + Math.min(tn, goal) + "/" + goal + '</b>' +
      '<span class="gl">mastered today \u00b7 daily goal</span></div>' +
      '<i class="gbar"><u style="width:' + Math.min(100, tn / goal * 100) + '%"></u></i></div>' +
      '<div class="gcard"><div style="flex:1"><b>Lv ' + lvl + '</b><span class="gl">' + xp + ' XP \u00b7 next at ' +
      (lvl * LVL) + '</span></div><i class="gbar"><u style="width:' + (into / LVL * 100) + '%"></u></i></div>' +
      '<div class="gcard"><div style="flex:1"><b>' + mc + '</b><span class="gl">mastered total \u00b7 best streak ' +
      best + 'd</span></div></div>' +
      '<div class="milewrap">' + MILES.map(function (m) {
        var got = best >= m;
        return '<span class="mile' + (got ? " got" : "") + '" title="' + m + '-day streak">' +
          (got ? "\u2713 " : "") + m + 'd</span>';
      }).join("") + '</div>' +
      '<div class="hmwrap"><div class="hmhead"><span class="gl">study heatmap \u00b7 last 15 weeks (GitHub-style)</span>' +
      '<button type="button" class="gshare" id="gshare">\u2934 Share progress</button></div>' +
      '<div class="hmgrid">';
    /* weekday labels column (Mon-start grid) */
    h += '<div class="hmdays">' + ["Mon","","Wed","","Fri","",""].map(function (x) {
      return "<span>" + x + "</span>";
    }).join("") + "</div>";
    /* month label row + 7 day rows, one column per week */
    var start = t - 104; start -= (start + 3) % 7;   /* align to Monday */
    var weeks = [], col = [], lastMonth = -1;
    for (var dd = start; dd <= t; dd++) {
      col.push(dd);
      if (col.length === 7) { weeks.push(col); col = []; }
    }
    if (col.length) { while (col.length < 7) col.push(null); weeks.push(col); }
    var monthRow = "", cells = [[], [], [], [], [], [], []];
    weeks.forEach(function (wk) {
      var real = wk.filter(function (x) { return x !== null; });
      var m = new Date(real[0] * 86400000).getMonth();
      var cnt = real.filter(function (x) { return new Date(x * 86400000).getMonth() === m; }).length;
      monthRow += '<span class="hmlab">' + (m !== lastMonth && cnt >= 3
        ? new Date(real[0] * 86400000).toLocaleDateString("en-GB", { month: "short" }) : "") + "</span>";
      lastMonth = m;
      wk.forEach(function (x, r) {
        if (x === null) { cells[r].push('<i class="hc empty"></i>'); return; }
        var v = a[x] || 0, cl = v ? (v >= 10 ? "l4" : v >= 6 ? "l3" : v >= 3 ? "l2" : "l1") : "";
        var dt = new Date(x * 86400000);
        cells[r].push('<i class="hc ' + cl + '" title="' + v + ' mastered \u00b7 ' +
          dt.toLocaleDateString("en-GB", { day: "numeric", month: "short" }) + '"></i>');
      });
    });
    h += '<div class="hm"><div class="hmmonths">' + monthRow + "</div>" +
      cells.map(function (row) { return '<div class="hmrow">' + row.join("") + "</div>"; }).join("").slice(0) +
      "</div></div>" +
      '<div class="hmleg"><span class="gl">Less</span><i class="hc"></i><i class="hc l1"></i>' +
      '<i class="hc l2"></i><i class="hc l3"></i><i class="hc l4"></i><span class="gl">More</span></div>' +
      "</div>";
    w.innerHTML = h;
    /* hm: rows were joined as separate .hmrow divs inside .hm — CSS stacks them */
    var sb = document.getElementById("gshare");
    if (sb) sb.addEventListener("click", function () { shareCard(streak, best, lvl, xp, mc, a, t); });
  }

  /* ---------- share-progress card (canvas, no libs) ---------- */
  function shareCard(streak, best, lvl, xp, mc, a, t) {
    var W = 1000, H = 620;
    var c = document.createElement("canvas"); c.width = W; c.height = H;
    var x = c.getContext("2d");
    var bg = x.createLinearGradient(0, 0, W, H);
    bg.addColorStop(0, "#06122e"); bg.addColorStop(0.55, "#0a1a3f"); bg.addColorStop(1, "#130b2e");
    x.fillStyle = bg; x.fillRect(0, 0, W, H);
    /* soft glow blobs */
    [["#38bdf8", 180, 120, 320], ["#a78bfa", 860, 520, 340]].forEach(function (g) {
      var rg = x.createRadialGradient(g[1], g[2], 10, g[1], g[2], g[3]);
      rg.addColorStop(0, g[0] + "44"); rg.addColorStop(1, "transparent");
      x.fillStyle = rg; x.fillRect(0, 0, W, H);
    });
    x.strokeStyle = "rgba(56,189,248,.55)"; x.lineWidth = 2;
    x.strokeRect(14, 14, W - 28, H - 28);
    x.fillStyle = "#7dd3fc"; x.font = "700 22px system-ui,sans-serif";
    x.fillText("AZZ1427 \u00b7 RBSE CLASS 11 PHYSICS", 44, 66);
    /* streak block */
    x.fillStyle = "#fbbf24"; x.font = "700 92px system-ui,sans-serif";
    x.fillText(streak + "\ud83d\udd25", 44, 178);
    x.fillStyle = "#9fb4d8"; x.font = "600 24px system-ui,sans-serif";
    x.fillText("day streak \u00b7 best " + best + " days", 46, 216);
    /* stats */
    var stats = [["Level", "Lv " + lvl], ["XP", xp + ""], ["Mastered", mc + " Q"]];
    stats.forEach(function (s, i) {
      var bx = 44 + i * 306;
      x.fillStyle = "rgba(255,255,255,.06)";
      x.beginPath(); x.roundRect ? x.roundRect(bx, 254, 280, 92, 14) : x.rect(bx, 254, 280, 92); x.fill();
      x.strokeStyle = "rgba(56,189,248,.35)"; x.stroke();
      x.fillStyle = "#e8f2ff"; x.font = "800 34px system-ui,sans-serif";
      x.fillText(s[1], bx + 22, 300);
      x.fillStyle = "#8fa6cc"; x.font = "600 18px system-ui,sans-serif";
      x.fillText(s[0], bx + 22, 328);
    });
    /* mini heatmap (15 weeks) */
    var start = t - 104; start -= (start + 3) % 7;
    var cell = 13, gap = 4, hx = 44, hy = 384;
    x.fillStyle = "#8fa6cc"; x.font = "600 18px system-ui,sans-serif";
    x.fillText("LAST 15 WEEKS", hx, hy - 12);
    var col = 0, row = 0;
    for (var dd = start; dd <= t; dd++) {
      var v = a[dd] || 0;
      x.fillStyle = !v ? "rgba(255,255,255,.08)"
        : v >= 10 ? "#7dd3fc" : v >= 6 ? "#38bdf8" : v >= 3 ? "rgba(56,189,248,.62)" : "rgba(56,189,248,.35)";
      x.fillRect(hx + col * (cell + gap), hy + row * (cell + gap), cell, cell);
      row++; if (row === 7) { row = 0; col++; }
    }
    x.fillStyle = "#6f86ad"; x.font = "600 20px system-ui,sans-serif";
    x.fillText("arbazx1407.github.io/azz1427", 44, H - 40);
    x.fillText(new Date().toLocaleDateString("en-GB", { day: "numeric", month: "short", year: "numeric" }), W - 220, H - 40);
    c.toBlob(function (blob) {
      if (!blob) { toast("Could not build the share image"); return; }
      var file = new File([blob], "azz1427-progress.png", { type: "image/png" });
      if (navigator.canShare && navigator.canShare({ files: file }) && navigator.share) {
        navigator.share({ files: [file], title: "Azz1427 progress", text: "My Azz1427 physics streak: " + streak + " days \ud83d\udd25" })
          .catch(function () {});
      } else {
        var u = URL.createObjectURL(blob), lnk = document.createElement("a");
        lnk.href = u; lnk.download = "azz1427-progress.png";
        document.body.appendChild(lnk); lnk.click(); lnk.remove();
        setTimeout(function () { URL.revokeObjectURL(u); }, 4000);
        toast("Progress card downloaded \u2014 share it anywhere");
      }
    }, "image/png");
  }

  /* ---------- mock test: timed exam simulator (innovation round) ---------- */
  var XKEY = "rbse11phys_exam_v1";
  function loadExam() { try { return JSON.parse(localStorage.getItem(XKEY) || "{}") || {}; } catch (e) { return {}; } }
  function saveExam(x) { try { localStorage.setItem(XKEY, JSON.stringify(x)); } catch (e) {} }
  function exam() {
    var b = document.getElementById("exambtn");
    if (!b) return;
    var st = { mcq: [], short: [], i: 0, phase: "m", score: 0, self: 0, left: 1800, iv: null, revealed: false };
    function shuffle(a) {
      for (var i = a.length - 1; i > 0; i--) {
        var j = Math.floor(Math.random() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t;
      }
      return a;
    }
    function build() {
      var vw = document.querySelector(".view.on") || document;
      var cards = [].slice.call(vw.querySelectorAll(".qcard[data-t]"));
      var m = [], sh = [];
      cards.forEach(function (c) {
        var t = c.getAttribute("data-t");
        if (t === "MCQ" && c.getAttribute("data-key") && c.querySelector(".opts")) m.push(c);
        else if (t === "TF" || t === "FILL" || t === "VSA" || t === "SA") sh.push(c);
      });
      st.mcq = shuffle(m).slice(0, 10);
      st.short = shuffle(sh).slice(0, 10);
      return st.mcq.length >= 5 && st.short.length >= 5;
    }
    function fmt(x) { var m2 = Math.floor(x / 60), q = x % 60; return (m2 < 10 ? "0" : "") + m2 + ":" + (q < 10 ? "0" : "") + q; }
    function ensureUI() {
      var w = document.getElementById("examw");
      if (w) return w;
      w = document.createElement("div");
      w.className = "examwrap"; w.id = "examw"; w.hidden = true;
      w.innerHTML =
        '<div class="exam" role="dialog" aria-label="Mock test">' +
        '<div class="exhead"><span class="extitle">\ud83d\udcdd Mock test</span>' +
        '<span class="extimer" id="extimer">30:00</span>' +
        '<button type="button" id="examx" aria-label="Close">\u2715</button></div>' +
        '<div class="drillgauge"><i id="examg"></i></div>' +
        '<div class="exbody" id="exbody"></div>' +
        '<div class="exfoot" id="exfoot"></div></div>';
      document.body.appendChild(w);
      w.addEventListener("click", function (e) { if (e.target === w) stop(true); });
      w.querySelector("#examx").addEventListener("click", function () { stop(true); });
      return w;
    }
    function tick() {
      st.left--;
      var t = document.getElementById("extimer");
      if (t) { t.textContent = fmt(st.left); t.classList.toggle("low", st.left <= 300); }
      if (st.left <= 0) { stop(false); toast("Time up \u2014 test submitted automatically", "gold"); }
    }
    function start() {
      if (!build()) { toast("Not enough questions on this page for a mock test"); return; }
      st.i = 0; st.phase = "m"; st.score = 0; st.self = 0; st.left = 1800; st.revealed = false;
      var w = ensureUI();
      w.hidden = false; document.body.classList.add("drillon");
      clearInterval(st.iv); st.iv = setInterval(tick, 1000);
      document.getElementById("extimer").textContent = fmt(st.left);
      render();
    }
    function prog() {
      var total = st.mcq.length + st.short.length;
      var done = st.phase === "m" ? st.i : st.mcq.length + st.i;
      document.getElementById("examg").style.width = (done / total * 100) + "%";
    }
    function render() {
      var body = document.getElementById("exbody"), foot = document.getElementById("exfoot");
      prog();
      if (st.phase === "m") {
        if (st.i >= st.mcq.length) { st.phase = "s"; st.i = 0; st.revealed = false; render(); return; }
        var c = st.mcq[st.i];
        body.innerHTML = '<div class="exq"><span class="exchip">Section A \u00b7 MCQ ' + (st.i + 1) + "/" + st.mcq.length +
          "</span>" + c.querySelector(".q").outerHTML +
          '<div class="exopts">' + [].slice.call(c.querySelectorAll(".opts li")).map(function (li, k) {
            return '<button type="button" class="exopt" data-l="' + "abcd".charAt(k) + '">' + li.innerHTML + "</button>";
          }).join("") + "</div></div>";
        foot.innerHTML = "";
        [].forEach.call(body.querySelectorAll(".exopt"), function (btn) {
          btn.addEventListener("click", function () {
            if (btn.getAttribute("data-l") === c.getAttribute("data-key").trim().toLowerCase()) st.score++;
            st.i++; render();
          });
        });
      } else if (st.phase === "s") {
        if (st.i >= st.short.length) { finish(); return; }
        var c2 = st.short[st.i];
        var ans = c2.querySelector(".ans");
        body.innerHTML = '<div class="exq"><span class="exchip">Section B \u00b7 write it, then check \u00b7 ' +
          (st.i + 1) + "/" + st.short.length + "</span>" + c2.querySelector(".q").outerHTML +
          (st.revealed && ans ? '<div class="exans">' + ans.innerHTML + "</div>" : "") + "</div>";
        if (!st.revealed) {
          foot.innerHTML = '<button type="button" class="dbtn" id="exrev">Show model answer</button>';
          document.getElementById("exrev").addEventListener("click", function () { st.revealed = true; render(); });
        } else {
          foot.innerHTML = '<button type="button" class="dbtn dagain" id="exmiss">Missed it</button>' +
            '<button type="button" class="dbtn dgot" id="exgot">Got it right \u2713</button>';
          document.getElementById("exmiss").addEventListener("click", function () { st.i++; st.revealed = false; render(); });
          document.getElementById("exgot").addEventListener("click", function () { st.self++; st.i++; st.revealed = false; render(); });
        }
      }
    }
    function finishResult() {
      var total = st.mcq.length + st.short.length;
      var got = st.score + st.self;
      var pct = Math.round(got / total * 100);
      var x = loadExam();
      x.n = (x.n || 0) + 1; x.last = got + "/" + total;
      var isBest = !x.best || got > x.bestN;
      if (isBest) { x.best = got + "/" + total; x.bestN = got; }
      saveExam(x);
      logAct(); game();
      var body = document.getElementById("exbody"), foot = document.getElementById("exfoot");
      document.getElementById("examg").style.width = "100%";
      body.innerHTML = '<div class="exq exdone"><div class="exscore">' + got + '<span>/' + total + "</span></div>" +
        '<div class="exverdict">' + (pct >= 80 ? "Exam-ready \ud83c\udf89" : pct >= 50 ? "Good \u2014 patch the gaps" : "Revise, then retry") + "</div>" +
        '<div class="exsplit">MCQ auto-scored: <b>' + st.score + "/" + st.mcq.length +
        "</b> \u00b7 self-checked: <b>" + st.self + "/" + st.short.length + "</b></div>" +
        (isBest && x.n > 1 ? '<div class="exbest">\u2b50 New personal best!</div>' :
          x.best ? '<div class="exbest2">Best so far: ' + x.best + " \u00b7 tests taken: " + x.n + "</div>" : "") +
        "</div>";
      foot.innerHTML = '<button type="button" class="dbtn dgot" id="exretry">Take another test</button>' +
        '<button type="button" class="dbtn" id="exclose">Close</button>';
      document.getElementById("exretry").addEventListener("click", start);
      document.getElementById("exclose").addEventListener("click", function () { stop(false); });
      if (pct >= 80) shower();
      toast("Mock test done \u2014 " + got + "/" + total + " (" + pct + "%)", pct >= 80 ? "gold" : "");
    }
    var finish = finishResult;
    function stop(quit) {
      clearInterval(st.iv);
      var w = document.getElementById("examw");
      if (w) { w.hidden = true; }
      document.body.classList.remove("drillon");
    }
    b.addEventListener("click", start);
    /* palette hook */
    window.__examStart = start;
  }

  /* ---------- nav v2: sliding pill, chapters menu, command palette ---------- */
  function segPill() {
    var seg = document.getElementById("seg"), pill = document.getElementById("segpill");
    if (!seg || !pill) return;
    var on = seg.querySelector(".seg-a.on");
    if (!on) { pill.style.width = "0"; return; }
    pill.style.width = on.offsetWidth + "px";
    pill.style.transform = "translateX(" + on.offsetLeft + "px)";
  }
  window.segSync = function (name) {
    var seg = document.getElementById("seg");
    if (!seg) return;
    var want = name === "index" ? "home" : (name === "papers" ? "papers" : "ch");
    var els = seg.querySelectorAll("[data-seg]");
    for (var i = 0; i < els.length; i++) els[i].classList.toggle("on", els[i].getAttribute("data-seg") === want);
    segPill();
  };
  window.menuClose = function () {
    var d = document.getElementById("chdrop"), t = document.querySelector(".top");
    if (d) d.classList.remove("open");
    if (t) t.classList.remove("drop");
  };
  function cpct() {
    var done = loadDone(), els = document.querySelectorAll("[data-cpct]");
    for (var i = 0; i < els.length; i++) {
      var pre = els[i].getAttribute("data-cpct"), tot = parseInt(els[i].getAttribute("data-ctot") || "0", 10), n = 0;
      for (var k in done) if (done.hasOwnProperty(k) && k.indexOf(pre) === 0) n++;
      var p = tot ? Math.round(n / tot * 100) : 0;
      els[i].textContent = p + "%";
      els[i].classList.toggle("full", p === 100);
    }
  }
  function menu() {
    var d = document.getElementById("chdrop"), b = document.getElementById("chbtn"),
        sb = document.getElementById("sheetbtn"), tp = document.querySelector(".top");
    if (!d) return;
    function tog(open) { d.classList.toggle("open", open); if (tp) tp.classList.toggle("drop", open); }
    function isOpen() { return d.classList.contains("open"); }
    if (b) b.addEventListener("click", function (e) { e.stopPropagation(); tog(!isOpen()); });
    if (sb) sb.addEventListener("click", function (e) { e.stopPropagation(); tog(!isOpen()); });
    document.addEventListener("click", function (e) {
      if (isOpen() && !(e.target.closest && (e.target.closest("#chdrop") || e.target.closest("#chbtn") || e.target.closest("#sheetbtn")))) tog(false);
    });
    d.addEventListener("click", function (e) { if (e.target.closest("a")) tog(false); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape") tog(false); });
    segPill();
    addEventListener("resize", segPill);
    addEventListener("load", segPill);
  }
  function palInit() {
    var w = document.getElementById("pal"), inp = document.getElementById("palin"),
        res = document.getElementById("palres"), btn = document.getElementById("palbtn");
    if (!w || !inp || !res) return;
    var items = [], rows = document.querySelectorAll("#chdrop .chrow");
    for (var i = 0; i < rows.length; i++) {
      items.push({ l: rows[i].textContent.replace(/\s+/g, " ").trim(), href: rows[i].getAttribute("href") });
    }
    items.push({ l: "Self-test \u2014 hide / show all answers", act: function () { var x = document.getElementById("anstog"); if (x) x.click(); } });
    items.push({ l: "Focus timer \u2014 start / pause", act: function () { var x = document.getElementById("foc"); if (x) x.click(); } });
    items.push({ l: "Flashcard drill \u2014 flip-card revision of this page", act: function () { var x = document.getElementById("drill"); if (x) x.click(); } });
    items.push({ l: "Mock test \u2014 timed 20-question exam simulator", act: function () { var x = document.getElementById("exambtn"); if (x) x.click(); } });
    items.push({ l: "Formula sheet \u2014 every must-remember box, printable", act: function () { if (window.__sheetOpen) window.__sheetOpen(); } });
    items.push({ l: "Back to top", act: function () { scrollTo({ top: 0, behavior: "smooth" }); } });
    var cur = 0, list = [];
    function draw() {
      var q = inp.value.trim().toLowerCase();
      list = items.filter(function (it) { return !q || it.l.toLowerCase().indexOf(q) >= 0; }).slice(0, 9);
      if (cur > list.length - 1) cur = Math.max(0, list.length - 1);
      var h = "";
      for (var i = 0; i < list.length; i++) h += '<div class="palitem' + (i === cur ? " on" : "") + '" data-i="' + i + '">' + list[i].l + "</div>";
      res.innerHTML = h || '<div class="palitem dim">nothing matches \u2014 try \u201cch 6\u201d or \u201cpapers\u201d</div>';
    }
    function open() { w.hidden = false; menuClose(); inp.value = ""; cur = 0; draw(); setTimeout(function () { inp.focus(); }, 30); }
    function close() { w.hidden = true; }
    function run(i) {
      var it = list[i];
      if (!it) return;
      close();
      if (it.act) { it.act(); return; }
      var a = document.querySelector('#chdrop a[href="' + it.href + '"]') || document.querySelector('.seg a[href="' + it.href + '"]');
      if (a) a.click(); else location.href = it.href;
    }
    if (btn) btn.addEventListener("click", function () { w.hidden ? open() : close(); });
    inp.addEventListener("input", function () { cur = 0; draw(); });
    w.addEventListener("click", function (e) { if (e.target === w) close(); });
    res.addEventListener("click", function (e) { var d = e.target.closest(".palitem[data-i]"); if (d) run(+d.getAttribute("data-i")); });
    inp.addEventListener("keydown", function (e) {
      if (e.key === "ArrowDown") { cur = Math.min(cur + 1, list.length - 1); draw(); e.preventDefault(); }
      else if (e.key === "ArrowUp") { cur = Math.max(cur - 1, 0); draw(); e.preventDefault(); }
      else if (e.key === "Enter") run(cur);
      else if (e.key === "Escape") close();
    });
    document.addEventListener("keydown", function (e) {
      if ((e.ctrlKey || e.metaKey) && (e.key === "k" || e.key === "K")) { e.preventDefault(); w.hidden ? open() : close(); }
    });
  }

  /* ---------- MCQ self-check ---------- */
  /* ---------- mistake book (auto wrong-answer tracking) ---------- */
  var WKEY = "rbse11phys_wrong_v1";
  function loadWrong() { try { return JSON.parse(localStorage.getItem(WKEY) || "{}") || {}; } catch (e) { return {}; } }
  function saveWrong(w) { try { localStorage.setItem(WKEY, JSON.stringify(w)); } catch (e) {} }
  function addWrong(qid, card) {
    var w = loadWrong();
    w[qid] = { n: (w[qid] ? w[qid].n : 0) + 1, d: todayN() };
    saveWrong(w); paintWrong();
    toast("Added to your mistake book \u2014 it will keep showing up until you get it right", "gold");
  }
  function clearWrong(qid) {
    var w = loadWrong();
    if (!w[qid]) return;
    delete w[qid]; saveWrong(w); paintWrong();
    toast("Mistake cleared \u2014 out of the book \u2713");
  }
  function paintWrong() {
    var w = loadWrong(), n = 0, per = {};
    var btns = document.querySelectorAll("[data-qid]");
    for (var i = 0; i < btns.length; i++) {
      var k = btns[i].getAttribute("data-qid"), card = btns[i].closest(".qcard");
      if (!card) continue;
      var bad = !!w[k];
      card.classList.toggle("wrongq", bad);
      var bd = card.querySelector(".wrongbadge");
      if (bad && !bd) card.insertAdjacentHTML("afterbegin",
        '<span class="wrongbadge">mistake book \u00d7' + w[k].n + "</span>");
      if (bad && bd) bd.textContent = "mistake book \u00d7" + w[k].n;
      if (!bad && bd) bd.parentNode.removeChild(bd);
      if (bad) { n++; var m = /^c(\d+)-/.exec(k); if (m) per[m[1]] = (per[m[1]] || 0) + 1; }
    }
    var pills = document.querySelectorAll('.pill[data-f="wrong"]');
    for (var p = 0; p < pills.length; p++) {
      pills[p].style.display = n ? "" : "none";
      pills[p].textContent = "Mistakes (" + n + ")";
    }
    var box = document.getElementById("misbox");
    if (box) {
      if (n) {
        var chips = "";
        Object.keys(per).sort(function (a2, b2) { return a2 - b2; }).forEach(function (c) {
          var cc = c.length < 2 ? "0" + c : c;
          chips += '<a class="rch rchw" href="ch' + cc + '.html">Ch ' + c + " \u00b7 " + per[c] + "</a>";
        });
        box.innerHTML = '<span class="rt"><i></i>Mistake book</span><b class="rn">' + n + "</b>" +
          '<span class="rs">questions you answered wrong \u2014 pick the right option once and they clear automatically. Revisit these before every exam.</span>' +
          '<div class="rchips">' + chips + "</div>";
        box.hidden = false;
      } else { box.hidden = true; box.innerHTML = ""; }
    }
  }

  function mcq() {
    var cards = document.querySelectorAll(".qcard[data-key]");
    for (var i = 0; i < cards.length; i++) {
      (function (card) {
        var key = card.getAttribute("data-key").trim().toLowerCase();
        var lis = card.querySelectorAll(".opts li");
        for (var j = 0; j < lis.length; j++) {
          (function (li, idx) {
            var letter = "abcd".charAt(idx);
            li.addEventListener("click", function () {
              for (var k = 0; k < lis.length; k++) lis[k].classList.remove("right", "wrong");
              li.classList.add(letter === key ? "right" : "wrong");
              var qb = card.querySelector("[data-qid]");
              if (qb) { if (letter === key) clearWrong(qb.getAttribute("data-qid"));
                        else addWrong(qb.getAttribute("data-qid"), card); }
              if (letter !== key) {
                var t = setTimeout(function () {
                  for (var m = 0; m < lis.length; m++) {
                    if ("abcd".charAt(m) === key) lis[m].classList.add("right");
                  }
                  clearTimeout(t);
                }, 620);
              }
              card.classList.add("seen");
            });
          })(lis[j], j);
        }
      })(cards[i]);
    }
  }

  /* ---------- answer visibility toggle ---------- */
  function ansToggle() {
    var bs = [].slice.call(document.querySelectorAll("#anstog"));
    if (!bs.length) return;
    function paint() {
      var off = document.body.classList.contains("noans");
      bs.forEach(function (b) {
        b.textContent = off ? "Self-test: answers hidden" : "Self-test: answers ON";
        b.classList.toggle("on", off);
      });
    }
    bs.forEach(function (b) {
      b.addEventListener("click", function () { document.body.classList.toggle("noans"); paint(); });
    });
    paint();
  }

  /* ---------- filters + search (per view, so the single-file build works) ---------- */
  function filters() {
    var rails = [].slice.call(document.querySelectorAll(".rail"));
    if (!rails.length) return;
    function viewOf(el) { return el.closest ? (el.closest(".view") || document) : document; }
    function make(rail) {
      var vw = viewOf(rail);
      var cards = [].slice.call(vw.querySelectorAll(".qcard[data-t]"));
      var pills = [].slice.call(rail.querySelectorAll(".pill[data-f]"));
      var input = rail.querySelector("input");
      var count = rail.querySelector("#qcount") || vw.querySelector("#qcount");
      var groups = [].slice.call(vw.querySelectorAll(".grpwrap"));
      var empty = vw.querySelector("#empty");
      var active = "all";
      function apply() {
        var term = (input && input.value || "").trim().toLowerCase();
        var shown = 0;
        cards.forEach(function (c) {
          var t = c.getAttribute("data-t"), g = c.getAttribute("data-g") || "",
              src = c.getAttribute("data-src") || "";
          var okT = active === "all" || g === active ||
                    (active === "mcq" && t === "MCQ") ||
                    (active === "ncert" && src === "ncert") ||
                    (active === "pyq" && src !== "ncert") ||
                    (active === "theory" && g !== "obj") ||
                    (active === "due" && c.classList.contains("due")) ||
                    (active === "wrong" && c.classList.contains("wrongq"));
          var okS = !term || (c.getAttribute("data-txt") || "").indexOf(term) >= 0;
          var vis = okT && okS;
          c.style.display = vis ? "" : "none";
          if (vis) shown++;
        });
        groups.forEach(function (g) {
          var any = g.querySelectorAll('.qcard[data-t]:not([style*="display: none"])').length;
          g.style.display = any ? "" : "none";
        });
        if (count) count.textContent = shown + (shown === 1 ? " question" : " questions");
        if (empty) empty.style.display = shown ? "none" : "";
      }
      pills.forEach(function (p) {
        p.addEventListener("click", function () {
          pills.forEach(function (k) { k.classList.remove("on"); });
          p.classList.add("on"); active = p.getAttribute("data-f"); apply();
        });
      });
      if (input) input.addEventListener("input", apply);
      apply();
    }
    rails.forEach(make);
    document.addEventListener("keydown", function (e) {
      var sc = document.querySelector(".view.on") || document;
      var inp = sc.querySelector(".rail input");
      if (e.key === "/" && inp && document.activeElement !== inp) { e.preventDefault(); inp.focus(); }
      if (e.key === "Escape" && inp) { inp.value = ""; inp.dispatchEvent(new Event("input")); inp.blur(); }
    });
  }

  /* ---------- misc UI ---------- */
  function misc() {
    var p = document.querySelector(".progwrap i");
    if (p) addEventListener("scroll", function () {
      var h = document.documentElement, m = h.scrollHeight - h.clientHeight;
      p.style.width = (m > 0 ? (h.scrollTop / m) * 100 : 0) + "%";
    }, { passive: true });

    /* header: hide when scrolling down, slide back when scrolling up */
    var hdr = document.querySelector(".top");
    if (hdr) {
      var last = 0, ticking = false;
      function head() {
        var y = window.scrollY || window.pageYOffset;
        if (y < 90) hdr.classList.remove("hide");
        else if (y > last + 6) hdr.classList.add("hide");
        else if (y < last - 6) hdr.classList.remove("hide");
        last = y; ticking = false;
      }
      addEventListener("scroll", function () {
        if (!ticking) { ticking = true; requestAnimationFrame(head); }
      }, { passive: true });
      head();
    }

    /* favicon straight from the embedded logo (works offline) */
    if (!document.querySelector('link[rel="icon"]')) {
      var mk = document.querySelector(".mark");
      if (mk) {
        var bi = getComputedStyle(mk).backgroundImage || "";
        var mm = /url\((["']?)(data:image[^"')]+)\1\)/.exec(bi);
        if (mm) {
          var lk = document.createElement("link");
          lk.rel = "icon"; lk.type = "image/png"; lk.href = mm[2];
          document.head.appendChild(lk);
        }
      }
    }

    var t = document.getElementById("totop");
    if (t) {
      addEventListener("scroll", function () { t.classList.toggle("on", scrollY > 620); }, { passive: true });
      t.addEventListener("click", function () { scrollTo({ top: 0, behavior: "smooth" }); });
    }
  }

  function boot() {
    stars(); spotlight(); reveal(); hwzoom(); dsteps(); awchips(); speak(); mic(); sheet(); recall(); nfilter(); mmfold(); pad(); noise(); tilt(); counters(); progress(); mcq(); ansToggle(); filters(); misc(); review(); paintWrong(); foc(); drill(); exam(); menu(); palInit(); cpct(); game();
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot);
  else boot();
})();

/* The website's reading aids (tools/reskin.py). Everything stays in this browser:
   your place, your text size and colors, and the chapters you've finished are kept
   in localStorage and never sent anywhere. */
(function () {
  "use strict";
  var doc = document.documentElement;
  var $ = function (s, el) { return (el || document).querySelector(s); };
  var $$ = function (s, el) { return Array.prototype.slice.call((el || document).querySelectorAll(s)); };
  function load(k, d) { try { var v = JSON.parse(localStorage.getItem(k)); return v == null ? d : v; } catch (e) { return d; } }
  function save(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  function here() { return location.pathname.split("/").pop() || "index.html"; }

  /* ---------- panels: contents, settings, share ---------- */
  var scrim = $(".scrim"), drawer = $("#contents"), settings = $("#settings"), sharePop = $("#share-pop");
  var openPanel = null, opener = null;
  function close() {
    if (!openPanel) return;
    openPanel.hidden = true;
    if (openPanel === drawer) scrim.hidden = true;
    $$("[aria-expanded=true]").forEach(function (b) { b.setAttribute("aria-expanded", "false"); });
    openPanel = null;
    if (opener) opener.focus();
  }
  function open(panel, btn) {
    if (openPanel === panel) { close(); return; }
    close();
    panel.hidden = false;
    if (panel === drawer) scrim.hidden = false;
    if (btn) btn.setAttribute("aria-expanded", "true");
    openPanel = panel; opener = btn;
    var first = panel === drawer ? $('a[aria-current="page"]', panel) : $("button, a, input", panel);
    if (panel === drawer && first) first.scrollIntoView({ block: "center" });
    var focusEl = panel === drawer ? $(".drawer-close", panel) : first;
    if (focusEl) focusEl.focus({ preventScroll: true });
  }
  $(".tb-contents").addEventListener("click", function () { open(drawer, this); });
  $(".drawer-close").addEventListener("click", close);
  scrim.addEventListener("click", close);
  $(".tb-settings").addEventListener("click", function () { open(settings, this); });
  $(".tb-share").addEventListener("click", function () { share(this); });
  document.addEventListener("keydown", function (ev) { if (ev.key === "Escape") close(); });
  document.addEventListener("click", function (ev) {
    if (openPanel && openPanel !== drawer && !openPanel.contains(ev.target) && !ev.target.closest(".topbar, .chapter-share")) close();
  });

  /* ---------- settings: text size and colors ---------- */
  var prefs = load("sjo-prefs", {});
  function mark() {
    var size = prefs.size || "m", theme = prefs.theme || "night";
    $$("#settings [data-size]").forEach(function (b) { b.setAttribute("aria-pressed", String(b.dataset.size === size)); });
    $$("#settings [data-theme]").forEach(function (b) { b.setAttribute("aria-pressed", String(b.dataset.theme === theme)); });
    var m = $('meta[name="theme-color"]');
    if (m) m.content = getComputedStyle(doc).getPropertyValue("--bg").trim() || "#17181b";
  }
  $$("#settings [data-size]").forEach(function (b) {
    b.addEventListener("click", function () { prefs.size = b.dataset.size; doc.dataset.size = b.dataset.size; save("sjo-prefs", prefs); mark(); });
  });
  $$("#settings [data-theme]").forEach(function (b) {
    b.addEventListener("click", function () { prefs.theme = b.dataset.theme; doc.dataset.theme = b.dataset.theme; save("sjo-prefs", prefs); mark(); });
  });
  mark();

  /* ---------- share ---------- */
  var ICONS = {
    x: "M18.901 1.153h3.68l-8.04 9.19L24 22.846h-7.406l-5.8-7.584-6.638 7.584H.474l8.6-9.83L0 1.154h7.594l5.243 6.932ZM17.61 20.644h2.039L6.486 3.24H4.298Z",
    whatsapp: "M12.05 0C5.5 0 .16 5.34.16 11.89c0 2.1.55 4.14 1.59 5.95L.06 24l6.3-1.65a11.9 11.9 0 0 0 5.69 1.45c6.55 0 11.89-5.34 11.89-11.9A11.82 11.82 0 0 0 12.05 0Zm0 21.79a9.87 9.87 0 0 1-5.03-1.38l-.36-.21-3.74.98 1-3.65-.24-.37a9.86 9.86 0 0 1-1.51-5.26c0-5.45 4.44-9.88 9.89-9.88a9.89 9.89 0 0 1 9.88 9.89c0 5.45-4.44 9.88-9.89 9.88Z",
    facebook: "M24 12.07C24 5.41 18.63 0 12 0S0 5.4 0 12.07C0 18.1 4.39 23.1 10.13 24v-8.44H7.08v-3.49h3.04V9.41c0-3.02 1.8-4.7 4.54-4.7 1.31 0 2.68.24 2.68.24v2.97h-1.5c-1.5 0-1.96.93-1.96 1.89v2.26h3.33l-.53 3.5h-2.8V24C19.62 23.1 24 18.1 24 12.07Z",
    reddit: "M12 0a12 12 0 1 0 0 24 12 12 0 0 0 0-24Zm6.7 13.3c0 2.9-3 5.2-6.7 5.2s-6.7-2.3-6.7-5.2c0-.6.1-1.1.4-1.6a1.6 1.6 0 1 1 1.8-2.6 8.3 8.3 0 0 1 4.2-1.2l.9-3.8 2.8.6a1.2 1.2 0 1 1-.1 1l-2.1-.4-.6 2.6a8.3 8.3 0 0 1 4.1 1.2 1.6 1.6 0 1 1 1.6 2.6c.2.5.4 1 .4 1.6ZM9.2 12.4a1.1 1.1 0 1 0 0 2.2 1.1 1.1 0 0 0 0-2.2Zm5.6 0a1.1 1.1 0 1 0 0 2.2 1.1 1.1 0 0 0 0-2.2Zm-5.4 3.7a.4.4 0 0 0-.5.6c.8.6 1.9.9 3.1.9s2.3-.3 3.1-.9a.4.4 0 0 0-.5-.6c-.6.5-1.6.7-2.6.7s-2-.2-2.6-.7Z",
    telegram: "M12 0a12 12 0 1 0 0 24 12 12 0 0 0 0-24Zm5.9 8.2-2 9.4c-.1.7-.5.8-1.1.5l-3-2.2-1.5 1.4c-.2.2-.3.3-.6.3l.2-3.1 5.6-5c.2-.2 0-.3-.4-.1l-6.9 4.3-3-.9c-.6-.2-.7-.6.1-1l11.6-4.5c.6-.2 1 .1.9.9Z",
    email: "M2 4h20a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2H2a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2Zm0 2v.4l10 6.25L22 6.4V6H2Zm20 2.75-9.47 5.92a1 1 0 0 1-1.06 0L2 8.75V18h20V8.75Z",
    link: "M10.59 13.41a1 1 0 0 1 0-1.41l3.54-3.54a3 3 0 1 1 4.24 4.24l-2.12 2.12a1 1 0 1 1-1.41-1.41l2.12-2.12a1 1 0 1 0-1.41-1.41L12 13.41a1 1 0 0 1-1.41 0Zm2.82-2.82a1 1 0 0 1 0 1.41l-3.54 3.54a3 3 0 1 1-4.24-4.24l2.12-2.12a1 1 0 1 1 1.41 1.41l-2.12 2.12a1 1 0 1 0 1.41 1.41L12 10.59a1 1 0 0 1 1.41 0Z"
  };
  function svg(d) { return '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path fill="currentColor" d="' + d + '"/></svg>'; }
  var BOOK = "The Liar and the Little Monster";
  function shareText() {
    var meta = $(".chapter-meta");
    var t = meta && meta.getAttribute("data-title");
    return t ? "“" + t + "”, a chapter from " + BOOK + ". No willpower, no shame." : BOOK + ": the lazy way to quit porn and the dirty little habits that come with it. No willpower, no shame.";
  }
  function share(btn) {
    var url = location.origin + location.pathname, text = shareText();
    if (navigator.share && matchMedia("(pointer: coarse)").matches) {
      navigator.share({ title: document.title, text: text, url: url }).catch(function () {});
      return;
    }
    var u = encodeURIComponent(url), t = encodeURIComponent(text);
    var items = [
      ["X", "x", "https://x.com/intent/post?url=" + u + "&text=" + t],
      ["WhatsApp", "whatsapp", "https://wa.me/?text=" + encodeURIComponent(text + " " + url)],
      ["Facebook", "facebook", "https://www.facebook.com/sharer/sharer.php?u=" + u],
      ["Reddit", "reddit", "https://www.reddit.com/submit?url=" + u + "&title=" + encodeURIComponent(document.title)],
      ["Telegram", "telegram", "https://t.me/share/url?url=" + u + "&text=" + t],
      ["Email", "email", "mailto:?subject=" + encodeURIComponent(BOOK) + "&body=" + encodeURIComponent(text + "\n\n" + url)]
    ];
    sharePop.innerHTML = '<p class="pop-label">Share this page</p><div class="share-grid">' +
      items.map(function (i) { return '<a href="' + i[2] + '" target="_blank" rel="noopener">' + svg(ICONS[i[1]]) + i[0] + "</a>"; }).join("") +
      '<button type="button" class="copy">' + svg(ICONS.link) + "Copy link</button></div>" +
      '<p class="share-note">Nothing is posted until you press send.</p>';
    $(".copy", sharePop).addEventListener("click", function () {
      var b = this;
      (navigator.clipboard ? navigator.clipboard.writeText(url) : Promise.reject()).then(function () { b.lastChild.textContent = "Copied"; }, function () { prompt("Copy this link:", url); });
    });
    open(sharePop, btn);
  }

  /* ---------- your place, progress, finished chapters ---------- */
  var meta = $(".chapter-meta");
  var last = load("sjo-last", null);
  var read = load("sjo-read", []);
  var path = meta ? meta.getAttribute("data-path") : null;
  // back matter (Attribution, About the Author...) is not a place to resume
  var keepPlace = meta && !meta.hasAttribute("data-noplace");

  // end-of-chapter share button, right above the Next card
  var card = $(".next-card");
  if (meta && card) {
    var cs = document.createElement("div");
    cs.className = "chapter-share";
    cs.innerHTML = '<button type="button">' + svg("M18 16a3 3 0 0 0-2.4 1.2l-6.7-3.4a3 3 0 0 0 0-1.6l6.7-3.4A3 3 0 1 0 15 7l-6.7 3.4a3 3 0 1 0 0 3.2L15 17a3 3 0 1 0 3-1Z") + "Share this chapter</button>";
    card.parentNode.insertBefore(cs, card.nextSibling);
    $("button", cs).addEventListener("click", function () { share(this); });
    // a small "Previous" link right under the Next card; the bottom pager then has nothing left to show
    var prev = $(".pager-prev");
    if (prev && prev.tagName === "A") {
      var pl = document.createElement("p");
      pl.className = "prev-link";
      var pa = document.createElement("a");
      pa.href = prev.getAttribute("href");
      pa.rel = "prev";
      pa.textContent = "← Previous: " + prev.lastChild.textContent;
      pl.appendChild(pa);
      card.parentNode.insertBefore(pl, cs);
    }
    var pg = $(".pager");
    if (pg) pg.hidden = true;
  }

  // the Continue links (homepage hero and Contents panel)
  if (last && last.p && last.p !== here() && last.p !== "introduction.html") {
    var href = last.p + "?at=resume";
    var hc = $(".hero-continue");
    if (hc) { hc.href = href; hc.textContent = "Continue: " + last.t; hc.hidden = false; }
    var dc = $(".drawer-continue");
    if (dc) { $("a", dc).href = href; $("a", dc).textContent = "Continue: " + last.t; dc.hidden = false; }
  }
  // tick the chapters you've finished
  $$(".toc-list a").forEach(function (a) { if (read.indexOf(a.getAttribute("href")) >= 0) a.classList.add("read"); });
  // "3 of 55 chapters read" with a thin bar, at the top of the Contents panel (numbered chapters only)
  function progress() {
    var box = $(".toc-progress");
    if (!box) return;
    var all = $$(".toc-list a").filter(function (a) { return $(".toc-num", a); });
    var done = all.filter(function (a) { return a.classList.contains("read"); }).length;
    box.hidden = !done;
    $("p", box).textContent = done + " of " + all.length + " chapters read";
    $(".toc-bar span", box).style.width = (100 * done / (all.length || 1)) + "%";
  }
  progress();

  // forget my place
  var forget = $(".forget-place");
  if (forget && (last || read.length)) {
    forget.hidden = false;
    forget.addEventListener("click", function () {
      try { localStorage.removeItem("sjo-last"); localStorage.removeItem("sjo-read"); } catch (e) {}
      var c = $(".hero-continue"); if (c) c.hidden = true;
      var d = $(".drawer-continue"); if (d) d.hidden = true;
      $$(".toc-list a.read").forEach(function (a) { a.classList.remove("read"); });
      progress();
      forget.textContent = "Done. Nothing is saved.";
      forget.disabled = true;
    });
  }

  // back to where you stopped
  if (path && /[?&]at=resume/.test(location.search)) {
    history.replaceState(null, "", location.pathname + location.hash);
    if (last && last.p === path && last.y > 0.02) {
      addEventListener("load", function () {
        var max = document.documentElement.scrollHeight - innerHeight;
        scrollTo(0, Math.round(last.y * max));
      });
    }
  }

  var bar = $(".read-progress"), topbar = $(".topbar"), lastY = scrollY, saveTimer = null;
  function onScroll() {
    var max = document.documentElement.scrollHeight - innerHeight;
    var f = max > 0 ? Math.min(1, scrollY / max) : 0;
    if (bar && path) bar.style.width = (f * 100) + "%";
    // the bar hides while you read down and comes back when you scroll up
    if (!openPanel) topbar.classList.toggle("hide", scrollY > lastY && scrollY > 200);
    lastY = scrollY;
    if (path && keepPlace && path !== "introduction.html") {
      clearTimeout(saveTimer);
      saveTimer = setTimeout(function () {
        save("sjo-last", { p: path, t: meta.getAttribute("data-title"), y: Math.round(f * 1000) / 1000 });
        if (f > 0.9 && read.indexOf(path) < 0) { read.push(path); save("sjo-read", read); }
      }, 400);
    }
  }
  if (path && keepPlace && path !== "introduction.html" && !(last && last.p === path)) {
    save("sjo-last", { p: path, t: meta.getAttribute("data-title"), y: 0 });
  }
  addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  /* ---------- search (loads the index only when you type) ---------- */
  var input = $(".search input"), results = $(".search-results"), index = null, loading = null;
  function norm(s) { return s.toLowerCase().replace(/[’'`]/g, "").replace(/\s+/g, " "); }
  function esc(s) { return s.replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function getIndex() {
    if (index) return Promise.resolve(index);
    if (!loading) loading = fetch("search_index.json").then(function (r) { return r.json(); }).then(function (d) {
      index = d.map(function (x) { return { p: x[0], t: (x[1] || "").split(/\s+/).slice(0, 12).join(" "), s: x[2] || "", n: norm(x[2] || "") }; });
      return index;
    });
    return loading;
  }
  function title(p, fallback) {
    var a = $('.toc-list a[href="' + p + '"] .toc-title');
    return a ? a.textContent : fallback;
  }
  function run() {
    var q = norm(input.value.trim());
    if (q.length < 3) { results.hidden = true; results.innerHTML = ""; return; }
    getIndex().then(function (idx) {
      var out = [];
      idx.forEach(function (it) {
        var i = it.n.indexOf(q);
        if (i < 0) return;
        var count = it.n.split(q).length - 1;
        var start = Math.max(0, i - 50), snip = it.s.substr(start, 140);
        out.push({ p: it.p, title: title(it.p, it.t), snip: (start ? "…" : "") + snip + "…", c: count });
      });
      out.sort(function (a, b) { return b.c - a.c; });
      results.hidden = false;
      results.innerHTML = out.length ? out.slice(0, 12).map(function (r) {
        var s = esc(r.snip).replace(new RegExp("(" + q.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + ")", "i"), "<mark>$1</mark>");
        return '<li><a href="' + r.p + '"><b>' + esc(r.title) + "</b><small>" + s + "</small></a></li>";
      }).join("") : '<li class="none">Nothing found. Try a shorter word.</li>';
    });
  }
  var t = null;
  if (input) input.addEventListener("input", function () { drawer.scrollTop = 0; clearTimeout(t); t = setTimeout(run, 180); });

  /* ---------- drawings: tap to see full screen, pinch or double-tap to zoom ---------- */
  var viewer = null;
  function openDrawing(img) {
    var src = img.currentSrc || img.src;
    var full = src.replace(/\.webp(\?.*)?$/, ".full.webp");  // full size, square corners (tools/webperf.py)
    if (!viewer) {
      viewer = document.createElement("div");
      viewer.className = "drawing-viewer";
      viewer.setAttribute("role", "dialog");
      viewer.setAttribute("aria-modal", "true");
      viewer.innerHTML = '<button type="button" class="dv-close" aria-label="Close">&times;</button><div class="dv-stage"><img alt=""></div><p class="dv-hint">Pinch or double-tap to zoom</p>';
      document.body.appendChild(viewer);
      var stage = viewer.querySelector(".dv-stage");
      viewer.querySelector(".dv-close").addEventListener("click", closeDrawing);
      stage.addEventListener("click", function (ev) { if (ev.target === stage) closeDrawing(); });
      var last = 0;
      stage.addEventListener("click", function (ev) {
        if (ev.target.tagName !== "IMG") return;
        var now = Date.now();
        if (now - last < 320) {
          var im = ev.target, r = im.getBoundingClientRect();
          var fx = (ev.clientX - r.left) / r.width, fy = (ev.clientY - r.top) / r.height;
          var zoomed = viewer.classList.toggle("zoomed");
          setTimeout(function () {
            if (zoomed) { stage.scrollLeft = im.offsetWidth * fx - stage.clientWidth / 2; stage.scrollTop = im.offsetHeight * fy - stage.clientHeight / 2; }
          }, 0);
          last = 0;
        } else last = now;
      });
      document.addEventListener("keydown", function (ev) { if (ev.key === "Escape" && viewer.classList.contains("open")) closeDrawing(); });
    }
    var big = viewer.querySelector(".dv-stage img");
    big.src = src;
    big.alt = img.alt || "";
    var pre = new Image();
    pre.onload = function () { if (big.src === src || big.src.indexOf(src) >= 0) big.src = full; };
    pre.src = full;
    viewer.classList.remove("zoomed");
    viewer.classList.add("open");
    document.documentElement.classList.add("viewer-open");
    history.pushState({ drawing: 1 }, "");
  }
  function closeDrawing(fromPop) {
    if (!viewer || !viewer.classList.contains("open")) return;
    viewer.classList.remove("open", "zoomed");
    document.documentElement.classList.remove("viewer-open");
    if (fromPop !== true && history.state && history.state.drawing) history.back();
  }
  addEventListener("popstate", function () { closeDrawing(true); });
  document.addEventListener("click", function (ev) {
    var img = ev.target.closest && ev.target.closest(".normal img.illustration");
    if (img) { ev.preventDefault(); openDrawing(img); }
  });

  /* ---------- read offline (and add to home screen) ---------- */
  if ("serviceWorker" in navigator && location.protocol === "https:") {
    addEventListener("load", function () { navigator.serviceWorker.register("sw.js").catch(function () {}); });
  }
})();

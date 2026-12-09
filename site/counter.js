/* Shows "12,345 Readers Starving the Monster" at the top of the homepage, using GoatCounter's
   public counter (no cookies, no personal data). tools/reader.py bakes in the count at build
   time, because many phone browsers block GoatCounter; this only refreshes it where allowed. Needs "Allow adding visitor
   counts on your website" switched on in GoatCounter's settings; until then,
   or if the count can't load, nothing is shown. */
(function () {
  function show() {
    var el = document.getElementById("sjo-count");
    if (!el) return;
    fetch("https://stopjerkingoff.goatcounter.com/counter/TOTAL.json")
      .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
      .then(function (d) {
        var n = d.count_unique || d.count;
        if (!n) return;
        var baked = Number(el.getAttribute("data-count")) || 0;
        var num = Number(String(n).replace(/\D/g, "")) || n;
        if (num < baked) return;
        el.textContent = num.toLocaleString("en-US") + (num === 1 ? " Reader" : " Readers") + " Starving the Monster";
        el.hidden = false;
      })
      .catch(function () {});
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", show);
  else show();
})();

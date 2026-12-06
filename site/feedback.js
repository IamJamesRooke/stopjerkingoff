/* "Suggest an improvement" at the bottom of every chapter page, folded shut until tapped.
   Suggestions go to a small Cloudflare Worker (worker/feedback-worker.js),
   which files each one as a GitHub Issue marked as untrusted reader input.
   Nothing shows until FEEDBACK_URL is set. */
(function () {
  var FEEDBACK_URL = "https://feedback.stopjerkingoff.com";
  // Cloudflare Turnstile (invisible bot check). Public site key; empty = not used yet.
  var TURNSTILE_SITEKEY = "0x4AAAAAAGiis5OW-y_r1WFR";
  if (!FEEDBACK_URL) return;

  var tsLoading = null;
  function loadTurnstile() {
    if (!TURNSTILE_SITEKEY) return Promise.resolve(null);
    if (tsLoading) return tsLoading;
    tsLoading = new Promise(function (resolve) {
      var s = document.createElement("script");
      s.src = "https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit";
      s.async = true;
      s.onload = function () { resolve(window.turnstile || null); };
      s.onerror = function () { resolve(null); };
      document.head.appendChild(s);
    });
    return tsLoading;
  }

  function addBox() {
    var section = document.querySelector(".page-inner section.normal");
    if (!section || document.getElementById("sjo-feedback")) return;
    var started = Date.now();
    var chapter = (document.title || "").split(" | ")[0];
    var box = document.createElement("details");
    box.id = "sjo-feedback";
    box.innerHTML =
      '<summary>Suggest an improvement</summary>' +
      '<div class="sjo-body">' +
      '<p>Spotted a mistake, or something that didn’t land? Tell us. No account needed, and we don’t collect your name or email.</p>' +
      '<form>' +
      '<textarea name="message" rows="4" maxlength="2000" required placeholder="What should change on this page?"></textarea>' +
      '<input type="text" name="website" tabindex="-1" autocomplete="off" class="sjo-hp" aria-hidden="true">' +
      '<div class="sjo-ts"></div>' +
      '<button type="submit">Send suggestion</button>' +
      '<p class="sjo-status" role="status" hidden></p>' +
      '</form>' +
      '</div>';
    section.appendChild(box);
    var form = box.querySelector("form");
    var status = box.querySelector(".sjo-status");
    var tsToken = "", tsWidget = null;

    function say(text) { status.textContent = text; status.hidden = !text; }

    box.addEventListener("toggle", function () {
      if (!box.open) return;
      loadTurnstile().then(function (ts) {
        if (!ts || tsWidget !== null) return;
        tsWidget = ts.render(box.querySelector(".sjo-ts"), {
          sitekey: TURNSTILE_SITEKEY, appearance: "interaction-only", theme: "auto",
          callback: function (t) { tsToken = t; },
          "expired-callback": function () { tsToken = ""; }
        });
      });
    });

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var msg = form.message.value.trim();
      if (msg.length < 10) { say("Please write a little more."); return; }
      if (TURNSTILE_SITEKEY && !tsToken) { say("One moment, checking you’re not a robot. Then tap Send again."); return; }
      var btn = form.querySelector("button");
      btn.disabled = true; say("Sending…");
      fetch(FEEDBACK_URL, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          message: msg, website: form.website.value, token: tsToken,
          page: location.pathname, chapter: chapter, elapsed: Date.now() - started
        })
      }).then(function (r) {
        if (r.status === 429) throw new Error("busy");
        if (!r.ok) throw new Error(r.status);
        box.querySelector(".sjo-body").innerHTML = '<p class="sjo-thanks">Thank you. Your suggestion was sent.</p>';
      }).catch(function (err) {
        say(err && err.message === "busy"
          ? "Thanks, we’ve had a lot of suggestions from here. Please try again in an hour."
          : "Sorry, that didn’t send. Please try again later.");
        btn.disabled = false;
        if (tsWidget !== null && window.turnstile) { window.turnstile.reset(tsWidget); tsToken = ""; }
      });
    });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", addBox);
  else addBox();
})();

/* Glossary filter (EN + AR). Without JavaScript the full list stays visible and the controls stay hidden. */
(function () {
  "use strict";
  // Accents, Arabic vowel marks and letter variants are ignored, so "cramer" finds "Cramér" and "المقدر" finds "المقدِّر".
  const fold = (text) => String(text).normalize("NFKD").toLowerCase()
    .replace(/[\u0300-\u036f\u064b-\u065f\u0670\u0640]/g, "")
    .replace(/[أإآٱ]/g, "ا").replace(/ى/g, "ي").replace(/ة/g, "ه")
    .replace(/[’'`]/g, "").replace(/[^\p{L}\p{N}]+/gu, " ").trim();
  // The Arabic article is optional in the query: "الوسيط" and "وسيط" find the same term.
  const words = (query) => fold(query).split(" ").filter(Boolean)
    .map((w) => (w.length > 4 && w.startsWith("ال") ? w.slice(2) : w));
  const matches = (query, text) => {
    const t = fold(text);
    return words(query).every((w) => t.includes(w));
  };
  window.esaGlossary = { fold, words, matches };

  const root = document.getElementById("esa-gloss");
  if (!root) return;
  const AR = root.dataset.locale === "ar";
  const $ = (id) => document.getElementById(id);
  const controls = $("esa-gloss-controls"), input = $("esa-gloss-q"), topic = $("esa-gloss-topic");
  const status = $("esa-gloss-status"), reset = $("esa-gloss-reset");
  const sections = Array.from(root.querySelectorAll("[data-topic]")).map((el) => ({
    el, items: Array.from(el.querySelectorAll("dl > div")).map((node) => ({
      node, text: node.querySelector("dt").textContent + " " + (function (dd) { return dd.textContent.slice(0, -dd.querySelector("a").textContent.length); })(node.querySelector("dd"))
    }))
  }));

  function update() {
    let shown = 0;
    for (const s of sections) {
      let here = 0;
      for (const item of s.items) {
        const on = (!topic.value || topic.value === s.el.dataset.topic) && matches(input.value, item.text);
        item.node.hidden = !on;
        if (on) here += 1;
      }
      s.el.hidden = here === 0;
      shown += here;
    }
    status.textContent = shown === 0 ? root.dataset.none
      : AR ? "عدد المصطلحات المعروضة: " + shown
        : shown === 1 ? "1 term shown" : shown + " terms shown";
  }
  function clear() { input.value = ""; topic.value = ""; update(); }

  input.addEventListener("input", update);
  topic.addEventListener("change", update);
  reset.addEventListener("click", () => { clear(); input.focus(); });
  // A link to a term must work even when a filter hides it.
  window.addEventListener("hashchange", () => {
    const target = document.getElementById(decodeURIComponent(location.hash.slice(1)));
    if (target && root.contains(target) && target.closest("[hidden]")) { clear(); target.scrollIntoView(); }
  });
  controls.hidden = false;
  update();
})();

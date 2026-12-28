(function () {
  const input = document.getElementById("site-search");
  const box = document.getElementById("search-results");
  const status = document.getElementById("search-status");
  if (!input || !box || !status) return;
  const AR = document.documentElement.lang === "ar";

  // One index per language. State: idle, loading, ready or error.
  const english = { url: "/en/search.json", state: "idle", pages: [] };
  const arabic = { url: "/ar/search.json", state: "idle", pages: [] };
  const own = AR ? arabic : english;
  let dismissed = false;
  const normalize = (text) => text.normalize("NFKC")
    .replace(/[‘’]/g, "'").replace(/\s+/g, " ").trim().toLowerCase();

  function decodeEntities(text) {
    const decoder = document.createElement("textarea");
    decoder.innerHTML = text;
    return decoder.value;
  }

  function close() {
    dismissed = true;
    box.hidden = true;
    box.replaceChildren();
    status.textContent = "";
  }

  function message(text) {
    const notice = document.createElement("div");
    notice.className = "search-empty";
    notice.textContent = text;
    box.replaceChildren(notice);
    box.hidden = false;
    status.textContent = text;
  }

  function readableSnippet(content, query) {
    // Match against normalized text, while remembering the corresponding
    // display offsets. Original source offsets diverge after whitespace,
    // Unicode compatibility characters and case-fold expansions.
    const display = content.normalize("NFKC").replace(/\s+/g, " ").trim();
    if (!display) return "";

    let folded = "";
    const offsets = [];
    for (let i = 0; i < display.length;) {
      const character = String.fromCodePoint(display.codePointAt(i));
      const lower = character.replace(/[‘’]/g, "'").toLowerCase();
      for (let j = 0; j < lower.length; j++) offsets.push(i);
      folded += lower;
      i += character.length;
    }

    const position = folded.indexOf(query);
    const matchStart = position < 0 ? 0 : offsets[position];
    let start = Math.max(0, matchStart - 50);
    if (start > 0) {
      const nextSpace = display.indexOf(" ", start);
      if (nextSpace > 0 && nextSpace - start < 24) start = nextSpace + 1;
    }
    let end = Math.min(display.length, start + 160);
    if (end < display.length) {
      const wordEnd = display.lastIndexOf(" ", end);
      if (wordEnd > start + 95) end = wordEnd;
    }

    return (start ? "…" : "") + display.slice(start, end) +
      (end < display.length ? "…" : "");
  }

  function search(query) {
    const q = normalize(query);
    if (!q) return close();
    dismissed = false;
    // Arabic letters: the Arabic index. Latin letters: the English index, and on an
    // Arabic page both, because Arabic lessons contain names such as SciPy.
    const wanted = /[\u0600-\u06ff]/.test(q) ? [arabic] : AR ? [arabic, english] : [english];
    const loading = () => message(AR ? "جارٍ تحميل البحث…" : "Loading search…");
    wanted.forEach(load); // starts each download once; no effect afterwards
    if (wanted.some((index) => index.state === "loading")) return loading();
    if (wanted.every((index) => index.state === "error")) return message(AR ? "البحث غير متاح مؤقتًا. يُرجى المحاولة مرة أخرى." : "Search is temporarily unavailable. Please try again.");

    // Favor exact and contiguous matches. Only if a phrase is absent, match
    // every unique query word across title/content, irrespective of word order.
    // Index normalization remains a one-time operation after fetch.
    // Within the same rank, pages in the language of the current page come first.
    const terms = [...new Set(q.split(" ").filter(Boolean))];
    const find = (indexes) => indexes.flatMap((index) => index.pages).map((page) => {
      const title = page.normalizedTitle;
      const content = page.normalizedContent;
      const rank = title === q ? 0 :
        title.startsWith(q) ? 1 :
        title.includes(q) ? 2 :
        terms.length > 1 && terms.every(term => title.includes(term)) ? 3 :
        content.includes(q) ? 4 :
        terms.length > 1 && terms.every(term => title.includes(term) || content.includes(term)) ? 5 : 6;
      return { page, rank, foreign: page.url.startsWith("/ar/") === AR ? 0 : 1 };
    }).filter((match) => match.rank < 6)
      .sort((a, b) => a.rank - b.rank || a.foreign - b.foreign).slice(0, 8);

    let matches = find(wanted);
    if (!matches.length && wanted.length === 1) { // nothing found: try the other language
      const other = wanted[0] === arabic ? english : arabic;
      load(other);
      if (other.state === "loading") return loading();
      matches = find([other]);
    }

    if (!matches.length) return message(AR ? "لم يُعثر على نتائج." : "No results found.");
    box.replaceChildren();
    for (const { page } of matches) {
      const link = document.createElement("a");
      link.className = "search-item";
      link.href = page.url;
      const title = document.createElement("div");
      title.className = "search-title";
      title.textContent = page.title;
      const snippet = document.createElement("div");
      snippet.className = "search-snippet";
      const preferred = page.normalizedContent.includes(q) ? q :
        terms.find(term => page.normalizedContent.includes(term)) || q;
      snippet.textContent = readableSnippet(page.content, preferred);
      link.append(title, snippet);
      box.append(link);
    }
    box.hidden = false;
    status.textContent = AR ? "عدد النتائج المعروضة: " + matches.length : matches.length + (matches.length === 1 ? " result shown." : " results shown.");
  }

  // Search results are ordinary links: retain Tab/Enter semantics while
  // adding arrow-key traversal, including an accessible focus return.
  const visibleLinks = () => box.hidden ? [] : Array.from(box.querySelectorAll("a.search-item"));
  input.addEventListener("input", () => search(input.value));
  input.addEventListener("focus", () => {
    for (const index of [english, arabic]) if (index.state === "error") index.state = "idle"; // a new visit may try again
    load(own);
    search(input.value);
  });
  input.addEventListener("keydown", (event) => {
    if (event.key === "Escape") {
      close();
      return;
    }
    if (event.key === "ArrowDown" || event.key === "ArrowUp") {
      const links = visibleLinks();
      if (!links.length) return;
      event.preventDefault();
      (event.key === "ArrowDown" ? links[0] : links[links.length - 1]).focus();
    }
  });
  box.addEventListener("keydown", (event) => {
    if (event.key === "Escape") {
      input.focus();
      close();
      return;
    }
    if (event.key !== "ArrowUp" && event.key !== "ArrowDown") return;
    const links = visibleLinks();
    const current = links.indexOf(document.activeElement);
    if (current < 0) return;
    event.preventDefault();
    const next = current + (event.key === "ArrowDown" ? 1 : -1);
    // ArrowUp from the first result returns to the query field.
    if (next < 0) {
      input.focus();
    } else {
      links[next % links.length].focus();
    }
  });
  document.addEventListener("click", (event) => {
    if (!box.contains(event.target) && event.target !== input) close();
  });
  document.addEventListener("focusin", (event) => {
    if (!box.contains(event.target) && event.target !== input) close();
  });

  // An index holds the text of every page in one language. It is fetched when a visitor first
  // uses the search field, not on every page view; "no-cache" lets the browser
  // reuse its copy after the server confirms that it is still current.
  async function load(target) {
    if (target.state !== "idle") return;
    target.state = "loading";
    try {
      const response = await fetch(target.url, { cache: "no-cache" });
      if (!response.ok) throw new Error("Search index request failed");
      const index = await response.json();
      if (!Array.isArray(index) || !index.every((page) =>
        typeof page.title === "string" && typeof page.content === "string" &&
        typeof page.url === "string" && page.url.startsWith("/") &&
        !page.url.startsWith("//") && new URL(page.url, location.origin).origin === location.origin)) {
        throw new Error("Invalid search index");
      }
      target.pages = index.map((page) => {
        const title = decodeEntities(page.title);
        const content = decodeEntities(page.content);
        return {
          title, content, url: page.url,
          normalizedTitle: normalize(title),
          normalizedContent: normalize(content)
        };
      });
      target.state = "ready";
    } catch (error) {
      target.state = "error";
    }
    // Re-run the current query, including one entered before the index arrived.
    if (!dismissed) search(input.value);
  }

  // Text typed before this script ran, or restored by the browser.
  if (document.activeElement === input || input.value.trim()) {
    load(own);
    search(input.value);
  }
})();

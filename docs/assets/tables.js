// Sorting for every data table (the Tables pages, and tables in a "data" box on other pages), and a search box on long ones.
document$.subscribe(() => {
  document.querySelectorAll(/\/tables\/./.test(location.pathname) ? ".md-typeset table" : ".md-typeset .data table").forEach((table) => {
    const body = table.tBodies[0];
    if (!table.tHead || !body || table.dataset.ready) return;
    table.dataset.ready = "1";
    const rows = [...body.rows];
    const text = (row, i) => row.cells[i].textContent.trim();
    const number = (s) => (/^[+-]?[\d,]*\.?\d+%?$/.test(s) ? parseFloat(s.replace(/[,%+]/g, "")) : NaN);
    [...table.tHead.rows[0].cells].forEach((head, i) => {
      const button = document.createElement("button");
      button.type = "button";
      button.className = "sort";
      button.append(...head.childNodes);
      head.append(button);
      button.addEventListener("click", () => {
        const down = head.getAttribute("aria-sort") === "ascending";
        head.parentNode.querySelectorAll("th").forEach((h) => h.removeAttribute("aria-sort"));
        head.setAttribute("aria-sort", down ? "descending" : "ascending");
        body.append(...[...rows].sort((a, b) => {
          const x = text(a, i), y = text(b, i), m = number(x), n = number(y);
          if (!x || !y) return !x - !y;
          const order = isNaN(m) || isNaN(n) ? x.localeCompare(y) : m - n;
          return down ? -order : order;
        }));
      });
    });
    if (rows.length < 12) return;
    const box = document.createElement("input");
    const count = document.createElement("span");
    box.type = "search";
    box.placeholder = "Search this table";
    box.setAttribute("aria-label", "Search this table");
    count.setAttribute("role", "status");
    const show = () => {
      const words = box.value.toLowerCase().split(/\s+/).filter(Boolean);
      let shown = 0;
      rows.forEach((row) => {
        const hit = words.every((w) => row.textContent.toLowerCase().includes(w));
        row.hidden = !hit;
        shown += hit;
      });
      count.textContent = `${shown} of ${rows.length} rows`;
    };
    box.addEventListener("input", show);
    const bar = document.createElement("div");
    bar.className = "table-search";
    bar.append(box, count);
    (table.closest(".md-typeset__scrollwrap") || table).before(bar);
    show();
  });
});

// Phones: keep short columns on one line, and pin the first column of tables that scroll sideways.
document$.subscribe(() => {
  const phone = matchMedia("(max-width: 45em)");
  const fit = () => document.querySelectorAll(".md-typeset__scrollwrap table:not(.facts, .holes, .answers)").forEach((table) => {
    const box = table.closest(".md-typeset__scrollwrap");
    if (!table.dataset.sized && table.rows.length && box.clientWidth) {
      table.dataset.sized = "1";
      const columns = table.rows[0].cells.length;
      if (columns > 3 && !table.querySelector("[colspan], [rowspan]")) for (let i = 0; i < columns; i++) {
        const cells = [...table.rows].map((row) => row.cells[i]).filter(Boolean);
        if (cells[0].textContent.trim().length > 24) cells[0].dataset.width = "title";
        const longest = Math.max(...cells.slice(1).map((cell) => cell.textContent.trim().length), 0);
        cells.slice(1).forEach((cell) => { cell.dataset.width = i === 0 && longest > 8 ? "first" : longest > 20 ? "long" : "short"; });
      }
    }
    delete table.dataset.slides;
    if (!phone.matches || box.scrollWidth <= box.clientWidth + 2) return;
    table.dataset.slides = "";
    const first = table.rows[0].cells[0];
    if (first.offsetWidth < box.clientWidth * 0.45 && !table.querySelector("[rowspan]")) table.dataset.slides = "pinned";
  });
  fit();
  phone.onchange = fit;
  document.querySelectorAll(".md-typeset details, .md-typeset .tabbed-set").forEach((part) => ["toggle", "change"].forEach((name) => part.addEventListener(name, () => requestAnimationFrame(fit))));
});

// A second scroll bar on top of every table that's wider than the page.
document$.subscribe(() => document.querySelectorAll(".md-typeset__scrollwrap").forEach((wrap) => {
  if (wrap.dataset.top) return;
  wrap.dataset.top = "1";
  const bar = document.createElement("div");
  const inner = document.createElement("div");
  bar.className = "scroll-top";
  bar.hidden = true;
  bar.setAttribute("aria-hidden", "true");
  bar.tabIndex = -1;
  bar.append(inner);
  wrap.before(bar);
  const fit = () => {
    bar.hidden = wrap.scrollWidth <= wrap.clientWidth + 1;
    inner.style.width = wrap.scrollWidth - wrap.clientWidth + bar.clientWidth + "px";
    bar.scrollLeft = wrap.scrollLeft;
  };
  const follow = (from, to) => from.addEventListener("scroll", () => { if (Math.abs(to.scrollLeft - from.scrollLeft) > 1) to.scrollLeft = from.scrollLeft; }, {passive: true});
  follow(bar, wrap);
  follow(wrap, bar);
  const watch = new ResizeObserver(fit);
  watch.observe(wrap);
  if (wrap.firstElementChild) watch.observe(wrap.firstElementChild);
  fit();
}));

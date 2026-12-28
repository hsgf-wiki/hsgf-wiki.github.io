// Sorting for every data table, and a search box on long ones.
document$.subscribe(() => {
  if (!/\/tables\/./.test(location.pathname)) return;
  document.querySelectorAll(".md-typeset table").forEach((table) => {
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

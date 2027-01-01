// Character Dialogue: once the Character Select grid is out of sight, a strip of its faces stays under the header, with the current golfer marked.
(() => {
  const grid = document.querySelector(".select"), header = document.querySelector(".md-header");
  if (!grid || !header) return;
  const strip = document.createElement("nav"), row = document.createElement("div");
  strip.className = "select-strip";
  strip.setAttribute("aria-label", "Golfers");
  strip.append(row);
  for (const link of grid.querySelectorAll("a")) {
    const copy = link.cloneNode(true);
    copy.title = link.textContent;
    row.append(copy);
  }
  grid.after(strip);
  const links = [...row.children], names = links.map(link => document.getElementById(link.hash.slice(1)));
  let end = names.at(-1);   // the next h2 after the last golfer
  while (end && end.tagName !== "H2") end = end.nextElementSibling;
  let current, waiting;
  const update = () => {
    waiting = false;
    const top = Math.round(header.getBoundingClientRect().bottom), line = top + row.offsetHeight;
    document.documentElement.style.setProperty("--strip", `${line}px`);
    strip.style.top = `${top}px`;
    strip.classList.toggle("on", grid.getBoundingClientRect().bottom < top && (!end || end.getBoundingClientRect().top > line));
    const next = links[names.findLastIndex(name => name.getBoundingClientRect().top < line + 40)];
    if (next === current) return;
    current?.removeAttribute("aria-current");
    current = next;
    current?.setAttribute("aria-current", "true");
    if (current) row.scrollLeft = current.offsetLeft - (row.clientWidth - current.offsetWidth) / 2;
  };
  const soon = () => { if (!waiting) { waiting = true; requestAnimationFrame(update); } };
  addEventListener("scroll", soon, { passive: true });
  addEventListener("resize", soon);
  update();
})();

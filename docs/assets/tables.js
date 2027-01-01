// Player names in Japanese make Firefox and Chrome take English pages for Japanese ones and offer to translate them.
// Browsers judge by the text at the top of the page, so for the first seconds it starts with the menu's English titles, out of sight.
{
  const names = [...new Set([...document.querySelectorAll(".md-nav .md-ellipsis")].map((e) => e.textContent.trim()))].filter((n) => /^[ -~]+$/.test(n));
  const box = document.createElement("div");
  box.ariaHidden = "true";
  box.style.cssText = "position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);pointer-events:none";
  box.textContent = "This page is in English. The names of some players are in Japanese, and they are written the way those players wrote them. " + [...names, ...names.reverse()].join(". ") + ".";
  if (/[\u3040-\u30ff\u4e00-\u9fff]/.test(document.querySelector("article")?.textContent)) {
    document.body.prepend(box);
    addEventListener("load", () => setTimeout(() => box.remove(), 8000));
  }
}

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

// The Leaderboards: a long board only draws its first 100 rows. More appear near the end of the list, and all of them for the browser's own search.
const showRows = (table, all) => {
  const parts = [...table.querySelectorAll("tbody[hidden]")].filter((part) => part.querySelector("tr:not([hidden])"));
  (all ? parts : parts.slice(0, 1)).forEach((part) => { part.hidden = false; });
};
document$.subscribe(() => document.querySelectorAll(".ranking .md-typeset__scrollwrap").forEach((wrap) => {
  if (wrap.dataset.parts || !wrap.querySelector("tbody[hidden]")) return;
  wrap.dataset.parts = "1";
  const table = wrap.querySelector("table");
  wrap.addEventListener("scroll", () => { if (wrap.scrollHeight - wrap.scrollTop - wrap.clientHeight < 1500) showRows(table); }, {passive: true});
}));
addEventListener("keydown", (event) => {
  if ((event.ctrlKey || event.metaKey) && event.key.toLowerCase() === "f") document.querySelectorAll(".ranking table").forEach((table) => showRows(table, true));
});

// The Leaderboards: the scroll bar of the game's ranking screen. The game shows the handle only if there's more to see, and always has at least 7 rows.
document$.subscribe(() => document.querySelectorAll(".ranking:not(.picker) .md-typeset__scrollwrap").forEach((wrap) => {
  if (wrap.dataset.rail) return;
  wrap.dataset.rail = "1";
  const table = wrap.querySelector("table"), body = table.tBodies[0];
  while (body.rows.length < 7 && !wrap.closest(".history")) {
    const blank = body.rows[0].cloneNode(true);
    [...blank.cells].forEach((cell) => cell.replaceChildren());
    blank.setAttribute("aria-hidden", "true");
    body.append(blank);
  }
  const rail = document.createElement("div"), handle = document.createElement("i");
  rail.className = "rail";
  rail.setAttribute("aria-hidden", "true");
  rail.append(handle);
  wrap.after(rail);
  wrap.setAttribute("role", "region");
  wrap.setAttribute("aria-label", "Rankings");
  const room = () => wrap.scrollHeight - wrap.clientHeight;
  const show = () => {
    // The headings stay put while the rows scroll, so each one shows its own part of the picture behind the board.
    const board = wrap.closest(".ranking").getBoundingClientRect(), scale = Math.max(board.width / 640, board.height / 448);
    for (const head of table.tHead.rows[0].cells) {
      const box = head.getBoundingClientRect();
      head.style.backgroundSize = `${640 * scale}px ${448 * scale}px`;
      head.style.backgroundPosition = `${(board.width - 640 * scale) / 2 - box.left + board.left}px ${(board.height - 448 * scale) / 2 - box.top + board.top}px`;
    }
    const travel = rail.clientHeight + 4 - handle.offsetHeight;
    handle.style.top = `${travel * (room() > 0 ? wrap.scrollTop / room() : 0) - 2}px`;
  };
  const fit = () => {
    const head = table.tHead.offsetHeight;
    if (!head) return;
    const row = body.rows[0].offsetHeight;
    rail.style.top = `${wrap.offsetTop + head}px`;
    rail.style.height = `${wrap.clientHeight - head - row / 8}px`;
    handle.hidden = room() <= 1;
    wrap.tabIndex = handle.hidden ? -1 : 0;
    handle.style.height = `${Math.max(24, (rail.offsetHeight * (wrap.clientHeight - head)) / (wrap.scrollHeight - head))}px`;
    show();
  };
  wrap.addEventListener("scroll", show, {passive: true});
  rail.addEventListener("pointerdown", (event) => {
    if (handle.hidden) return;
    event.preventDefault();
    showRows(table, true);
    const box = handle.getBoundingClientRect();
    const grip = event.target === handle ? event.clientY - box.top : box.height / 2;
    const move = (e) => {
      const track = rail.getBoundingClientRect();
      wrap.scrollTop = (room() * (e.clientY - grip - track.top)) / (track.height - box.height);
    };
    rail.setPointerCapture(event.pointerId);
    wrap.style.scrollSnapType = "none";
    move(event);
    rail.addEventListener("pointermove", move);
    rail.addEventListener("lostpointercapture", () => { rail.removeEventListener("pointermove", move); wrap.style.scrollSnapType = ""; }, {once: true});
  });
  const watch = new ResizeObserver(fit);
  watch.observe(wrap);
  watch.observe(table);
}));

// The Leaderboards: a name that's too long for one line gets smaller until it fits. On phones, one that would get
// too small goes on two lines instead, at its reading or a space.
document$.subscribe(() => document.querySelectorAll(".ranking:not(.picker) table").forEach((table) => {
  if (table.dataset.names) return;
  table.dataset.names = "1";
  const prepare = (rows) => rows.map((row) => row.querySelector("td.p")).filter((cell) => cell?.textContent.trim()).map((cell) => {
    const span = document.createElement("span");
    span.append(...cell.childNodes);
    cell.append(span);
    const text = document.createTreeWalker(span, NodeFilter.SHOW_TEXT);
    while (text.nextNode()) {
      const node = text.currentNode, name = node.data, spaces = [...name].flatMap((letter, i) => (letter === " " && i && i < name.length - 1 ? [i] : []));
      const reading = name.trimEnd().endsWith(")") ? name.lastIndexOf(" (") : -1;
      // Without a reading, it's the space closest to the middle.
      const at = reading > 0 ? reading : spaces.sort((a, b) => Math.abs(a - name.length / 2) - Math.abs(b - name.length / 2))[0];
      if (!at) continue;
      const parts = [name.slice(0, at), name.slice(at + 1)].map((part) => Object.assign(document.createElement("span"), { className: "line", textContent: part }));
      node.replaceWith(parts[0], " ", parts[1]);
      break;
    }
    return [cell, span];
  });
  // Only the rows that are shown, and only once each
  const done = new Set();
  let names = [];
  const phone = matchMedia("(max-width: 44.9em)");
  const all = [], fitted = new Map();
  const fit = (again) => {
    if (!table.clientWidth) return;
    const added = [...table.tBodies].filter((part) => !part.hidden).flatMap((part) => {
      const rows = [...part.rows].filter((row) => !row.hidden && !done.has(row));
      rows.forEach((row) => done.add(row));
      return prepare(rows);
    });
    all.push(...added);
    if (again) fitted.clear();
    const width = all.find(([cell]) => cell.clientWidth)?.[0].clientWidth;   // a search can hide the first ones
    // Hidden ones have no width yet, so they wait until they're shown.
    names = all.filter(([cell, span]) => (again || fitted.get(span) !== width) && cell.clientWidth);
    if (!names.length) return;
    names.forEach(([, span]) => fitted.set(span, width));
    names.forEach(([, span]) => { span.style.fontSize = ""; span.classList.remove("two"); });
    const style = getComputedStyle(names[0][0]);
    const room = width - parseFloat(style.paddingLeft) - parseFloat(style.paddingRight), sizes = names.map(() => parseFloat(style.fontSize));
    if (phone.matches) {
      const long = names.map(([, span]) => span.querySelector(".line") && span.offsetWidth * 0.82 > room);
      names.forEach(([, span], i) => { if (long[i]) { span.classList.add("two"); span.style.fontSize = `${sizes[i] *= 0.86}px`; } });
    }
    // Letters don't shrink evenly, so some need a few goes.
    for (let go = 0; go < 8; go++) {
      const wide = names.map(([, span]) => span.offsetWidth);
      if (!wide.some((w) => w > room)) break;
      names.forEach(([, span], i) => { if (wide[i] > room) span.style.fontSize = `${sizes[i] = Math.floor((sizes[i] * (room - 1) * 20) / wide[i]) / 20}px`; });
    }
  };
  new ResizeObserver(() => fit()).observe(table);
  table.addEventListener("rows", () => fit());
  document.fonts.ready.then(() => fit(true));
  // The Japanese letters load when they're first shown, and that can be later, like on another tab.
  const again = () => (table.isConnected ? fit(true) : document.fonts.removeEventListener("loadingdone", again));
  document.fonts.addEventListener("loadingdone", again);
}));

// The Players page, and the course pages with long boards: a search box that takes Japanese names or their readings.
// A course page has one box for all its tabs, and players keep their places.
document$.subscribe(() => {
  const plain = (s) => s.normalize("NFKC").toLowerCase();
  const add = (place, boards, unit) => {
    if (place.dataset.ready) return;
    place.dataset.ready = "1";
    const lists = boards.map((board) => ({
      board,
      rows: [...board.querySelectorAll("tbody tr:not([aria-hidden])")].map((row) => [row, plain(row.querySelector(".p").textContent)]),
    }));
    const bar = document.createElement("div"), box = document.createElement("input"), count = document.createElement("span");
    bar.className = "table-search players";
    box.type = "search";
    box.placeholder = "Search players";
    box.setAttribute("aria-label", "Search players");
    count.setAttribute("role", "status");
    const tally = () => {
      const here = lists.filter(({board}) => board.offsetParent);
      count.textContent = `${here.reduce((n, list) => n + list.shown, 0)} of ${here.reduce((n, list) => n + list.rows.length, 0)} ${unit}`;
    };
    const show = () => {
      const words = plain(box.value).split(/\s+/).filter(Boolean);
      lists.forEach((list) => {
        const {board, rows} = list;
        list.shown = 0;
        rows.forEach(([row, name]) => {
          const hit = words.every((word) => name.includes(word));
          if (row.hidden === hit) row.hidden = !hit;
          list.shown += hit;
        });
        // Only enough parts for the first 100 players. The rest appear on the way down, like without a search.
        let drawn = 0;
        board.querySelectorAll("tbody").forEach((part) => {
          const hits = drawn < 100 ? part.querySelectorAll("tr:not([hidden])").length : 0;
          part.hidden = !hits;
          drawn += hits;
        });
        board.querySelector("table").dispatchEvent(new Event("rows"));
        board.querySelector(".md-typeset__scrollwrap").scrollTop = 0;
      });
      tally();
    };
    box.addEventListener("input", show);
    bar.append(box, count);
    place.before(bar);
    show();
    place.addEventListener("change", () => requestAnimationFrame(tally));   // another tab
  };
  document.querySelectorAll(".ranking[data-search]").forEach((board) => add(board, [board], "players"));
  document.querySelectorAll(".tabbed-set").forEach((tabs) => {
    const boards = [...tabs.querySelectorAll(".ranking")];
    if (boards.some((board) => board.querySelectorAll("tbody tr").length > 50)) add(tabs, boards, "on this tab");
  });
});

// Videos (tools/videos.py): the picture turns into YouTube's player when it's clicked.
document.addEventListener("click", (event) => {
  const card = event.target.closest("a.video");
  if (!card || event.ctrlKey || event.metaKey || event.shiftKey || !event.target.closest(".screen")) return;
  event.preventDefault();
  play(card);
});

function play(card, song) {
  const id = card.dataset.video, frame = document.createElement("iframe");
  const songs = songLinks(id).map(songId), first = Math.max(songs.indexOf(song), 0);
  const order = songs.slice(first).concat(songs.slice(0, first));   // YouTube starts with the first song in this list, not the one in the address
  const address = songs.length ? `${songs[first]}?playlist=${order}&enablejsapi=1&` : id.startsWith("PL") ? `videoseries?list=${id}&` : `${id}?`;
  frame.src = `https://www.youtube-nocookie.com/embed/${address}autoplay=1`;
  frame.title = card.querySelector(".name").textContent;
  frame.allow = "autoplay; encrypted-media; picture-in-picture; fullscreen";
  frame.allowFullscreen = true;
  frame.referrerPolicy = "strict-origin-when-cross-origin";
  card.querySelector(".screen").replaceChildren(frame);
  if (songs.length) {
    mark(songs[first]);
    frame.addEventListener("load", () => frame.contentWindow.postMessage('{"event":"listening"}', "*"));   // ask the player to tell us when the song changes
  }
}

// The tracklist on the Music page is the player's menu. The songs play in the page's order, whatever order the YouTube playlist is in.
const songId = (link) => new URL(link.href).searchParams.get("v");
const songLinks = (list) => [...document.querySelectorAll(`.tracks td a[href*="list=${list}"]`)];
const mark = (song) => document.querySelectorAll(".tracks td a[href*='list=']").forEach((link) => link.closest("tr").classList.toggle("playing", songId(link) === song));
document.addEventListener("click", (event) => {
  const link = event.target.closest(".tracks td a[href*='list=']"), card = document.querySelector(".tracks .jukebox a.video");
  if (!link || !card || event.ctrlKey || event.metaKey || event.shiftKey) return;
  event.preventDefault();
  play(card, songId(link));
});
window.addEventListener("message", (event) => {
  if (!/^https:\/\/www\.youtube(-nocookie)?\.com$/.test(event.origin) || typeof event.data !== "string") return;
  let song;
  try { song = JSON.parse(event.data).info?.videoData?.video_id; } catch { return; }
  if (song && document.querySelector(".tracks .jukebox iframe")) mark(song);
});

// The home page banner: four characters picked at random on every visit, never one from the last visit.
// The list comes from tools/cast.py: each picture's width, then the empty space beside the character in ten rows, left and right.
const CAST = {
  "golfers/us-allan": [0.86,[70,24,20,17,20,20,11,11,12,9],[9,0,1,9,14,20,25,31,35,38]],
  "golfers/us-brad": [1.34,[67,51,51,56,49,57,19,5,1,8],[13,1,1,12,19,26,29,33,33,32]],
  "golfers/us-chaos": [1.27,[49,49,51,51,51,28,15,1,0,2],[65,51,44,39,38,5,0,0,3,7]],
  "golfers/us-emma": [0.97,[14,5,7,2,0,8,18,24,21,13],[24,16,14,6,2,0,16,19,40,43]],
  "golfers/us-falcon": [0.95,[47,43,42,42,37,27,1,0,42,38],[7,5,4,5,5,10,3,0,4,2]],
  "golfers/us-hubert": [1.51,[9,0,0,6,11,15,17,12,7,7],[94,93,82,85,92,80,57,0,4,20]],
  "golfers/us-jak": [0.97,[8,13,21,7,6,10,8,4,0,20],[34,1,8,29,31,22,10,7,10,43]],
  "golfers/us-kamala": [0.66,[25,21,19,19,1,0,2,4,8,13],[4,1,0,4,6,13,9,9,9,14]],
  "golfers/us-lin": [1.27,[2,1,6,12,23,30,39,45,48,45],[1,0,4,10,22,30,39,47,51,48]],
  "golfers/us-louise": [0.74,[24,13,6,6,11,12,1,0,0,6],[21,19,4,3,10,11,1,0,0,8]],
  "golfers/us-maya": [0.83,[57,19,10,6,6,11,13,25,17,17],[4,0,0,3,5,6,8,8,7,1]],
  "golfers/us-mel": [1.42,[61,53,9,2,0,2,4,39,37,37],[59,51,9,3,0,1,2,37,42,39]],
  "golfers/us-mike": [0.65,[23,13,9,9,13,12,9,6,5,6],[10,11,15,14,16,19,1,0,1,5]],
  "golfers/us-misaki": [0.65,[27,13,12,12,12,14,1,0,2,23],[15,12,8,6,6,8,8,7,6,6]],
  "golfers/us-phoebe": [0.99,[68,6,1,4,4,37,42,48,50,45],[3,1,2,13,19,20,24,15,14,18]],
  "golfers/us-ratchet": [1.42,[49,15,3,0,5,34,65,75,78,80],[9,10,14,22,28,30,19,15,6,1]],
  "golfers/us-regis": [0.69,[21,12,8,8,8,6,6,3,1,0],[9,7,7,6,6,8,1,1,18,15]],
  "golfers/us-renee": [1.12,[14,6,4,3,4,7,14,15,3,0],[76,68,65,64,64,63,57,53,47,37]],
  "golfers/us-sam": [0.79,[12,12,12,15,19,20,19,15,13,12],[9,8,10,10,15,17,14,7,7,7]],
  "golfers/us-t-bone": [0.69,[20,19,11,17,13,3,0,0,1,12],[18,16,9,14,11,3,0,0,1,8]],
  "golfers/us-tiffany": [0.93,[1,0,3,8,14,20,20,19,17,5],[51,45,10,1,4,14,19,40,37,36]],
  "golfers/us-toni": [0.74,[18,17,16,16,18,14,7,2,0,0],[19,17,17,18,1,0,1,4,19,19]],
  "golfers/us-z": [1.12,[35,30,30,33,10,6,5,4,1,0],[39,35,35,37,16,10,7,5,4,0]],
  "golfers/us-zeus": [1.1,[22,19,18,18,24,22,10,4,2,0],[5,2,0,5,9,16,35,32,31,26]],
  "caddies/us-amy": [1.19,[25,17,15,15,17,20,28,28,28,25],[3,0,3,16,29,35,36,44,47,43]],
  "caddies/us-bertha": [1.18,[33,24,20,19,20,24,36,32,27,21],[25,18,17,18,19,26,24,0,0,4]],
  "caddies/us-clank": [0.98,[1,1,6,12,24,29,31,34,33,34],[39,31,27,25,25,26,23,19,8,3]],
  "caddies/us-daxter": [0.82,[28,19,11,11,10,11,18,12,12,10],[25,25,27,28,28,35,40,36,36,38]],
  "caddies/us-greg": [1.0,[27,25,22,22,9,1,1,6,27,23],[42,38,35,35,38,27,12,7,3,0]],
  "caddies/us-kayla": [1.18,[8,1,0,3,10,22,33,37,34,25],[46,27,13,1,0,17,20,12,10,12]],
  "caddies/us-kaz": [1.02,[25,1,0,1,3,5,16,22,25,23],[25,2,0,1,2,6,17,23,27,26]],
  "caddies/us-mochi": [0.91,[46,0,0,4,18,22,29,36,36,53],[29,4,4,0,0,0,3,4,25,28]],
  "caddies/us-simon": [0.84,[7,7,6,6,12,0,1,3,5,6],[31,30,25,25,1,0,2,24,30,32]],
  "caddies/us-sophie": [0.61,[8,2,2,4,7,9,7,0,1,1],[10,5,0,2,8,14,22,15,9,4]],
  "golfers/jp-aya": [0.84,[6,0,6,9,13,15,19,25,23,17],[18,1,0,0,1,9,7,8,20,25]],
  "golfers/jp-cougar": [0.84,[1,0,4,7,13,18,26,27,28,25],[16,8,7,7,8,11,18,1,3,22]],
  "golfers/jp-garuda": [0.78,[14,14,0,1,7,10,11,18,18,18],[16,12,11,11,11,15,9,6,5,5]],
  "golfers/jp-gloria": [0.81,[22,18,16,15,4,4,16,10,2,0],[20,17,15,15,18,12,14,13,1,0]],
  "golfers/jp-gonzou": [0.78,[42,23,19,17,13,15,21,3,0,8],[33,19,15,15,11,11,19,16,12,9]],
  "golfers/jp-hitomi": [0.98,[23,18,20,20,20,23,25,24,21,4],[27,23,25,23,23,26,28,27,23,6]],
  "golfers/jp-kazuma": [0.82,[5,1,0,3,4,14,14,6,4,1],[33,5,3,0,1,10,22,21,19,16]],
  "golfers/jp-leila": [1.01,[8,3,0,0,3,5,10,8,7,7],[46,42,41,1,0,5,32,54,54,54]],
  "golfers/jp-nanako": [1.11,[38,33,28,25,24,24,25,30,21,16],[53,45,36,30,27,27,30,31,32,29]],
  "golfers/jp-purin": [1.18,[31,18,18,22,3,0,3,10,23,32],[26,24,7,1,0,18,8,8,17,32]],
  "golfers/jp-rin": [0.73,[12,6,6,7,9,11,19,15,12,11],[16,8,8,9,9,11,13,1,0,3]],
  "golfers/jp-rose": [1.21,[37,32,30,30,32,39,42,38,33,12],[38,32,32,32,34,40,42,38,34,10]],
  "golfers/jp-shark": [0.96,[35,25,22,19,18,18,21,18,15,3],[25,18,13,13,13,14,17,23,25,19]],
  "golfers/jp-suzuki": [0.88,[24,15,13,11,11,6,0,0,4,6],[23,19,18,17,18,6,0,0,0,0]],
  "golfers/jp-sylvia": [0.95,[30,25,20,19,21,0,1,1,27,27],[30,23,23,23,23,27,20,23,8,0]],
  "golfers/jp-vader": [1.21,[35,31,30,31,33,26,14,6,4,1],[44,39,39,39,39,25,15,9,7,2]],
  "caddies/jp-aimi": [1.19,[25,17,15,15,17,20,28,28,28,25],[3,0,3,16,29,35,36,44,47,43]],
  "caddies/jp-gantetsu": [1.02,[25,1,0,2,3,5,16,22,25,23],[25,2,0,1,2,5,17,23,27,26]],
  "caddies/jp-mari": [1.04,[28,23,23,24,1,0,1,21,38,37],[1,0,2,10,18,29,32,33,29,29]],
  "caddies/jp-obaa": [1.01,[44,31,26,18,18,20,26,23,21,18],[25,25,0,1,4,7,7,14,18,15]],
  "caddies/jp-ozzie": [0.84,[7,7,6,6,11,0,1,3,6,6],[31,31,26,15,1,0,2,24,30,33]],
  "caddies/jp-pipo-monkey": [0.94,[19,12,5,5,8,13,21,30,24,17],[19,18,12,11,11,16,21,23,33,27]],
  "caddies/jp-sandy": [0.85,[22,0,0,15,20,21,24,29,24,22],[21,1,1,15,20,24,27,32,27,24]],
  "caddies/jp-yumippe": [1.23,[22,8,5,0,0,8,23,34,45,44],[50,46,43,44,50,34,17,5,0,2]]};
// The same person in two versions of the game never stands next to themselves.
const SAME = {"caddies/jp-aimi": "caddies/us-amy", "caddies/jp-gantetsu": "caddies/us-kaz", "caddies/jp-ozzie": "caddies/us-simon", "caddies/jp-yumippe": "caddies/us-kayla"};
// How far apart two characters look when their pictures touch: half the closest point, half the average over the rows.
function apart(a, b) {
  const gaps = CAST[a][2].map((r, i) => (r + Math.min(...CAST[b][1].slice(Math.max(0, i - 1), i + 2))) / 100);
  const near = Math.min(...gaps);
  return {near, look: near / 2 + gaps.reduce((s, g) => s + Math.min(g, near + .4), 0) / gaps.length / 2};
}
// The space to put between the pictures, in picture heights, so the characters are evenly spread over the room there is.
// A wide set is drawn a little smaller. Returns nothing if it still doesn't fit, so nobody reaches the text or the edge of a phone.
function spread(set, room) {
  const pairs = set.slice(1).map((n, i) => apart(set[i], n));
  const wide = set.reduce((s, n) => s + CAST[n][0], 0);
  const at = (look) => pairs.map((p) => Math.max(look - p.look, .03 - p.near));
  for (let look = .32; look >= .16; look -= .01) {
    const m = at(look), size = Math.min(1, room / (wide + m.reduce((s, x) => s + x, 0)));
    if (size === 1 || (look < .17 && size > .8)) return {m, size};
  }
}
const read = () => { try { return localStorage.getItem("cast"); } catch { return ""; } };
function cast(box) {
  const last = (read() || "").split(" ");
  const names = Object.keys(CAST).filter((n) => !last.includes(n));
  let set, wide, phone;
  do {
    set = [...names].sort(() => Math.random() - .5).slice(0, 4);
    wide = spread(set, 3.7);
    phone = spread([set[0], set[2], set[3]], 2.8);          // phones leave out the second one
  } while (!wide || !phone || new Set(set.map((n) => SAME[n] || n)).size < 4);
  try { localStorage.setItem("cast", set.join(" ")); } catch {}
  const title = (n) => n.split("/")[1].slice(3).split("-").map((w) => w[0].toUpperCase() + w.slice(1)).join(n.endsWith("t-bone") ? "-" : " ");
  const space = [[0, 0], [wide.m[0], 0], [wide.m[1], phone.m[0]], [wide.m[2], phone.m[1]]];
  box.style.cssText = `--size:${wide.size.toFixed(3)};--size-phone:${phone.size.toFixed(3)}`;
  box.innerHTML = set.map((n, i) => `<img src="assets/img/${n}.webp" alt="${title(n)}" style="--gap:${space[i][0].toFixed(3)};--gap-phone:${space[i][1].toFixed(3)}">`).join("");
}

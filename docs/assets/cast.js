// The home page banner: four characters picked at random on every visit, never one from the last visit.
// The numbers are each picture's width divided by its height. Sets that would reach the text, or be cut off on a phone, aren't used.
const CAST = {"golfers/us-allan": 0.86,
  "golfers/us-brad": 1.34,
  "golfers/us-chaos": 1.27,
  "golfers/us-emma": 0.97,
  "golfers/us-falcon": 0.95,
  "golfers/us-hubert": 1.51,
  "golfers/us-jak": 0.97,
  "golfers/us-kamala": 0.66,
  "golfers/us-lin": 1.27,
  "golfers/us-louise": 0.74,
  "golfers/us-maya": 0.83,
  "golfers/us-mel": 1.42,
  "golfers/us-mike": 0.65,
  "golfers/us-misaki": 0.65,
  "golfers/us-phoebe": 0.99,
  "golfers/us-ratchet": 1.42,
  "golfers/us-regis": 0.69,
  "golfers/us-renee": 1.12,
  "golfers/us-sam": 0.79,
  "golfers/us-t-bone": 0.69,
  "golfers/us-tiffany": 0.93,
  "golfers/us-toni": 0.74,
  "golfers/us-z": 1.12,
  "golfers/us-zeus": 1.1,
  "caddies/us-amy": 1.19,
  "caddies/us-bertha": 1.18,
  "caddies/us-clank": 0.98,
  "caddies/us-daxter": 0.82,
  "caddies/us-greg": 1.0,
  "caddies/us-kayla": 1.18,
  "caddies/us-kaz": 1.02,
  "caddies/us-mochi": 0.91,
  "caddies/us-simon": 0.84,
  "caddies/us-sophie": 0.61,
  "golfers/jp-aya": 0.84,
  "golfers/jp-cougar": 0.84,
  "golfers/jp-garuda": 0.78,
  "golfers/jp-gloria": 0.81,
  "golfers/jp-gonzou": 0.78,
  "golfers/jp-hitomi": 0.98,
  "golfers/jp-kazuma": 0.82,
  "golfers/jp-leila": 1.01,
  "golfers/jp-nanako": 1.11,
  "golfers/jp-purin": 1.18,
  "golfers/jp-rin": 0.73,
  "golfers/jp-rose": 1.21,
  "golfers/jp-shark": 0.96,
  "golfers/jp-suzuki": 0.88,
  "golfers/jp-sylvia": 0.95,
  "golfers/jp-vader": 1.21,
  "caddies/jp-aimi": 1.19,
  "caddies/jp-gantetsu": 1.02,
  "caddies/jp-mari": 1.04,
  "caddies/jp-obaa": 1.01,
  "caddies/jp-ozzie": 0.84,
  "caddies/jp-pipo-monkey": 0.94,
  "caddies/jp-sandy": 0.85,
  "caddies/jp-yumippe": 1.23};
const read = () => { try { return localStorage.getItem("cast"); } catch { return ""; } };
function cast(box) {
  const last = (read() || "").split(" ");
  const names = Object.keys(CAST).filter((n) => !last.includes(n));
  let set, wide, phone;
  do {
    set = [...names].sort(() => Math.random() - .5).slice(0, 4);
    const w = set.map((n) => CAST[n]);
    wide = w[0] + w[1] + w[2] + w[3]; phone = wide - w[1];
  } while (wide > 3.75 || phone > 2.85);
  try { localStorage.setItem("cast", set.join(" ")); } catch {}
  const title = (n) => n.split("/")[1].slice(3).split("-").map((w) => w[0].toUpperCase() + w.slice(1)).join(n.endsWith("t-bone") ? "-" : " ");
  box.innerHTML = set.map((n) => `<img src="assets/img/${n}.webp" alt="${title(n)}">`).join("");
}

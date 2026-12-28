#!/usr/bin/env bash
# Small see-through copies of the archive's hole maps, for the course pages.
# Usage: nix shell nixpkgs#imagemagick -c tools/make_maps.sh "<archive folder>"
set -euo pipefail
out=$(cd "$(dirname "$0")/.." && pwd)/docs/assets/img/maps
mkdir -p "$out"
for folder in "$1"/10-height-maps/course??\ -\ *; do
  course=$(basename "$folder"); course=${course:6:2}
  for file in "$folder"/*_h??\ -\ map.png; do
    hole=${file%% - map.png}; hole=${hole: -2}
    [ "$hole" = 00 ] && continue  # a stand-in, not a hole
    while [ "$(jobs -rp | wc -l)" -ge 6 ]; do wait -n; done
    magick "$file" -fuzz 3% -transparent 'rgb(38,40,44)' -trim +repage -resize 260x380 -quality 72 "$out/$course-$hole.webp" &
  done
done
wait

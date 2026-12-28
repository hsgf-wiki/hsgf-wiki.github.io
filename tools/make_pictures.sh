#!/usr/bin/env bash
# Make the small web copies of the archive's pictures in docs/assets/img.
# Usage: nix shell nixpkgs#imagemagick -c tools/make_pictures.sh "<archive folder>"
# Only needed when a picture changes; the results are committed.
set -euo pipefail
archive=$1
out=$(cd "$(dirname "$0")/.." && pwd)/docs/assets/img
mkdir -p "$out"/{courses,misc}
walls=$archive/02-images/menu/bmp/wall
art="$archive/15-history/box art and ads"
job() { while [ "$(jobs -rp | wc -l)" -ge 6 ]; do wait -n; done; "$@" & }

# Course paintings: wallpapers 16 to 28 are courses 1 to 13. Minigolf has no painting, so use its photos.
for n in $(seq 1 13); do
  job magick "$walls/$((n + 15)).png" -alpha off -resize 640x480! -quality 78 "$out/courses/$(printf %02d "$n").webp"
done
job magick "$walls/crs14.png" -alpha off -resize 640x480! -quality 78 "$out/courses/14.webp"
job magick "$walls/crs15.png" -alpha off -resize 640x480! -quality 78 "$out/courses/15.webp"

# The blank wooden sign from the main menu, behind the top tabs
job magick "$archive/02-images/menu2/top_guide.png" -alpha off -quality 88 "$out/misc/menu-sign.webp"

job magick "$archive/13-info/early builds/early allan.png" -resize 1100x -quality 82 "$out/misc/early-allan.webp"
job magick "$archive/13-info/early builds/jak 2 outfit.png" -resize 1000x -quality 82 "$out/misc/jak-2-outfit.webp"
job magick "$art/covers/USA Greatest Hits SCUS-97515 - front (small).jpg" -colorspace sRGB -resize x520 -quality 80 "$out/misc/cover-usa-greatest-hits.webp"
job magick "$art/covers/Japan SCPS-15059 - front.jpg" -colorspace sRGB -resize x520 -quality 80 "$out/misc/cover-japan.webp"
job magick "$art/covers/Europe SCES-52582 - UK front.jpg" -colorspace sRGB -resize x520 -quality 80 "$out/misc/cover-europe.webp"
for name in aimi gantetsu yumippe; do
  file=$(ls "$art/official art/wallpapers/4_$name-a_"*.jpg | tail -1)
  job magick "$file" -colorspace sRGB -resize 480x -quality 78 "$out/misc/wallpaper-$name.webp"
done
wait

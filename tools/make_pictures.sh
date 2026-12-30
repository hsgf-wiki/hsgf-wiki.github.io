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

# Course paintings: wallpapers 16 to 28 are courses 1 to 13, but 22 is Wild Green (8) and 23 is Day Dream (7). Minigolf has no painting, so use its photos.
for n in $(seq 1 13); do
  wall=$((n + 15)); case $n in 7) wall=23 ;; 8) wall=22 ;; esac
  job magick "$walls/$wall.png" -alpha off -resize 640x480! -quality 78 "$out/courses/$(printf %02d "$n").webp"
done
job magick "$walls/crs14.png" -alpha off -resize 640x480! -quality 78 "$out/courses/14.webp"
job magick "$walls/crs15.png" -alpha off -resize 640x480! -quality 78 "$out/courses/15.webp"
# The homepage's backgrounds: wallpapers 1 to 15, the ones that aren't courses
mkdir -p "$out/walls"
for n in $(seq -w 1 15); do
  job magick "$walls/$n.png" -alpha off -resize 640x480! -quality 78 "$out/walls/$n.webp"
done
mkdir -p "$out/loading"
job magick "$walls/l03.png" -alpha off -resize 640x480! -quality 78 "$out/loading/tip.webp"
job magick "$walls/l56.png" -alpha off -resize 640x480! -quality 78 "$out/loading/tournament.webp"
job magick "$walls/l42.png" -alpha off -resize 640x480! -quality 78 "$out/loading/course.webp"
wait
# Small copies for the Wallpapers page
for folder in walls courses loading; do
  mkdir -p "$out/$folder/small"
  for f in "$out/$folder"/*.webp; do case $f in *courses/1[45].webp) continue ;; esac; job magick "$f" -resize 320x240! -quality 75 "$out/$folder/small/$(basename "$f")"; done
done

job magick "$archive/13-info/early builds/early allan.png" -resize 1100x -quality 82 "$out/misc/early-allan.webp"
job magick "$archive/13-info/early builds/jak 2 outfit.png" -resize 1000x -quality 82 "$out/misc/jak-2-outfit.webp"
job magick "$art/covers/USA Greatest Hits SCUS-97515 - front (small).jpg" -colorspace sRGB -resize x520 -quality 80 "$out/misc/cover-usa-greatest-hits.webp"
job magick "$art/covers/Japan SCPS-15059 - front.jpg" -colorspace sRGB -resize x520 -quality 80 "$out/misc/cover-japan.webp"
wait

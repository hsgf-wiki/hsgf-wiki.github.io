#!/usr/bin/env bash
# Close-ups of every golfer and caddie from the Items menu, in docs/assets/img/{golfers,caddies}.
# Usage: nix shell nixpkgs#{imagemagick,realesrgan-ncnn-vulkan} -c tools/make_cast.sh "<archive folder>" "<sheets>"
# <sheets>/jp and <sheets>/eu hold item_04 (caddies), item_05 and item_06 (golfers) from the other discs
# (Japan: MENU/M_MENU1/MENU19.XB, Europe: MENU1/ITEM0.XB0). Korea's are identical to Europe's.
# The originals are 128 pixels wide, so they are enlarged with Real-ESRGAN. Without a GPU, point
# VK_ICD_FILENAMES at Mesa's lvp_icd file.
set -euo pipefail
us=$1/02-images/menu/2D
sheets=$2
out=$(cd "$(dirname "$0")/.." && pwd)/docs/assets/img
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
mkdir -p "$tmp"/{color,alpha,big} "$out"/{golfers,caddies}
job() { while [ "$(jobs -rp | wc -l)" -ge 6 ]; do wait -n; done; "$@" & }

cut() { # sheet, cell, output name: keep the figure, drop the cast shadow, spread its colors past the edge
  magick "$1" -crop 128x144+$(($2 % 4 * 128))+$(($2 / 4 * 144)) +repage -channel A -level 62%,95% +channel \
    \( +clone -alpha extract -write "$tmp/alpha/$3.png" +delete \) \
    \( -clone 0 -blur 0x1 \) \( -clone 0 -blur 0x3 \) \( -clone 0 -blur 0x9 \) \
    \( -clone 3 -clone 2 -composite -clone 1 -composite -clone 0 -composite \) -delete 0--2 \
    -background '#777' -alpha remove -alpha off "PNG24:$tmp/color/$3.png"
}
cast() { # folder, prefix, sheet folder, first sheet, names
  local folder=$1 prefix=$2 from=$3 sheet=$4 n=0; shift 4
  for name in "$@"; do
    [ "$name" = - ] || job cut "$from/item_0$((sheet + n / 12)).png" $((n % 12)) "$folder $prefix-$name"
    n=$((n + 1))
  done
}
finish() { # name: head and upper body
  local share=60
  case $1 in *mochi) share=100 ;; *chaos | *bronson | *emma | *purin | *regis | *doggie | *kayla | *yumippe | *butch | *clank) share=72 ;; esac
  magick "$tmp/big/$1.png" \( "$tmp/alpha/$1.png" -filter Gaussian -resize 400% -blur 0x3 -level 40%,68% \) \
    -compose CopyOpacity -composite -trim +repage -gravity north -crop "100x$share%+0+0" +repage \
    -resize '460x400>' -quality 82 "$out/${1% *}/${1#* }.webp"
}
cast golfers us "$us" 5 phoebe mike emma sam misaki brad chaos regis maya falcon renee z mel allan tiffany kamala toni t-bone lin louise zeus hubert ratchet jak
cast golfers jp "$sheets/jp" 5 aya kazuma purin musashi sakura garuda bronson doggie marion falcon nina z suzuki hitomi sylvia leila cougar vader nanako gonzou shark gloria rin rose
cast golfers eu "$sheets/eu" 5 - - - - - - - - - - - - - jak ratchet
cast caddies us "$us" 4 amy bertha kayla greg simon sophie kaz mochi clank daxter
cast caddies jp "$sheets/jp" 4 mari aimi yumippe sean ozzie sandy gantetsu butch obaa pipo-monkey
cast caddies eu "$sheets/eu" 4 - - - - - - - daxter clank
wait
models=$(dirname "$(readlink -f "$(command -v realesrgan-ncnn-vulkan)")")/../share/models
nice realesrgan-ncnn-vulkan -i "$tmp/color" -o "$tmp/big" -n realesr-animevideov3 -s 4 -m "$models" -j 1:2:1 2>/dev/null
for file in "$tmp"/big/*.png; do job finish "$(basename "$file" .png)"; done
wait

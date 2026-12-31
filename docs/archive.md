# The Archive

<!-- cards -->
<div class="banner" style="--course: url(../assets/img/courses/01.webp)"><p>Music, voices, models, courses and research, all pulled out of the game by fans.</p><img src="../assets/img/caddies/us-simon.webp" alt="" loading="lazy"></div>

<div class="cards picks">
<a class="card button pick" href="../changelog/"><img src="../assets/img/items/hsg-rules.webp" alt="" loading="lazy" class="cut"><strong>Changelog</strong><span>What each version of the archive added</span></a>
<a class="card button pick" href="../game/music/"><img src="../assets/img/items/hsg-cd-music.webp" alt="" loading="lazy" class="cut"><strong>Music</strong><span>What the soundfonts have in them</span></a>
<a class="card button pick" href="../game/typefaces/"><img src="../assets/img/typefaces/score-calls-game.webp" alt="" loading="lazy" class="sign"><strong>Typefaces</strong><span>See all the fonts</span></a>
<a class="card button pick" href="../game/cutscenes/"><img src="../assets/img/shots/clap-hanz.webp" alt="" loading="lazy" class="photo"><strong>Cutscenes</strong><span>The movies in folder 07</span></a>
</div>
<!-- /cards -->

A fan archive of everything pulled out of the North American version of Hot Shots Golf Fore!, plus notes on how the game works. The newest version is **1.6 (Dec 30, 2026)**.

<div class="folders" markdown>

## What's in Each Folder

### Sound

| Folder | What's in it |
| --- | --- |
| `01-audio-wav` | All the [music](game/music.md), voices and sound effects as WAV files. Voice lines are sorted by [caddie](game/caddies.md) and [golfer](game/golfers.md), and named with what they say. |

The music folder also has the soundtrack as tagged FLAC files, every song as a MIDI file with its own SoundFont, and two SoundFonts with instruments from the whole game.

### Pictures and Video

| Folder | What's in it |
| --- | --- |
| `02-images` | About 31,000 textures and 2D graphics |
| `02-alpha-images` | 200 pictures from the May 2004 alpha that differ from the final game |
| `02-beta-images` | Pictures from three betas that differ from the final games |
| `04-caddie-portraits` | Every caddie |
| `05-golfer-portraits` | Every golfer |
| `06-creature-portraits` | The [animals and creatures](game/creatures.md) on the courses |
| `07-cutscenes` | The opening, the credits and two Minna no Golf Online promos. [Watch them here](game/cutscenes.md) |
| `10-height-maps` | A color map and an elevation map of every hole |
| `16-typefaces` | Eleven fonts based on the game's lettering. [See them here](game/typefaces.md) |

### 3D

| Folder | What's in it |
| --- | --- |
| `03-models` | Characters in every outfit and color, plus trees, buildings, clubs, carts and flags |
| `03-alpha-models` | Models from the May 2004 alpha, such as the first Allan and 19 characters from Minna no Golf Online |
| `08-animations` | Every animation, as 3D models and GIFs, with the game's camera moves |
| `11-courses` | Every course rebuilt in 3D, one hole at a time or all together |

### Text and Research

| Folder | What's in it |
| --- | --- |
| `12-game-text` | All the text in the game, with the Japanese parts translated |
| `12-alpha-game-text` | The text from the May 2004 alpha |
| `12-beta-game-text` | The text from three betas |
| `13-info` | Guides, number tables and [cheat files](codes.md). Nearly all of it is on this wiki, under [Guides](guides/index.md) and [Game](game/index.md) |
| `15-history` | Release dates, reviews, videos, records, credits and [box art](history/box-art.md). Most of it is under [History](history/index.md) |

Two things are only in the archive: **Play Your Best Round**, a 32-page picture guide in `13-info`, and Sony's 2005 press disc files in `15-history`.

### Mods and Tools

| Folder | What's in it |
| --- | --- |
| `14-mods` | [Mods](mods/index.md) for your own copy of the game: Sly Cooper, and Minna no Golf 4 in English |
| `09-game-data` | Raw game files, kept for reference |
| `xb-tools` | The Python tools that extracted and converted everything |

</div>

## Before You Start

- **Keep the folders as they are.** The 3D courses use files from `02-images`, `03-models` and `11-courses`, so moving or renaming those breaks them.
- **Unzip in place.** `02-images` and `03-models` come as zip files. Extract them next to the other folders. If your download arrives as several zip files, extract them all into the same folder.
- **Some names are guesses.** They're marked "(likely)" or "(guess)". Computer speech recognition typed out most voice lines, so some are wrong. The caddies' lines for normal golf were corrected by ear.

Found a mistake? Post it in #hsgf-archive on the Hot Shots Golf Discord, or see [Contact](contact.md).

## How to Open the 3D Files

Sounds, pictures and videos open in any program. For the 3D files (`.gltf`), use [Blender](https://www.blender.org/), which is free.

1. Choose **File > Import > glTF 2.0** and pick a file. For courses, start with a single hole, because the "all holes" files are big.
2. Switch to **Material Preview** (the third sphere, top right) to see the textures.
3. If you see lots of thin dashed lines, turn off **Viewport Overlays > Relationship Lines**.

Characters have more to look at:

- **Facial expressions:** look under **Object Data > Shape Keys**.
- **Animations:** open a **Dope Sheet**, switch it to **Action Editor**, and pick one from the list.
- **Game cameras:** in a golfer file, select a camera such as `ga_bi_r00 Camera01` and press Ctrl + Numpad 0.

Windows 3D Viewer opens single models, but not the courses.

## Good to Know

- Three caddies have short names in the files: `pon` is Mochi, `dax` is Daxter and `kay` is Kayla.
- One score jingle, `j_06`, is empty and never used. It was most likely meant for a double bogey, which shares `j_07` with everything worse.
- Some models had shapes the game never draws, such as collision boxes. They were taken out of these copies.

Not affiliated with Sony or Clap Hanz, who own the game and everything in it. The archive is for preservation and fan interest, and has no game disc or playable game.

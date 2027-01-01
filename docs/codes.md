# PCSX2 Codes

<!-- cards -->
<div class="banner" style="--course: url(../assets/img/courses/08.webp)"><p>Cheat codes and fixes for the PCSX2 emulator.</p><img src="../assets/img/golfers/us-louise.webp" alt="" loading="lazy"></div>

<div class="cards picks">
<a class="card button pick" href="#gallery-freeze-fix"><img src="../assets/img/shots/gallery.webp" alt="" loading="lazy" class="photo"><strong>Gallery Freeze Fix</strong><span>Stops rounds freezing on Now Loading</span></a>
<a class="card button pick" href="#hardware-renderer-dark-bar-fix"><img src="../assets/img/shots/meter.webp" alt="" loading="lazy" class="photo"><strong>Dark Bar Fix</strong><span>Fixes the dark shot meter</span></a>
<a class="card button pick" href="#wind-up-to-255"><img src="../assets/img/shots/wind-64.webp" alt="" loading="lazy" class="photo"><strong>Wind Up to 255</strong><span>A 9 can become as much as 255</span></a>
<a class="card button pick" href="#chip-in-bonus-over-300-points"><img src="../assets/img/shots/opening-europe.webp" alt="" loading="lazy" class="photo"><strong>Chip-In Bonus</strong><span>Goes past 300 points</span></a>
<a class="card button pick" href="#minigolf-points-no-50-or-5-limit"><img src="../assets/img/courses/14.webp" alt="" loading="lazy" class="photo"><strong>Minigolf Points</strong><span>No 50 or -5 limit</span></a>
<a class="card button pick" href="#copy-victory-poses-in-replays"><img src="../assets/img/items/extra-pose-cam.webp" alt="" loading="lazy" class="cut"><strong>Copy Victory Poses</strong><span>Japan&#x27;s replay trick</span></a>
<a class="card button pick" href="#sam-and-hubert-near-hole-lines"><img src="../assets/img/golfers/us-sam.webp" alt="" loading="lazy" class="cut"><strong>Sam and Hubert Lines</strong><span>Brings back an unused voice line</span></a>
<a class="card button pick" href="#give-me-some-sugar-caddies-only"><img src="../assets/img/caddies/us-bertha.webp" alt="" loading="lazy" class="cut"><strong>Give Me Some Sugar</strong><span>Every caddie says the same thing</span></a>
<a class="card button pick" href="#perfect-ai-v17"><img src="../assets/img/golfers/us-z.webp" alt="" loading="lazy" class="cut"><strong>Perfect AI v17</strong><span>The computer tries to hole every shot</span></a>
<a class="card button pick" href="#unlock-all-menus"><img src="../assets/img/shots/alpha-main-menu.webp" alt="" loading="lazy" class="photo"><strong>Unlock All Menus</strong><span>For the May 2004 alpha</span></a>
</div>
<!-- /cards -->

Download the cheat file for your game, or copy single codes below.

## How to Use Them

1. Put the file in PCSX2's `cheats` folder. Keep the file name.
2. If you already have a file with that name, don't replace it. Paste the codes you want at the end of it.
3. In PCSX2, right-click the game, then choose **Properties > Cheats**. Turn on **Enable Cheats** and tick the codes.
4. Restart the game. Don't load an old save state.

### Edit Cheats, Edit Patches or Game Properties?

These three are easy to mix up. In PCSX2's menu bar, you can only click them while a game is running.

| Menu | What it does | Use it for these codes? |
| --- | --- | --- |
| **Settings > Game Properties** | Opens the game's settings. The **Cheats** tab is where you turn codes on and off. It's the same window you get by right-clicking the game. | Yes, to turn codes on |
| **Tools > Edit Cheats** | Opens the game's file in the `cheats` folder as text, and offers to make one if there isn't any. It doesn't turn anything on. | Yes, to paste codes in |
| **Tools > Edit Patches** | Does the same for the `patches` folder, which is for fixes like widescreen. Codes in there show up on the **Patches** tab instead. | No |

<div class="pictures even"><figure><img src="../assets/img/shots/pcsx2-settings-menu.webp" alt="PCSX2's Settings menu, with Game Properties at the top" loading="lazy"><figcaption>Game Properties is in the Settings menu</figcaption></figure><figure><img src="../assets/img/shots/pcsx2-tools-menu.webp" alt="PCSX2's Tools menu, with Edit Cheats and Edit Patches" loading="lazy"><figcaption>Edit Cheats and Edit Patches are in the Tools menu</figcaption></figure></div>

If you don't have a cheat file yet, the quickest way is:

1. Start the game and choose **Tools > Edit Cheats**. Say yes if it offers to make the file.
2. Paste the codes you want, then save and close it.
3. Choose **Settings > Game Properties**, open the **Cheats** tab, turn on **Enable Cheats** and tick the codes.
4. Restart the game.

<div class="pictures one"><figure><img src="../assets/img/shots/pcsx2-cheats-tab.webp" alt="The Cheats tab in Game Properties, with Enable Cheats on and the gallery freeze fix ticked" loading="lazy"><figcaption>The Cheats tab, with Enable Cheats on and one code ticked</figcaption></figure></div>

If nothing happens, check that **Enable Cheats** is on. RetroAchievements' Hardcore Mode also turns cheats off.

### Differences Between PCSX2 Versions

- **2.0 and newer:** these menus have the same names and places in every version we checked, from 2.0.0 to the newest one in January 2027. The pictures are from 2.1.47 on Windows, so colors and the items around them can look different.
- **1.6 and older:** there's no Game Properties, Edit Cheats or Edit Patches. The only switch is **System > Enable Cheats**, and it turns on every code in the file at once. The file name also has to start with the game's CRC, like `D7F42600.pnach`. We made these codes for 2.0 and newer, so update if you can.
- **1.7:** these were test versions that changed all the time, so your menus may not match.

## USA Version

[Download SCUS-97401_D7F42600.pnach](downloads/SCUS-97401_D7F42600.pnach){ .md-button .md-button--primary download }

### Sam and Hubert Near-Hole Lines

Lets Sam and Hubert say their unused near-hole line, with Hubert's about 1.5 times as loud.

~~~~text
[Sam and Hubert near-hole lines]
description=Lets Sam and Hubert say their unused near-hole line, with Hubert's about 1.5 times as loud.
patch=1,EE,E020D990,extended,0057EB6C
patch=1,EE,E01FC421,extended,0057EB6E
patch=1,EE,E01E3F00,extended,0057EB68
patch=1,EE,2057EB88,extended,3C010051
patch=1,EE,2057EB8C,extended,2405000F
patch=1,EE,2057EB90,extended,8C243D10
patch=1,EE,2057EB94,extended,0000302D
patch=1,EE,2057EB98,extended,0000382D
patch=1,EE,2057EB9C,extended,0C0AA2AC
patch=1,EE,2057EBA0,extended,24081000
patch=1,EE,2057EBA4,extended,0040A02D
patch=1,EE,2057EBA8,extended,240328F6
patch=1,EE,2057EBAC,extended,02433018
patch=1,EE,2057EBB0,extended,02633818
patch=1,EE,2057EBB4,extended,00063203
patch=1,EE,2057EBB8,extended,00073A03
patch=1,EE,2057EBBC,extended,3C010051
patch=1,EE,2057EBC0,extended,0280282D
patch=1,EE,2057EBC4,extended,0C0AA314
patch=1,EE,2057EBC8,extended,8C243D10
patch=1,EE,2057EBCC,extended,92031110
patch=1,EE,2057EBD0,extended,24020015
patch=1,EE,2057EBD4,extended,1462000A
patch=1,EE,2057EBD8,extended,24020054
patch=1,EE,2057EBDC,extended,06800008
patch=1,EE,2057EBE0,extended,02821018
patch=1,EE,2057EBE4,extended,3C030051
patch=1,EE,2057EBE8,extended,00621821
patch=1,EE,2057EBEC,extended,2404003E
patch=1,EE,2057EBF0,extended,02442818
patch=1,EE,2057EBF4,extended,02643018
patch=1,EE,2057EBF8,extended,AC659984
patch=1,EE,2057EBFC,extended,AC669988
~~~~

### Hardware Renderer Dark Bar Fix

Fixes the dark shot meter, Course Select name bars and Confirmation screen caddie bar in hardware renderers.

~~~~text
[Hardware renderer dark bar fix]
// DARK BAR FIX FOR PCSX2'S HARDWARE RENDERERS. CONFIRMED IN PLAY by a player (2026-11-30): all three
// areas are fixed. Also tested in PCSX2 2.1.47 with save states (results below).
// It fixes the dark shot meter, the dark course name bars on Course Select, and the dark caddie bar on the
// Confirmation screen. Other screens may still have dark areas. You don't need it with the Software renderer.
// * THE CAUSE: PCSX2's hardware renderers draw some shadows and dark backings on top of the bars, instead of
//   behind them.
// * RESULTS: the bars' colors matched Software to within 4 color steps out of 255 in Direct3D 11 (1x and 3x
//   resolution) and Vulkan (1x). In Software, all 104 matching frames were identical with it off and on.
//   Other graphics cards and PCSX2 versions, and the course name bars on other pages, haven't been tested.
// * Keep all 109 patch lines together and in this order. The first three check that the right code is loaded.
// * It adds code at 000C0000-000C01B7 and uses 000C01F0 for data. Don't use it with a cheat that uses those
//   addresses, or one that changes 00263C90, 00263CE4 or 00263CE8.
// * After turning it on or off, restart the game. Don't load a save state made while it was on if it's now off.
description=Fixes the dark shot meter, Course Select name bars and Confirmation screen caddie bar in hardware renderers.
patch=1,EE,E06C0F68,extended,00263CF0
patch=1,EE,E06B0C09,extended,00263CF2
patch=1,EE,E06A004C,extended,00263CF8
patch=1,EE,200C0000,extended,8E790000
patch=1,EE,200C0004,extended,3C01000C
patch=1,EE,200C0008,extended,AC2001F0
patch=1,EE,200C000C,extended,3C08001F
patch=1,EE,200C0010,extended,35083CD0
patch=1,EE,200C0014,extended,17280011
patch=1,EE,200C0018,extended,8E690030
patch=1,EE,200C001C,extended,24080200
patch=1,EE,200C0020,extended,1528000E
patch=1,EE,200C0024,extended,8E690034
patch=1,EE,200C0028,extended,1528000C
patch=1,EE,200C002C,extended,8E690044
patch=1,EE,200C0030,extended,2529FFEC
patch=1,EE,200C0034,extended,2D290002
patch=1,EE,200C0038,extended,11200008
patch=1,EE,200C003C,extended,8E6A0010
patch=1,EE,200C0040,extended,11400006
patch=1,EE,200C0044,extended,3C080005
patch=1,EE,200C0048,extended,8D490090
patch=1,EE,200C004C,extended,350B180B
patch=1,EE,200C0050,extended,152B0002
patch=1,EE,200C0054,extended,350B101B
patch=1,EE,200C0058,extended,AD4B0090
patch=1,EE,200C005C,extended,08098F26
patch=1,EE,200C0060,extended,00000000
patch=1,EE,200C0080,extended,8E100008
patch=1,EE,200C0084,extended,1200004A
patch=1,EE,200C0088,extended,0240202D
patch=1,EE,200C008C,extended,24090020
patch=1,EE,200C0090,extended,8E680030
patch=1,EE,200C0094,extended,15090044
patch=1,EE,200C0098,extended,8E680034
patch=1,EE,200C009C,extended,15090042
patch=1,EE,200C00A0,extended,8E680044
patch=1,EE,200C00A4,extended,2409001D
patch=1,EE,200C00A8,extended,1509003F
patch=1,EE,200C00AC,extended,8E6A0010
patch=1,EE,200C00B0,extended,1140003D
patch=1,EE,200C00B4,extended,3C090005
patch=1,EE,200C00B8,extended,8D480090
patch=1,EE,200C00BC,extended,3529180B
patch=1,EE,200C00C0,extended,15090039
patch=1,EE,200C00C4,extended,24090044
patch=1,EE,200C00C8,extended,8D480080
patch=1,EE,200C00CC,extended,15090036
patch=1,EE,200C00D0,extended,8E430024
patch=1,EE,200C00D4,extended,1060000C
patch=1,EE,200C00D8,extended,00000000
patch=1,EE,200C00DC,extended,0C09104C
patch=1,EE,200C00E0,extended,00000000
patch=1,EE,200C00E4,extended,0C09106C
patch=1,EE,200C00E8,extended,0240202D
patch=1,EE,200C00EC,extended,8E450024
patch=1,EE,200C00F0,extended,8E430020
patch=1,EE,200C00F4,extended,00652023
patch=1,EE,200C00F8,extended,00041903
patch=1,EE,200C00FC,extended,2463FFFF
patch=1,EE,200C0100,extended,A4A30000
patch=1,EE,200C0104,extended,AE400024
patch=1,EE,200C0108,extended,8E440020
patch=1,EE,200C010C,extended,248300F0
patch=1,EE,200C0110,extended,AE430020
patch=1,EE,200C0114,extended,8E6A0010
patch=1,EE,200C0118,extended,3C081000
patch=1,EE,200C011C,extended,3508000C
patch=1,EE,200C0120,extended,AC880000
patch=1,EE,200C0124,extended,AC800004
patch=1,EE,200C0128,extended,3C080100
patch=1,EE,200C012C,extended,35080404
patch=1,EE,200C0130,extended,AC880008
patch=1,EE,200C0134,extended,3C086C0C
patch=1,EE,200C0138,extended,35088001
patch=1,EE,200C013C,extended,AC88000C
patch=1,EE,200C0140,extended,254B0010
patch=1,EE,200C0144,extended,248C0010
patch=1,EE,200C0148,extended,240D000C
patch=1,EE,200C014C,extended,796E0000
patch=1,EE,200C0150,extended,7D8E0000
patch=1,EE,200C0154,extended,256B0010
patch=1,EE,200C0158,extended,25ADFFFF
patch=1,EE,200C015C,extended,15A0FFFB
patch=1,EE,200C0160,extended,258C0010
patch=1,EE,200C0164,extended,794E0030
patch=1,EE,200C0168,extended,7C8E0040
patch=1,EE,200C016C,extended,3C09000C
patch=1,EE,200C0170,extended,8D2801F0
patch=1,EE,200C0174,extended,39080001
patch=1,EE,200C0178,extended,AD2801F0
patch=1,EE,200C017C,extended,00084023
patch=1,EE,200C0180,extended,31080FF6
patch=1,EE,200C0184,extended,3C090005
patch=1,EE,200C0188,extended,3529180B
patch=1,EE,200C018C,extended,01094026
patch=1,EE,200C0190,extended,AC880090
patch=1,EE,200C0194,extended,3C010036
patch=1,EE,200C0198,extended,78231DC0
patch=1,EE,200C019C,extended,7C8300D0
patch=1,EE,200C01A0,extended,78231DA0
patch=1,EE,200C01A4,extended,7C8300E0
patch=1,EE,200C01A8,extended,08098F2A
patch=1,EE,200C01AC,extended,0240202D
patch=1,EE,200C01B0,extended,08098F3C
patch=1,EE,200C01B4,extended,0240202D
patch=1,EE,20263CE8,extended,00000000
patch=1,EE,20263CE4,extended,08030020
patch=1,EE,20263C90,extended,08030000
~~~~

### Give Me Some Sugar - Caddies Only

Untested in play. Every caddie line during a round becomes "Give me some sugar!" Golfers keep their own lines.

~~~~text
[Fun\Give me some sugar - caddies only]
// GIVE ME SOME SUGAR! (caddies only) UNTESTED IN PLAY. Just for fun: every caddie line during a round becomes
// Bertha's "Give me some sugar!" (cu_ber3, entry 3). Golfers keep their own lines.
// The caddie's voice set has to load again, so restart the game and start a new round (no old save states).
// The game drops a repeated caddie line within about 2 seconds, and Kayla still skips some lines.
// Keep the lines in order. After turning it off, restart the game.
description=Untested in play. Every caddie line during a round becomes "Give me some sugar!" Golfers keep their own lines.
patch=1,EE,E00AD990,extended,0057EB6C
patch=1,EE,E009C421,extended,0057EB6E
patch=1,EE,E0083F00,extended,0057EB68
patch=1,EE,205CE4D4,extended,24100002
patch=1,EE,205CE4F4,extended,24110004
patch=1,EE,205CE4F8,extended,24110004
patch=1,EE,205CE4FC,extended,24060001
patch=1,EE,205CE518,extended,24060001
patch=1,EE,205CE558,extended,24060001
patch=1,EE,205CE590,extended,24080001
patch=1,EE,205DCE38,extended,24070003
~~~~

### Wind Up to 255

Scales the normal wind so a 9 becomes up to 255. Turn on before the round. Not with another cheat that sets the wind.

~~~~text
[Uncap\Wind up to 255]
// ===== Uncapped wind =====
// The game rolls each hole's wind as usual (course, season and the game's wind setting); then the result is scaled so that a natural 9
// becomes 227-255, an 8 198-226, and so on down to 0. Calm courses stay calmer: in Summer Mt. Sakura gets 0-170 and Day Dream 57-255.
// Turn it on BEFORE the round starts: the wind for all 18 holes is rolled at round start.
// Practice mode: the random re-roll and the manual wind go up to 255.
// Do not use together with another cheat that sets the wind.
description=Scales the normal wind so a 9 becomes up to 255. Turn on before the round. Not with another cheat that sets the wind.
patch=1,EE,E0180001,extended,0055B214
patch=1,EE,E017A068,extended,0055B216
patch=1,EE,2055B1F0,extended,24040055
patch=1,EE,2055B1F4,extended,0C156B78
patch=1,EE,2055B1F8,extended,01044018
patch=1,EE,2055B1FC,extended,01024023
patch=1,EE,2055B200,extended,710040C8
patch=1,EE,2055B204,extended,24020003
patch=1,EE,2055B208,extended,0102001A
patch=1,EE,2055B20C,extended,00004012
patch=1,EE,20561564,extended,3C024380
patch=1,EE,20594728,extended,284100FF
patch=1,EE,2055C2A8,extended,90830000
patch=1,EE,2055C2B8,extended,9023DAB8
patch=1,EE,20594774,extended,9024DAB8
patch=1,EE,20548A98,extended,91C60001
patch=1,EE,20548AA0,extended,91C50002
patch=1,EE,20548AA8,extended,91CA0003
patch=1,EE,20548AAC,extended,91C90004
patch=1,EE,20548AB0,extended,91C80005
patch=1,EE,20548AB4,extended,91C70006
patch=1,EE,20548AC0,extended,91C60007
patch=1,EE,20548AC4,extended,91C50008
patch=1,EE,20548AFC,extended,90650001
patch=1,EE,2029B8F0,extended,90420000
~~~~

### Chip-In Bonus Over 300 Points

A long chip-in for birdie or better earns 40 + its yards, with no 300 limit. Works with any other cheat.

~~~~text
[Uncap\Chip-in bonus over 300 points]
// ===== Uncapped chip-in bonus =====
// Chip-in for birdie or better = 40 + the flat distance to the pin in yards. The game stops at 300 (260 yd); this removes the limit.
// Holes-in-one are not chip-ins in the game: they still get 400 for the score.
description=A long chip-in for birdie or better earns 40 + its yards, with no 300 limit. Works with any other cheat.
patch=1,EE,E00216E0,extended,0060E464
patch=1,EE,E0018C26,extended,0060E466
patch=1,EE,206B16E0,extended,000F423F
~~~~

### Minigolf Points - No 50 or 5 Limit

For players. Your minigolf putts earn their full distance: no 50-point limit on the first putt and no 5-point limit on the second.

~~~~text
[Uncap\Minigolf points - no 50 or 5 limit]
// ===== Minigolf without point limits (for players) =====
// For your own putting: it doesn't putt for you. A hole in one normally stops at 50 points and a second putt at 5.
// This removes both limits, so every putt that drops is worth its metres + 1. Mini-golf 1 and 2 only.
// Scores with it aren't normal records, so use a spare memory card if you care about yours.
description=For players. Your minigolf putts earn their full distance: no 50-point limit on the first putt and no 5-point limit on the second.
patch=1,EE,E0050705,extended,0051BC90
patch=1,EE,E004D990,extended,0057EB6C
patch=1,EE,E003C421,extended,0057EB6E
patch=1,EE,E0023F00,extended,0057EB68
patch=1,EE,E001900A,extended,00565A28
patch=1,EE,20565A28,extended,00000000
patch=1,EE,E0050706,extended,0051BC90
patch=1,EE,E004D990,extended,0057EB6C
patch=1,EE,E003C421,extended,0057EB6E
patch=1,EE,E0023F00,extended,0057EB68
patch=1,EE,E001900A,extended,00565A28
patch=1,EE,20565A28,extended,00000000
~~~~

### Gallery Freeze Fix

Stops rounds freezing on Now Loading with the gallery on.

~~~~text
[Gallery freeze fix]
// GALLERY FREEZE FIX. The game can freeze on "Now Loading" at hole 1 in PCSX2 when the gallery is on, because PCSX2 rounds a
// number differently from a real PS2 and the game then asks for spectators that are not in the loaded file.
// This picks only spectators that are in it. It does not turn the gallery on or off.
// Tested on hole 1 of Mt. Sakura in Spring, with Division Rounding Mode on Nearest (3 of 3 loads) and Chop/Zero (3 of 3).
description=Stops rounds freezing on Now Loading with the gallery on.
comment=Picks only spectators whose pictures are in the loaded crowd file.
patch=1,EE,E028BC91,extended,00543A7C
patch=1,EE,E0279023,extended,00543A7E
patch=1,EE,20543918,extended,0000802D
patch=1,EE,2054391C,extended,1A800056
patch=1,EE,20543920,extended,0000882D
patch=1,EE,20543924,extended,00111080
patch=1,EE,20543928,extended,02421021
patch=1,EE,2054392C,extended,8C530000
patch=1,EE,20543930,extended,3C05006C
patch=1,EE,20543934,extended,24A5C428
patch=1,EE,20543938,extended,0C048E2C
patch=1,EE,2054393C,extended,0260202D
patch=1,EE,20543940,extended,10400016
patch=1,EE,20543944,extended,00000000
patch=1,EE,20543948,extended,80430004
patch=1,EE,2054394C,extended,2463FFD0
patch=1,EE,20543950,extended,306300FF
patch=1,EE,20543954,extended,24020004
patch=1,EE,20543958,extended,10620010
patch=1,EE,2054395C,extended,8EC20410
patch=1,EE,20543960,extended,00511021
patch=1,EE,20543964,extended,A0430000
patch=1,EE,20543968,extended,3C040050
patch=1,EE,2054396C,extended,2484B7F0
patch=1,EE,20543970,extended,0C08D274
patch=1,EE,20543974,extended,0260282D
patch=1,EE,20543978,extended,14400006
patch=1,EE,2054397C,extended,26100001
patch=1,EE,20543980,extended,2610FFFF
patch=1,EE,20543984,extended,8EC20410
patch=1,EE,20543988,extended,00511021
patch=1,EE,2054398C,extended,2403FFFF
patch=1,EE,20543990,extended,A0430000
patch=1,EE,20543994,extended,12140038
patch=1,EE,20543998,extended,00000000
patch=1,EE,2054399C,extended,26310001
patch=1,EE,205439A0,extended,0235102A
patch=1,EE,205439A4,extended,1440FFDF
patch=1,EE,205439A8,extended,00000000
patch=1,EE,205439AC,extended,10000032
patch=1,EE,205439B0,extended,00000000
~~~~

### Copy Victory Poses in Replays

Hole out, press Square for the replay, then hold a stick all the way as the ball drops to copy another golfer's victory pose. Needs a golfer with loyalty 5 or more. Not in rounds the computer plays.

~~~~text
[Fun\Copy victory poses in replays]
// ===== Copy victory poses (Japanese replay trick) =====
// The Japanese game lets you copy another golfer's victory pose in a replay (its Hot Tip 4). The US game lost that code; this puts it back.
// How: hole out, press Square for the replay, then push one stick all the way and hold it until the ball drops.
// The golfer needs loyalty of 5 or more. You must own the golfer you pick, and not every pair works (table from the Japanese game).
// If you leave the sticks alone, or that pair does not work, the replay copies a random golfer.
// Left stick, counter-clockwise from up: Phoebe, Mike, Emma, (left) Sam, Misaki, Brad, (down) Chaos, Regis, Maya, (right) Falcon, Renee, Z.
// Right stick, the same way: Mel, Allan, Tiffany, (left) Kamala, Toni, T-Bone, (down) Lin, Louise, Zeus, (right) Hubert, Ratchet, Jak.
// It does nothing in rounds the computer plays.
// CONFIRMED IN PLAY by a player (2026-12-25). Also tested in PCSX2 with Z, Maya and Falcon; the other golfers have not been checked one by one.
description=Hole out, press Square for the replay, then hold a stick all the way as the ball drops to copy another golfer's victory pose. Needs a golfer with loyalty 5 or more. Not in rounds the computer plays.
patch=1,EE,200C2000,extended,27BDFF20
patch=1,EE,200C2004,extended,FFBF0000
patch=1,EE,200C2008,extended,7FB50010
patch=1,EE,200C200C,extended,7FB60020
patch=1,EE,200C2010,extended,7FB70030
patch=1,EE,200C2014,extended,7FBE0040
patch=1,EE,200C2018,extended,E7B40008
patch=1,EE,200C201C,extended,2415FFFF
patch=1,EE,200C2020,extended,3C010052
patch=1,EE,200C2024,extended,9022BC92
patch=1,EE,200C2028,extended,24030003
patch=1,EE,200C202C,extended,104300A4
patch=1,EE,200C2030,extended,00000000
patch=1,EE,200C2034,extended,8E62110C
patch=1,EE,200C2038,extended,30420001
patch=1,EE,200C203C,extended,10400005
patch=1,EE,200C2040,extended,00000000
patch=1,EE,200C2044,extended,3C01006D
patch=1,EE,200C2048,extended,9022D960
patch=1,EE,200C204C,extended,1040009C
patch=1,EE,200C2050,extended,00000000
patch=1,EE,200C2054,extended,92651110
patch=1,EE,200C2058,extended,3C040051
patch=1,EE,200C205C,extended,3484C050
patch=1,EE,200C2060,extended,0C0B9074
patch=1,EE,200C2064,extended,00000000
patch=1,EE,200C2068,extended,0002102A
patch=1,EE,200C206C,extended,10400094
patch=1,EE,200C2070,extended,00000000
patch=1,EE,200C2074,extended,0000B02D
patch=1,EE,200C2078,extended,24050002
patch=1,EE,200C207C,extended,24020000
patch=1,EE,200C2080,extended,0056280B
patch=1,EE,200C2084,extended,0000202D
patch=1,EE,200C2088,extended,0C0A78F8
patch=1,EE,200C208C,extended,00000000
patch=1,EE,200C2090,extended,46000506
patch=1,EE,200C2094,extended,24050003
patch=1,EE,200C2098,extended,24020001
patch=1,EE,200C209C,extended,0056280B
patch=1,EE,200C20A0,extended,0000202D
patch=1,EE,200C20A4,extended,0C0A78F8
patch=1,EE,200C20A8,extended,00000000
patch=1,EE,200C20AC,extended,4614A082
patch=1,EE,200C20B0,extended,460000C2
patch=1,EE,200C20B4,extended,46031080
patch=1,EE,200C20B8,extended,3C023F66
patch=1,EE,200C20BC,extended,34426666
patch=1,EE,200C20C0,extended,44820800
patch=1,EE,200C20C4,extended,00000000
patch=1,EE,200C20C8,extended,46011034
patch=1,EE,200C20CC,extended,00000000
patch=1,EE,200C20D0,extended,45010032
patch=1,EE,200C20D4,extended,00000000
patch=1,EE,200C20D8,extended,4600A306
patch=1,EE,200C20DC,extended,46000346
patch=1,EE,200C20E0,extended,0C045A8E
patch=1,EE,200C20E4,extended,00000000
patch=1,EE,200C20E8,extended,3C024265
patch=1,EE,200C20EC,extended,34422EE1
patch=1,EE,200C20F0,extended,44820800
patch=1,EE,200C20F4,extended,3C024343
patch=1,EE,200C20F8,extended,44821000
patch=1,EE,200C20FC,extended,00000000
patch=1,EE,200C2100,extended,46010002
patch=1,EE,200C2104,extended,46020000
patch=1,EE,200C2108,extended,46000024
patch=1,EE,200C210C,extended,44030000
patch=1,EE,200C2110,extended,00000000
patch=1,EE,200C2114,extended,24010168
patch=1,EE,200C2118,extended,0061001A
patch=1,EE,200C211C,extended,00000000
patch=1,EE,200C2120,extended,00000000
patch=1,EE,200C2124,extended,00001810
patch=1,EE,200C2128,extended,2401001E
patch=1,EE,200C212C,extended,0061001A
patch=1,EE,200C2130,extended,00000000
patch=1,EE,200C2134,extended,00000000
patch=1,EE,200C2138,extended,00001010
patch=1,EE,200C213C,extended,2401001E
patch=1,EE,200C2140,extended,0061001A
patch=1,EE,200C2144,extended,00000000
patch=1,EE,200C2148,extended,00000000
patch=1,EE,200C214C,extended,0000B812
patch=1,EE,200C2150,extended,001610C0
patch=1,EE,200C2154,extended,02E2B821
patch=1,EE,200C2158,extended,00161080
patch=1,EE,200C215C,extended,02E2B821
patch=1,EE,200C2160,extended,3C040051
patch=1,EE,200C2164,extended,3484BED0
patch=1,EE,200C2168,extended,02E0282D
patch=1,EE,200C216C,extended,0C0B95E8
patch=1,EE,200C2170,extended,00000000
patch=1,EE,200C2174,extended,10400009
patch=1,EE,200C2178,extended,00000000
patch=1,EE,200C217C,extended,02E0482D
patch=1,EE,200C2180,extended,0C0308BA
patch=1,EE,200C2184,extended,00000000
patch=1,EE,200C2188,extended,10400004
patch=1,EE,200C218C,extended,00000000
patch=1,EE,200C2190,extended,02E0A82D
patch=1,EE,200C2194,extended,10000031
patch=1,EE,200C2198,extended,00000000
patch=1,EE,200C219C,extended,26D60001
patch=1,EE,200C21A0,extended,2AC20002
patch=1,EE,200C21A4,extended,1440FFB4
patch=1,EE,200C21A8,extended,00000000
patch=1,EE,200C21AC,extended,3C01006D
patch=1,EE,200C21B0,extended,8C22D978
patch=1,EE,200C21B4,extended,14400042
patch=1,EE,200C21B8,extended,00000000
patch=1,EE,200C21BC,extended,9262114C
patch=1,EE,200C21C0,extended,1040003F
patch=1,EE,200C21C4,extended,00000000
patch=1,EE,200C21C8,extended,0000B02D
patch=1,EE,200C21CC,extended,0000B82D
patch=1,EE,200C21D0,extended,3C040051
patch=1,EE,200C21D4,extended,3484BED0
patch=1,EE,200C21D8,extended,02C0282D
patch=1,EE,200C21DC,extended,0C0B95E8
patch=1,EE,200C21E0,extended,00000000
patch=1,EE,200C21E4,extended,1040000C
patch=1,EE,200C21E8,extended,00000000
patch=1,EE,200C21EC,extended,8E621144
patch=1,EE,200C21F0,extended,10560009
patch=1,EE,200C21F4,extended,00000000
patch=1,EE,200C21F8,extended,02C0482D
patch=1,EE,200C21FC,extended,0C0308BA
patch=1,EE,200C2200,extended,00000000
patch=1,EE,200C2204,extended,10400004
patch=1,EE,200C2208,extended,00000000
patch=1,EE,200C220C,extended,03B71021
patch=1,EE,200C2210,extended,A0560060
patch=1,EE,200C2214,extended,26F70001
patch=1,EE,200C2218,extended,26D60001
patch=1,EE,200C221C,extended,2AC20018
patch=1,EE,200C2220,extended,1440FFEB
patch=1,EE,200C2224,extended,00000000
patch=1,EE,200C2228,extended,8E751144
patch=1,EE,200C222C,extended,12E00009
patch=1,EE,200C2230,extended,00000000
patch=1,EE,200C2234,extended,0C0486F0
patch=1,EE,200C2238,extended,00000000
patch=1,EE,200C223C,extended,0057001A
patch=1,EE,200C2240,extended,00000000
patch=1,EE,200C2244,extended,00000000
patch=1,EE,200C2248,extended,00001010
patch=1,EE,200C224C,extended,03A21021
patch=1,EE,200C2250,extended,90550060
patch=1,EE,200C2254,extended,06A0001A
patch=1,EE,200C2258,extended,00000000
patch=1,EE,200C225C,extended,0000B82D
patch=1,EE,200C2260,extended,0000402D
patch=1,EE,200C2264,extended,02A0482D
patch=1,EE,200C2268,extended,0C0308C7
patch=1,EE,200C226C,extended,00000000
patch=1,EE,200C2270,extended,10400004
patch=1,EE,200C2274,extended,00000000
patch=1,EE,200C2278,extended,03B71021
patch=1,EE,200C227C,extended,A0480060
patch=1,EE,200C2280,extended,26F70001
patch=1,EE,200C2284,extended,25080001
patch=1,EE,200C2288,extended,0114102A
patch=1,EE,200C228C,extended,1440FFF5
patch=1,EE,200C2290,extended,00000000
patch=1,EE,200C2294,extended,12E0000A
patch=1,EE,200C2298,extended,00000000
patch=1,EE,200C229C,extended,0C0486F0
patch=1,EE,200C22A0,extended,00000000
patch=1,EE,200C22A4,extended,0057001A
patch=1,EE,200C22A8,extended,00000000
patch=1,EE,200C22AC,extended,00000000
patch=1,EE,200C22B0,extended,00001010
patch=1,EE,200C22B4,extended,03A21021
patch=1,EE,200C22B8,extended,90420060
patch=1,EE,200C22BC,extended,A2220000
patch=1,EE,200C22C0,extended,AE751148
patch=1,EE,200C22C4,extended,A2150000
patch=1,EE,200C22C8,extended,DFBF0000
patch=1,EE,200C22CC,extended,7BB50010
patch=1,EE,200C22D0,extended,7BB60020
patch=1,EE,200C22D4,extended,7BB70030
patch=1,EE,200C22D8,extended,7BBE0040
patch=1,EE,200C22DC,extended,C7B40008
patch=1,EE,200C22E0,extended,03E00008
patch=1,EE,200C22E4,extended,27BD00E0
patch=1,EE,200C22E8,extended,03E0C82D
patch=1,EE,200C22EC,extended,0000402D
patch=1,EE,200C22F0,extended,0C0308C7
patch=1,EE,200C22F4,extended,00000000
patch=1,EE,200C22F8,extended,14400006
patch=1,EE,200C22FC,extended,00000000
patch=1,EE,200C2300,extended,25080001
patch=1,EE,200C2304,extended,0114102A
patch=1,EE,200C2308,extended,1440FFF9
patch=1,EE,200C230C,extended,00000000
patch=1,EE,200C2310,extended,0000102D
patch=1,EE,200C2314,extended,03200008
patch=1,EE,200C2318,extended,00000000
patch=1,EE,200C231C,extended,92651110
patch=1,EE,200C2320,extended,8E661114
patch=1,EE,200C2324,extended,82470000
patch=1,EE,200C2328,extended,24E7FFEC
patch=1,EE,200C232C,extended,2CE10006
patch=1,EE,200C2330,extended,1020001E
patch=1,EE,200C2334,extended,00000000
patch=1,EE,200C2338,extended,10A9001A
patch=1,EE,200C233C,extended,00000000
patch=1,EE,200C2340,extended,05200018
patch=1,EE,200C2344,extended,00000000
patch=1,EE,200C2348,extended,00063082
patch=1,EE,200C234C,extended,00061040
patch=1,EE,200C2350,extended,00463021
patch=1,EE,200C2354,extended,00063040
patch=1,EE,200C2358,extended,00C73021
patch=1,EE,200C235C,extended,00061040
patch=1,EE,200C2360,extended,00463021
patch=1,EE,200C2364,extended,00C83021
patch=1,EE,200C2368,extended,00061040
patch=1,EE,200C236C,extended,00463021
patch=1,EE,200C2370,extended,000630C0
patch=1,EE,200C2374,extended,00C53021
patch=1,EE,200C2378,extended,00061040
patch=1,EE,200C237C,extended,00463021
patch=1,EE,200C2380,extended,000910C2
patch=1,EE,200C2384,extended,00C23021
patch=1,EE,200C2388,extended,3C02000C
patch=1,EE,200C238C,extended,00461021
patch=1,EE,200C2390,extended,90422400
patch=1,EE,200C2394,extended,31230007
patch=1,EE,200C2398,extended,00621006
patch=1,EE,200C239C,extended,03E00008
patch=1,EE,200C23A0,extended,30420001
patch=1,EE,200C23A4,extended,03E00008
patch=1,EE,200C23A8,extended,24020001
patch=1,EE,200C23AC,extended,03E00008
patch=1,EE,200C23B0,extended,0000102D
patch=1,EE,200C2400,extended,11000001
patch=1,EE,200C2404,extended,1084F564
patch=1,EE,200C2408,extended,D7F75309
patch=1,EE,200C240C,extended,13F56013
patch=1,EE,200C2410,extended,F75BF564
patch=1,EE,200C2414,extended,091084D7
patch=1,EE,200C2418,extended,5BD7F75B
patch=1,EE,200C241C,extended,0000D7F7
patch=1,EE,200C2420,extended,D7715B00
patch=1,EE,200C2424,extended,00F57413
patch=1,EE,200C2428,extended,E4010020
patch=1,EE,200C242C,extended,246401A4
patch=1,EE,200C2430,extended,5BD6F75B
patch=1,EE,200C2434,extended,0000D7F7
patch=1,EE,200C2438,extended,F5641304
patch=1,EE,200C243C,extended,00C7F75B
patch=1,EE,200C2440,extended,64132000
patch=1,EE,200C2444,extended,24E401B5
patch=1,EE,200C2448,extended,11000001
patch=1,EE,200C244C,extended,1084F564
patch=1,EE,200C2450,extended,D7F75309
patch=1,EE,200C2454,extended,13F56013
patch=1,EE,200C2458,extended,F75BF564
patch=1,EE,200C245C,extended,091004D7
patch=1,EE,200C2460,extended,5BD7F75B
patch=1,EE,200C2464,extended,6001D7F5
patch=1,EE,200C2468,extended,D7715BA4
patch=1,EE,200C246C,extended,01F56413
patch=1,EE,200C2470,extended,A401A4C4
patch=1,EE,200C2474,extended,A46401A4
patch=1,EE,200C2478,extended,5BD6F75B
patch=1,EE,200C247C,extended,A400D5F7
patch=1,EE,200C2480,extended,F5641300
patch=1,EE,200C2484,extended,01D7F75B
patch=1,EE,200C2488,extended,641324E0
patch=1,EE,200C248C,extended,000000F5
patch=1,EE,200C2490,extended,13A4E401
patch=1,EE,200C2494,extended,1084F564
patch=1,EE,200C2498,extended,D7F75B09
patch=1,EE,200C249C,extended,13F56003
patch=1,EE,200C24A0,extended,F75BF564
patch=1,EE,200C24A4,extended,091004D7
patch=1,EE,200C24A8,extended,5BD7F65B
patch=1,EE,200C24AC,extended,0000D7F7
patch=1,EE,200C24B0,extended,D7795B00
patch=1,EE,200C24B4,extended,01F56413
patch=1,EE,200C24B8,extended,E401A4E4
patch=1,EE,200C24BC,extended,246401A4
patch=1,EE,200C24C0,extended,5BD6F75B
patch=1,EE,200C24C4,extended,8001D7F7
patch=1,EE,200C24C8,extended,FD6413A4
patch=1,EE,200C24CC,extended,01C7F75B
patch=1,EE,200C24D0,extended,6413A4A0
patch=1,EE,200C24D4,extended,24E401F5
patch=1,EE,200C24D8,extended,13A4E000
patch=1,EE,200C24DC,extended,1004F560
patch=1,EE,200C24E0,extended,D7F75B00
patch=1,EE,200C24E4,extended,13F56403
patch=1,EE,200C24E8,extended,F55BF564
patch=1,EE,200C24EC,extended,091004D7
patch=1,EE,200C24F0,extended,5BD7F75B
patch=1,EE,200C24F4,extended,E001D7F5
patch=1,EE,200C24F8,extended,D7711BA4
patch=1,EE,200C24FC,extended,00F56413
patch=1,EE,200C2500,extended,A00124C4
patch=1,EE,200C2504,extended,A46401A4
patch=1,EE,200C2508,extended,5BD7F75B
patch=1,EE,200C250C,extended,E401D5F5
patch=1,EE,200C2510,extended,FD6413A0
patch=1,EE,200C2514,extended,00C7F75B
patch=1,EE,200C2518,extended,64132000
patch=1,EE,200C251C,extended,24E40135
patch=1,EE,200C2520,extended,11A4E000
patch=1,EE,200C2524,extended,1000F560
patch=1,EE,200C2528,extended,D7F75300
patch=1,EE,200C252C,extended,13F56403
patch=1,EE,200C2530,extended,F55BF564
patch=1,EE,200C2534,extended,091004D7
patch=1,EE,200C2538,extended,5BD7F65B
patch=1,EE,200C253C,extended,E401D7F7
patch=1,EE,200C2540,extended,D7711BA4
patch=1,EE,200C2544,extended,00F56413
patch=1,EE,200C2548,extended,A00184A4
patch=1,EE,200C254C,extended,A46401A4
patch=1,EE,200C2550,extended,5BD7F75B
patch=1,EE,200C2554,extended,A401D7F5
patch=1,EE,200C2558,extended,F56413A4
patch=1,EE,200C255C,extended,01D7F75B
patch=1,EE,200C2560,extended,641384E4
patch=1,EE,200C2564,extended,A4E40175
patch=1,EE,200C2568,extended,13A4E000
patch=1,EE,200C256C,extended,1000F560
patch=1,EE,200C2570,extended,D7F75B00
patch=1,EE,200C2574,extended,33F56403
patch=1,EE,200C2578,extended,F55BF564
patch=1,EE,200C257C,extended,091004D7
patch=1,EE,200C2580,extended,5BD7F65B
patch=1,EE,200C2584,extended,E401D7F5
patch=1,EE,200C2588,extended,D7791BA4
patch=1,EE,200C258C,extended,01F56413
patch=1,EE,200C2590,extended,A00104E4
patch=1,EE,200C2594,extended,A46401A4
patch=1,EE,200C2598,extended,5BD6F75B
patch=1,EE,200C259C,extended,A401D5F5
patch=1,EE,200C25A0,extended,F56413A0
patch=1,EE,200C25A4,extended,01D7F75B
patch=1,EE,200C25A8,extended,6413A4E4
patch=1,EE,200C25AC,extended,00000035
patch=1,EE,200C25B0,extended,11A4E401
patch=1,EE,200C25B4,extended,0084F564
patch=1,EE,200C25B8,extended,D7F71308
patch=1,EE,200C25BC,extended,13F56403
patch=1,EE,200C25C0,extended,F55BF564
patch=1,EE,200C25C4,extended,091084D7
patch=1,EE,200C25C8,extended,1BD7F71B
patch=1,EE,200C25CC,extended,E000D7F7
patch=1,EE,200C25D0,extended,D7711BA4
patch=1,EE,200C25D4,extended,01B56413
patch=1,EE,200C25D8,extended,A401A4E4
patch=1,EE,200C25DC,extended,A46401A4
patch=1,EE,200C25E0,extended,1BD6F71B
patch=1,EE,200C25E4,extended,E401D5F5
patch=1,EE,200C25E8,extended,F56413A0
patch=1,EE,200C25EC,extended,01C7F71B
patch=1,EE,200C25F0,extended,641384E4
patch=1,EE,200C25F4,extended,A4E401B5
patch=1,EE,200C25F8,extended,13A4E401
patch=1,EE,200C25FC,extended,0084F564
patch=1,EE,200C2600,extended,D7F71308
patch=1,EE,200C2604,extended,13F56403
patch=1,EE,200C2608,extended,F51BF564
patch=1,EE,200C260C,extended,091004D7
patch=1,EE,200C2610,extended,1BD7F71B
patch=1,EE,200C2614,extended,E000D7F5
patch=1,EE,200C2618,extended,D7711BA4
patch=1,EE,200C261C,extended,01B56413
patch=1,EE,200C2620,extended,E401A4C4
patch=1,EE,200C2624,extended,A4E401A4
patch=1,EE,200C2628,extended,1BD6F71B
patch=1,EE,200C262C,extended,E401D5F5
patch=1,EE,200C2630,extended,FD6413A0
patch=1,EE,200C2634,extended,00C7F71B
patch=1,EE,200C2638,extended,64130000
patch=1,EE,200C263C,extended,24E401F5
patch=1,EE,200C2640,extended,11000001
patch=1,EE,200C2644,extended,0080F564
patch=1,EE,200C2648,extended,D7F71B08
patch=1,EE,200C264C,extended,13F56403
patch=1,EE,200C2650,extended,F55BF564
patch=1,EE,200C2654,extended,091004D7
patch=1,EE,200C2658,extended,1BD7F71B
patch=1,EE,200C265C,extended,E000D7F5
patch=1,EE,200C2660,extended,D7791BA4
patch=1,EE,200C2664,extended,00B56413
patch=1,EE,200C2668,extended,A4010000
patch=1,EE,200C266C,extended,A4E401A4
patch=1,EE,200C2670,extended,1BD7F71B
patch=1,EE,200C2674,extended,E401D5F5
patch=1,EE,200C2678,extended,F56413A4
patch=1,EE,200C267C,extended,00D7F71B
patch=1,EE,200C2680,extended,64130000
patch=1,EE,200C2684,extended,24E401B5
patch=1,EE,200C2688,extended,11A4E400
patch=1,EE,200C268C,extended,1080F564
patch=1,EE,200C2690,extended,D7F71309
patch=1,EE,200C2694,extended,33F56403
patch=1,EE,200C2698,extended,F75AF564
patch=1,EE,200C269C,extended,091004D7
patch=1,EE,200C26A0,extended,1BD7F61B
patch=1,EE,200C26A4,extended,E401D7F5
patch=1,EE,200C26A8,extended,97731AA4
patch=1,EE,200C26AC,extended,01F56413
patch=1,EE,200C26B0,extended,E401A4C4
patch=1,EE,200C26B4,extended,A4E401A4
patch=1,EE,200C26B8,extended,1BD6F71B
patch=1,EE,200C26BC,extended,E401D5F7
patch=1,EE,200C26C0,extended,F56413A4
patch=1,EE,200C26C4,extended,01C7F71B
patch=1,EE,200C26C8,extended,641384E4
patch=1,EE,200C26CC,extended,24E401B4
patch=1,EE,200C26D0,extended,13A4E400
patch=1,EE,200C26D4,extended,1080F564
patch=1,EE,200C26D8,extended,D7F71B09
patch=1,EE,200C26DC,extended,13F56403
patch=1,EE,200C26E0,extended,F75AF564
patch=1,EE,200C26E4,extended,091084D7
patch=1,EE,200C26E8,extended,1BD7F71B
patch=1,EE,200C26EC,extended,0400D7F7
patch=1,EE,200C26F0,extended,97731A00
patch=1,EE,200C26F4,extended,00F56413
patch=1,EE,200C26F8,extended,40000000
patch=1,EE,200C26FC,extended,00800000
patch=1,EE,200C2700,extended,1BD6F71B
patch=1,EE,200C2704,extended,0000D7F7
patch=1,EE,200C2708,extended,F5641300
patch=1,EE,200C270C,extended,01D7F71B
patch=1,EE,200C2710,extended,641384E4
patch=1,EE,200C2714,extended,000000F5
patch=1,EE,200C2718,extended,13A4E400
patch=1,EE,200C271C,extended,1080F564
patch=1,EE,200C2720,extended,D7F71B09
patch=1,EE,200C2724,extended,33F56413
patch=1,EE,200C2728,extended,F75AF564
patch=1,EE,200C272C,extended,091004D7
patch=1,EE,200C2730,extended,1BD7F71B
patch=1,EE,200C2734,extended,E401D7F7
patch=1,EE,200C2738,extended,977B1AA4
patch=1,EE,200C273C,extended,01F56413
patch=1,EE,200C2740,extended,E401A4C4
patch=1,EE,200C2744,extended,A4E401A4
patch=1,EE,200C2748,extended,1BD7F71B
patch=1,EE,200C274C,extended,E401D5F7
patch=1,EE,200C2750,extended,F56413A4
patch=1,EE,200C2754,extended,00C7F71B
patch=1,EE,200C2758,extended,64130000
patch=1,EE,200C275C,extended,A4E401B4
patch=1,EE,200C2760,extended,11A4E401
patch=1,EE,200C2764,extended,1004F564
patch=1,EE,200C2768,extended,D7F75301
patch=1,EE,200C276C,extended,13F56403
patch=1,EE,200C2770,extended,F61BF564
patch=1,EE,200C2774,extended,091004D7
patch=1,EE,200C2778,extended,5BD7F75B
patch=1,EE,200C277C,extended,E401D7F7
patch=1,EE,200C2780,extended,D7781BA4
patch=1,EE,200C2784,extended,01F56413
patch=1,EE,200C2788,extended,A40120A4
patch=1,EE,200C278C,extended,A46401A4
patch=1,EE,200C2790,extended,5BD7F75B
patch=1,EE,200C2794,extended,E401D5F6
patch=1,EE,200C2798,extended,F56413A4
patch=1,EE,200C279C,extended,01C7F75B
patch=1,EE,200C27A0,extended,6413A484
patch=1,EE,200C27A4,extended,24E40135
patch=1,EE,200C27A8,extended,13A4E400
patch=1,EE,200C27AC,extended,1000F564
patch=1,EE,200C27B0,extended,D7F75301
patch=1,EE,200C27B4,extended,33F56413
patch=1,EE,200C27B8,extended,F61BF564
patch=1,EE,200C27BC,extended,091004D7
patch=1,EE,200C27C0,extended,5BD7F75B
patch=1,EE,200C27C4,extended,E001D7F7
patch=1,EE,200C27C8,extended,D7781BA4
patch=1,EE,200C27CC,extended,01F56413
patch=1,EE,200C27D0,extended,000084A0
patch=1,EE,200C27D4,extended,A4E40100
patch=1,EE,200C27D8,extended,5BD7F75B
patch=1,EE,200C27DC,extended,E401D5F6
patch=1,EE,200C27E0,extended,F56413A0
patch=1,EE,200C27E4,extended,01C7F75B
patch=1,EE,200C27E8,extended,641384A4
patch=1,EE,200C27EC,extended,A4E40135
patch=1,EE,200C27F0,extended,11000001
patch=1,EE,200C27F4,extended,1004F564
patch=1,EE,200C27F8,extended,D7F75301
patch=1,EE,200C27FC,extended,13F56413
patch=1,EE,200C2800,extended,F65BF564
patch=1,EE,200C2804,extended,091084D7
patch=1,EE,200C2808,extended,5BD7F75B
patch=1,EE,200C280C,extended,0000D7F7
patch=1,EE,200C2810,extended,D7701B00
patch=1,EE,200C2814,extended,01F57413
patch=1,EE,200C2818,extended,A40100E0
patch=1,EE,200C281C,extended,008000A4
patch=1,EE,200C2820,extended,5BD6F75B
patch=1,EE,200C2824,extended,E401D7F6
patch=1,EE,200C2828,extended,FD6413A4
patch=1,EE,200C282C,extended,01D7F75B
patch=1,EE,200C2830,extended,6413A4C0
patch=1,EE,200C2834,extended,A4E40175
patch=1,EE,200C2838,extended,11A4E400
patch=1,EE,200C283C,extended,1080F564
patch=1,EE,200C2840,extended,D7F75309
patch=1,EE,200C2844,extended,13F56403
patch=1,EE,200C2848,extended,F71BF564
patch=1,EE,200C284C,extended,091004D7
patch=1,EE,200C2850,extended,5BD7F65B
patch=1,EE,200C2854,extended,E001D7F7
patch=1,EE,200C2858,extended,D7775BA4
patch=1,EE,200C285C,extended,00F56413
patch=1,EE,200C2860,extended,A4010020
patch=1,EE,200C2864,extended,000000A4
patch=1,EE,200C2868,extended,5BD7F75B
patch=1,EE,200C286C,extended,0000D5F7
patch=1,EE,200C2870,extended,F5641304
patch=1,EE,200C2874,extended,01C7F75B
patch=1,EE,200C2878,extended,641384E4
patch=1,EE,200C287C,extended,800000B5
patch=1,EE,200C2880,extended,13A4E400
patch=1,EE,200C2884,extended,1080F564
patch=1,EE,200C2888,extended,D7F75309
patch=1,EE,200C288C,extended,33F56403
patch=1,EE,200C2890,extended,F71BF564
patch=1,EE,200C2894,extended,091004D7
patch=1,EE,200C2898,extended,5BD7F75B
patch=1,EE,200C289C,extended,E001D7F7
patch=1,EE,200C28A0,extended,D7775BA4
patch=1,EE,200C28A4,extended,01F57413
patch=1,EE,200C28A8,extended,E401A4C4
patch=1,EE,200C28AC,extended,A46401A4
patch=1,EE,200C28B0,extended,5BD6F75B
patch=1,EE,200C28B4,extended,E401D5F7
patch=1,EE,200C28B8,extended,FD6413A0
patch=1,EE,200C28BC,extended,01C7F75B
patch=1,EE,200C28C0,extended,6413A4E4
patch=1,EE,200C28C4,extended,800000B5
patch=1,EE,200C28C8,extended,11A4E401
patch=1,EE,200C28CC,extended,1084F564
patch=1,EE,200C28D0,extended,D7F75B09
patch=1,EE,200C28D4,extended,33F56403
patch=1,EE,200C28D8,extended,F75BF564
patch=1,EE,200C28DC,extended,091004D7
patch=1,EE,200C28E0,extended,5BD7F65B
patch=1,EE,200C28E4,extended,E001D7F7
patch=1,EE,200C28E8,extended,D77F5BA4
patch=1,EE,200C28EC,extended,01F56413
patch=1,EE,200C28F0,extended,E401A4E4
patch=1,EE,200C28F4,extended,008000A4
patch=1,EE,200C28F8,extended,5BD6F75B
patch=1,EE,200C28FC,extended,E401D5F7
patch=1,EE,200C2900,extended,FD6413A4
patch=1,EE,200C2904,extended,00C7F75B
patch=1,EE,200C2908,extended,64132000
patch=1,EE,200C290C,extended,24E401F5
patch=1,EE,200C2910,extended,11000001
patch=1,EE,200C2914,extended,1084F564
patch=1,EE,200C2918,extended,D7F75B09
patch=1,EE,200C291C,extended,13F56403
patch=1,EE,200C2920,extended,F71BF564
patch=1,EE,200C2924,extended,091004D7
patch=1,EE,200C2928,extended,5BD7F75B
patch=1,EE,200C292C,extended,0400D7F7
patch=1,EE,200C2930,extended,D7715B00
patch=1,EE,200C2934,extended,00F56413
patch=1,EE,200C2938,extended,E4010020
patch=1,EE,200C293C,extended,24E401A4
patch=1,EE,200C2940,extended,5BD5F75B
patch=1,EE,200C2944,extended,0000D7F7
patch=1,EE,200C2948,extended,FD641300
patch=1,EE,200C294C,extended,00C7F75B
patch=1,EE,200C2950,extended,64132000
patch=1,EE,200C2954,extended,A4E401B5
patch=1,EE,200C2958,extended,11000001
patch=1,EE,200C295C,extended,1080F564
patch=1,EE,200C2960,extended,D7F75309
patch=1,EE,200C2964,extended,33F56403
patch=1,EE,200C2968,extended,F71BF564
patch=1,EE,200C296C,extended,091004D7
patch=1,EE,200C2970,extended,5BD7F75B
patch=1,EE,200C2974,extended,6001D7F5
patch=1,EE,200C2978,extended,D7795BA4
patch=1,EE,200C297C,extended,01F56413
patch=1,EE,200C2980,extended,A401A4E4
patch=1,EE,200C2984,extended,A4E401A4
patch=1,EE,200C2988,extended,5BD4F75B
patch=1,EE,200C298C,extended,E400D5F7
patch=1,EE,200C2990,extended,F56413A0
patch=1,EE,200C2994,extended,00D7F75B
patch=1,EE,200C2998,extended,6413A4A4
patch=1,EE,200C299C,extended,000000B5
patch=1,EE,200C29A0,extended,13A4E401
patch=1,EE,200C29A4,extended,1084F564
patch=1,EE,200C29A8,extended,D7F75309
patch=1,EE,200C29AC,extended,33F56403
patch=1,EE,200C29B0,extended,F71BF564
patch=1,EE,200C29B4,extended,091004D7
patch=1,EE,200C29B8,extended,5BD7F75B
patch=1,EE,200C29BC,extended,0400D7F7
patch=1,EE,200C29C0,extended,D7795B00
patch=1,EE,200C29C4,extended,01F56413
patch=1,EE,200C29C8,extended,A401A4C4
patch=1,EE,200C29CC,extended,24E401A4
patch=1,EE,200C29D0,extended,5BD4F75B
patch=1,EE,200C29D4,extended,E001D5F7
patch=1,EE,200C29D8,extended,F56413A0
patch=1,EE,200C29DC,extended,01D7F75B
patch=1,EE,200C29E0,extended,641384E4
patch=1,EE,200C29E4,extended,24E401F5
patch=1,EE,200C29E8,extended,13A4E001
patch=1,EE,200C29EC,extended,1084F560
patch=1,EE,200C29F0,extended,D7F75300
patch=1,EE,200C29F4,extended,33F56013
patch=1,EE,200C29F8,extended,F55BF564
patch=1,EE,200C29FC,extended,091004D7
patch=1,EE,200C2A00,extended,5BD7F75B
patch=1,EE,200C2A04,extended,E001D7F5
patch=1,EE,200C2A08,extended,D7711BA4
patch=1,EE,200C2A0C,extended,00F56413
patch=1,EE,200C2A10,extended,A0010020
patch=1,EE,200C2A14,extended,A46401A4
patch=1,EE,200C2A18,extended,5BD6F75B
patch=1,EE,200C2A1C,extended,E401D5F5
patch=1,EE,200C2A20,extended,FD6413A0
patch=1,EE,200C2A24,extended,00C7F75B
patch=1,EE,200C2A28,extended,64132000
patch=1,EE,200C2A2C,extended,24E40135
patch=1,EE,200C2A30,extended,13A4E000
patch=1,EE,200C2A34,extended,1080F560
patch=1,EE,200C2A38,extended,D7F75300
patch=1,EE,200C2A3C,extended,33F56003
patch=1,EE,200C2A40,extended,F55BF564
patch=1,EE,200C2A44,extended,091084D7
patch=1,EE,200C2A48,extended,5BD7F75B
patch=1,EE,200C2A4C,extended,E401D7F7
patch=1,EE,200C2A50,extended,D7791BA4
patch=1,EE,200C2A54,extended,01F56413
patch=1,EE,200C2A58,extended,A001A484
patch=1,EE,200C2A5C,extended,A4E401A4
patch=1,EE,200C2A60,extended,5BD6F75B
patch=1,EE,200C2A64,extended,E401D5F5
patch=1,EE,200C2A68,extended,FD6413A0
patch=1,EE,200C2A6C,extended,00D7F75B
patch=1,EE,200C2A70,extended,6413A0C0
patch=1,EE,200C2A74,extended,A4E40175
patch=1,EE,200C2A78,extended,11A4E000
patch=1,EE,200C2A7C,extended,1084F560
patch=1,EE,200C2A80,extended,D7F75300
patch=1,EE,200C2A84,extended,13F56003
patch=1,EE,200C2A88,extended,F51BF564
patch=1,EE,200C2A8C,extended,091004D7
patch=1,EE,200C2A90,extended,5BD7F65B
patch=1,EE,200C2A94,extended,E401D7F5
patch=1,EE,200C2A98,extended,D7791BA4
patch=1,EE,200C2A9C,extended,00F56413
patch=1,EE,200C2AA0,extended,A00184C4
patch=1,EE,200C2AA4,extended,A4E401A4
patch=1,EE,200C2AA8,extended,5BD6F75B
patch=1,EE,200C2AAC,extended,E401D5F5
patch=1,EE,200C2AB0,extended,F56413A0
patch=1,EE,200C2AB4,extended,01C7F75B
patch=1,EE,200C2AB8,extended,641384A4
patch=1,EE,200C2ABC,extended,00000075
patch=1,EE,200C2AC0,extended,11A4E401
patch=1,EE,200C2AC4,extended,0080F564
patch=1,EE,200C2AC8,extended,D7F71B08
patch=1,EE,200C2ACC,extended,13F56403
patch=1,EE,200C2AD0,extended,F51BF564
patch=1,EE,200C2AD4,extended,091004D7
patch=1,EE,200C2AD8,extended,1BD7F61B
patch=1,EE,200C2ADC,extended,E400D7F7
patch=1,EE,200C2AE0,extended,D7791BA4
patch=1,EE,200C2AE4,extended,01B56413
patch=1,EE,200C2AE8,extended,E401A4E4
patch=1,EE,200C2AEC,extended,A4E401A4
patch=1,EE,200C2AF0,extended,1BD7F71B
patch=1,EE,200C2AF4,extended,E401D5F5
patch=1,EE,200C2AF8,extended,F56413A0
patch=1,EE,200C2AFC,extended,01D7F71B
patch=1,EE,200C2B00,extended,6413A4E4
patch=1,EE,200C2B04,extended,24E401B5
patch=1,EE,200C2B08,extended,11A4E401
patch=1,EE,200C2B0C,extended,0084F564
patch=1,EE,200C2B10,extended,D7F71B08
patch=1,EE,200C2B14,extended,13F56413
patch=1,EE,200C2B18,extended,F51BF564
patch=1,EE,200C2B1C,extended,091004D7
patch=1,EE,200C2B20,extended,1BD7F61B
patch=1,EE,200C2B24,extended,E400D7F5
patch=1,EE,200C2B28,extended,D7791BA4
patch=1,EE,200C2B2C,extended,01B56413
patch=1,EE,200C2B30,extended,E401A4C4
patch=1,EE,200C2B34,extended,A46401A4
patch=1,EE,200C2B38,extended,1BD6F71B
patch=1,EE,200C2B3C,extended,E401D5F5
patch=1,EE,200C2B40,extended,FD6413A0
patch=1,EE,200C2B44,extended,00C7F71B
patch=1,EE,200C2B48,extended,64132000
patch=1,EE,200C2B4C,extended,24E401B5
patch=1,EE,200C2B50,extended,13000000
patch=1,EE,200C2B54,extended,0080F564
patch=1,EE,200C2B58,extended,D7F71B08
patch=1,EE,200C2B5C,extended,13F56403
patch=1,EE,200C2B60,extended,F51BF564
patch=1,EE,200C2B64,extended,091084D7
patch=1,EE,200C2B68,extended,1BD7F61B
patch=1,EE,200C2B6C,extended,E400D7F7
patch=1,EE,200C2B70,extended,D7791BA4
patch=1,EE,200C2B74,extended,00B57413
patch=1,EE,200C2B78,extended,A4010000
patch=1,EE,200C2B7C,extended,A4E401A4
patch=1,EE,200C2B80,extended,1BD6F71B
patch=1,EE,200C2B84,extended,E401D5F5
patch=1,EE,200C2B88,extended,FD6413A0
patch=1,EE,200C2B8C,extended,00D7F71B
patch=1,EE,200C2B90,extended,64132000
patch=1,EE,200C2B94,extended,A4E401B5
patch=1,EE,200C2B98,extended,13A4E401
patch=1,EE,200C2B9C,extended,1084F564
patch=1,EE,200C2BA0,extended,D7F71B09
patch=1,EE,200C2BA4,extended,13F56413
patch=1,EE,200C2BA8,extended,F71AF564
patch=1,EE,200C2BAC,extended,091004D7
patch=1,EE,200C2BB0,extended,1BD7F71B
patch=1,EE,200C2BB4,extended,E001D7F7
patch=1,EE,200C2BB8,extended,97731AA4
patch=1,EE,200C2BBC,extended,01F56413
patch=1,EE,200C2BC0,extended,A401A4C4
patch=1,EE,200C2BC4,extended,A46401A4
patch=1,EE,200C2BC8,extended,1BD6F71B
patch=1,EE,200C2BCC,extended,E401D5F7
patch=1,EE,200C2BD0,extended,FD6413A0
patch=1,EE,200C2BD4,extended,01D7F71B
patch=1,EE,200C2BD8,extended,6413A4E4
patch=1,EE,200C2BDC,extended,A4E401B4
patch=1,EE,200C2BE0,extended,13A4E400
patch=1,EE,200C2BE4,extended,1084F564
patch=1,EE,200C2BE8,extended,D7F71309
patch=1,EE,200C2BEC,extended,13F56403
patch=1,EE,200C2BF0,extended,F75AF564
patch=1,EE,200C2BF4,extended,091084D7
patch=1,EE,200C2BF8,extended,1BD7F71B
patch=1,EE,200C2BFC,extended,0000D7F5
patch=1,EE,200C2C00,extended,977B1A00
patch=1,EE,200C2C04,extended,00F56413
patch=1,EE,200C2C08,extended,00000000
patch=1,EE,200C2C0C,extended,00800000
patch=1,EE,200C2C10,extended,1BD6F71B
patch=1,EE,200C2C14,extended,0000D7F7
patch=1,EE,200C2C18,extended,F5641300
patch=1,EE,200C2C1C,extended,01D7F71B
patch=1,EE,200C2C20,extended,641384E4
patch=1,EE,200C2C24,extended,000000F5
patch=1,EE,200C2C28,extended,13A4E401
patch=1,EE,200C2C2C,extended,1080F564
patch=1,EE,200C2C30,extended,D7F71309
patch=1,EE,200C2C34,extended,13F56413
patch=1,EE,200C2C38,extended,F71AF564
patch=1,EE,200C2C3C,extended,091004D7
patch=1,EE,200C2C40,extended,1BD7F71B
patch=1,EE,200C2C44,extended,E001D7F5
patch=1,EE,200C2C48,extended,977B1AA4
patch=1,EE,200C2C4C,extended,01F56413
patch=1,EE,200C2C50,extended,A401A4E4
patch=1,EE,200C2C54,extended,A4E401A4
patch=1,EE,200C2C58,extended,1BD6F71B
patch=1,EE,200C2C5C,extended,E401D5F7
patch=1,EE,200C2C60,extended,FD6413A4
patch=1,EE,200C2C64,extended,00C7F71B
patch=1,EE,200C2C68,extended,64130000
patch=1,EE,200C2C6C,extended,24E401F4
patch=1,EE,200C2C70,extended,11A4E400
patch=1,EE,200C2C74,extended,1000F564
patch=1,EE,200C2C78,extended,D7F75B01
patch=1,EE,200C2C7C,extended,13F56403
patch=1,EE,200C2C80,extended,F65BF564
patch=1,EE,200C2C84,extended,091004D7
patch=1,EE,200C2C88,extended,5BD7F75B
patch=1,EE,200C2C8C,extended,E401D7F7
patch=1,EE,200C2C90,extended,D7701BA4
patch=1,EE,200C2C94,extended,00F57413
patch=1,EE,200C2C98,extended,E4010000
patch=1,EE,200C2C9C,extended,A4E401A4
patch=1,EE,200C2CA0,extended,5BD6F75B
patch=1,EE,200C2CA4,extended,E401D5F6
patch=1,EE,200C2CA8,extended,FD6413A0
patch=1,EE,200C2CAC,extended,00D7F75B
patch=1,EE,200C2CB0,extended,64130000
patch=1,EE,200C2CB4,extended,24E40175
patch=1,EE,200C2CB8,extended,11A4E400
patch=1,EE,200C2CBC,extended,1000F564
patch=1,EE,200C2CC0,extended,D7F75301
patch=1,EE,200C2CC4,extended,13F56403
patch=1,EE,200C2CC8,extended,F61BF564
patch=1,EE,200C2CCC,extended,091004D7
patch=1,EE,200C2CD0,extended,5BD7F65B
patch=1,EE,200C2CD4,extended,E401D7F7
patch=1,EE,200C2CD8,extended,D7701BA4
patch=1,EE,200C2CDC,extended,01F56413
patch=1,EE,200C2CE0,extended,40008484
patch=1,EE,200C2CE4,extended,A4640100
patch=1,EE,200C2CE8,extended,5BD6F75B
patch=1,EE,200C2CEC,extended,E401D5F6
patch=1,EE,200C2CF0,extended,F56413A0
patch=1,EE,200C2CF4,extended,01D7F75B
patch=1,EE,200C2CF8,extended,6413A4E4
patch=1,EE,200C2CFC,extended,24E40135
patch=1,EE,200C2D00,extended,13000000
patch=1,EE,200C2D04,extended,1000F564
patch=1,EE,200C2D08,extended,D7F75B01
patch=1,EE,200C2D0C,extended,33F56403
patch=1,EE,200C2D10,extended,F61BF564
patch=1,EE,200C2D14,extended,091084D7
patch=1,EE,200C2D18,extended,5BD7F75B
patch=1,EE,200C2D1C,extended,0400D7F7
patch=1,EE,200C2D20,extended,D7701B00
patch=1,EE,200C2D24,extended,01F57413
patch=1,EE,200C2D28,extended,A40184A0
patch=1,EE,200C2D2C,extended,000000A4
patch=1,EE,200C2D30,extended,5BD6F75B
patch=1,EE,200C2D34,extended,E401D5F6
patch=1,EE,200C2D38,extended,F56413A0
patch=1,EE,200C2D3C,extended,01C7F75B
patch=1,EE,200C2D40,extended,641384A4
patch=1,EE,200C2D44,extended,A4E40135
patch=1,EE,200C2D48,extended,11A4E401
patch=1,EE,200C2D4C,extended,1080F564
patch=1,EE,200C2D50,extended,D7F75B09
patch=1,EE,200C2D54,extended,13F56413
patch=1,EE,200C2D58,extended,F75BF564
patch=1,EE,200C2D5C,extended,091004D7
patch=1,EE,200C2D60,extended,5BD7F65B
patch=1,EE,200C2D64,extended,E401D7F5
patch=1,EE,200C2D68,extended,D7775BA4
patch=1,EE,200C2D6C,extended,00F56413
patch=1,EE,200C2D70,extended,A4010020
patch=1,EE,200C2D74,extended,008000A4
patch=1,EE,200C2D78,extended,5BD7F75B
patch=1,EE,200C2D7C,extended,0000D5F7
patch=1,EE,200C2D80,extended,FD641300
patch=1,EE,200C2D84,extended,01D7F75B
patch=1,EE,200C2D88,extended,641384E4
patch=1,EE,200C2D8C,extended,000000F5
patch=1,EE,200C2D90,extended,11A4E400
patch=1,EE,200C2D94,extended,1080F564
patch=1,EE,200C2D98,extended,D7F75B09
patch=1,EE,200C2D9C,extended,33F56403
patch=1,EE,200C2DA0,extended,F75BF564
patch=1,EE,200C2DA4,extended,091084D7
patch=1,EE,200C2DA8,extended,5BD7F75B
patch=1,EE,200C2DAC,extended,E001D7F7
patch=1,EE,200C2DB0,extended,D7775BA4
patch=1,EE,200C2DB4,extended,01F56413
patch=1,EE,200C2DB8,extended,A401A4E4
patch=1,EE,200C2DBC,extended,A4E401A4
patch=1,EE,200C2DC0,extended,5BD6F75B
patch=1,EE,200C2DC4,extended,E401D7F7
patch=1,EE,200C2DC8,extended,FD6413A0
patch=1,EE,200C2DCC,extended,01C7F75B
patch=1,EE,200C2DD0,extended,6413A4E4
patch=1,EE,200C2DD4,extended,000000B5
patch=1,EE,200C2DD8,extended,11A4E400
patch=1,EE,200C2DDC,extended,1080F564
patch=1,EE,200C2DE0,extended,D7F75309
patch=1,EE,200C2DE4,extended,33F56413
patch=1,EE,200C2DE8,extended,F75BF564
patch=1,EE,200C2DEC,extended,091004D7
patch=1,EE,200C2DF0,extended,5BD7F65B
patch=1,EE,200C2DF4,extended,E401D7F5
patch=1,EE,200C2DF8,extended,D77F5BA4
patch=1,EE,200C2DFC,extended,01F56413
patch=1,EE,200C2E00,extended,E401A4E4
patch=1,EE,200C2E04,extended,000000A4
patch=1,EE,200C2E08,extended,5BD7F75B
patch=1,EE,200C2E0C,extended,E401D5F7
patch=1,EE,200C2E10,extended,FD6413A4
patch=1,EE,200C2E14,extended,00C7F75B
patch=1,EE,200C2E18,extended,64132000
patch=1,EE,200C2E1C,extended,24E401B5
patch=1,EE,E003A222,extended,0057DA22
patch=1,EE,E0021010,extended,0057DA1C
patch=1,EE,2057DA24,extended,0C030800
patch=1,EE,2057DA28,extended,00000000
~~~~

### Perfect AI v17

The computer plays your Tournament round and tries to hole every shot. In our tests it finished -39 to -42, one round on each of the 12 main courses.

**It can run slowly.** The game stops while the AI thinks, and that doesn't mean it has crashed. Most searches take a few seconds, but some take minutes. The longest in our tests was 7 minutes. Turbo or turning off PCSX2's speed limit can help.

[Download Perfect AI v17](downloads/perfect-ai-v17.txt){ .md-button .md-button--primary download }

1. Open your `SCUS-97401_D7F42600.pnach` cheat file and paste the whole text at the end. Keep all 1,725 code lines in order.
2. Use a spare memory card. Scores, records and unlocks from these rounds may be saved.
3. Restart the game and turn the code on before you choose Tournament. It only works there.
4. Don't load an old save state, and turn off any other AI code.
5. Restart the game after turning it off.

It hasn't been tested on Samurai Golf Club. This is the version from archive 1.3, and it isn't in the current cheat file.

## May 2004 Alpha

[Download SCUS-97401_235155D7.pnach](downloads/SCUS-97401_235155D7.pnach){ .md-button .md-button--primary download }

### Unlock All Menus

Lets Shop, Options and the Single-Play and Data entries be selected.

~~~~text
[Unlock All Menus]
description=Lets Shop, Options and the Single-Play and Data entries be selected.
patch=1,EE,E0050001,extended,00563208
patch=1,EE,E0042402,extended,0056320A
patch=1,EE,E0030006,extended,0056320C
patch=1,EE,E0021462,extended,0056320E
patch=1,EE,20563208,extended,1000003D
patch=1,EE,2056320C,extended,24050001
~~~~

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

<p class="source-title">HOT SHOTS GOLF FORE! (PS2) - EXTRACTED ASSETS AND RESEARCH</p>

<p>Version 1.6 - Dec 30, 2026</p>

<p>A fan archive of everything pulled out of Hot Shots Golf Fore! for the PlayStation 2 (North American release): music, voices, sound effects, textures, 3D models, animations, cutscenes and fully rebuilt 3D courses, plus notes on how the game's files work.</p>

<p>Not affiliated with Sony or Clap Hanz. The game and all of its assets belong to Sony Interactive Entertainment / Clap Hanz. This is shared for preservation and fan interest only. No game disc or playable game is included: the mods in 14-mods are patches for your own copy of the game.</p>

## Before You Start

<ul>
<li>Download the whole folder and keep the structure as it is. The 3D course scenes link to models and textures in other folders (03-models, 02-images, 11-courses\_shared), so moving or renaming folders breaks them.
</li>
<li>02-images and 03-models are uploaded as zip files (02-images.zip, 03-models.zip) because they hold over 70,000 small files. Extract them right here, next to the other folders ("Extract here"), so you get 02-images\ and 03-models\ folders. The 3D course scenes need both.
</li>
<li>02-alpha-images.zip, 02-beta-images.zip and 03-alpha-models.zip are small and separate. Nothing else needs them.
</li>
<li>If Google Drive gives you several zip files when downloading, extract them all into the same folder.
</li>
<li>Labels marked "(likely)" or "(guess)" are best guesses. Voice-line file names are automatic speech transcriptions, so some may be inaccurate. The caddies' lines for normal golf were corrected by ear.
</li>
<li>Spotted a mistake, or have a correction, request or question about anything in this archive? Post it in #hsgf-archive on the Hot Shots Golf Discord.
</li></ul>

## What's in Each Folder

<p><strong>01-audio-wav</strong> All audio as WAV files, named by what they are:</p>
<table>
<tr><td>music\</td><td>course themes, menu music, jingles</td></tr>
<tr><td>sound\voice\cad\</td><td>caddie lines (one folder per caddie, e.g. "Mochi (pon)"), named with what they say</td></tr>
<tr><td>sound\voice\pc_game\</td><td>golfer lines (one folder per golfer, e.g. "Ratchet (rat)")</td></tr>
<tr><td>sound\voice\gaya\</td><td>gallery / crowd lines</td></tr>
<tr><td>sound\voice\me_ca, me_pc, ca_honor, pc_honor</td><td>menu and honor lines</td></tr>
<tr><td>sound\se - sound effects\</td><td>course and menu sound effects</td></tr>
<tr><td>sound\bgm - instruments\</td><td>the instrument samples the music is built from</td></tr>
<tr><td>unused\</td><td>audio the game never uses</td></tr>
</table>
<p><strong>music\soundtrack (tagged, extra reverb)\</strong> the 40 songs and 18 jingles as tagged</p>
<pre class="wrap">                                               FLAC files (WAV copies in wav\), with cover art and a little
                                               extra reverb
                         music\midi and soundfonts\   every song as a MIDI file, with a SoundFont
                                               (.sf2) made from that song's own instruments.
                                               See "how to play these.txt" in that folder.
                         music\midi and soundfonts\all instruments in one\
                                               NEW: every song's instruments in one SoundFont, and
                                               another in the standard MIDI order, for playing MIDIs
                                               from other games with this game's instruments.</pre>

<table>
<tr><td>02-images</td><td>Every texture and 2D graphic (about 31,000 PNGs), in the same folders as on the disc. Gallery spectator sprites are in 02-images\database\courseNN\gallery.</td></tr>
</table>

<table>
<tr><td>02-alpha-images</td><td>200 pictures from the May 2004 alpha that differ from the final game: loading tips, the shop, prizes, menus and online screens.</td></tr>
</table>

<table>
<tr><td>02-beta-images</td><td>Pictures from the June 2004, July 2004 and European betas that differ from the final games, such as the "Public Beta Version" title screen.</td></tr>
</table>

<p><strong>03-models</strong> 3D models as glTF (best) and OBJ, with textures:</p>
<p><strong>golfers\</strong> caddies\ ku\ all characters in every outfit and colour, with</p>
<table>
<tr><td></td><td>skeletons and facial expressions</td></tr>
<tr><td>world\</td><td>everything else: course terrain (per season), trees, buildings, props, creatures, clubs, carts, flags, menu objects</td></tr>
</table>

<table>
<tr><td>03-alpha-models</td><td>Models from the May 2004 alpha, as glTF and OBJ: the first Allan, Jak's Jak II outfit, 19 characters left over from Minna no Golf Online, the Wonderland signs, and the Statue of Liberty, Chrysler and Empire State buildings.</td></tr>
</table>

<table>
<tr><td>04-caddie-portraits</td><td>Renders of every caddie.</td></tr>
<tr><td>05-golfer-portraits</td><td>Renders of every golfer, named by golfer.</td></tr>
<tr><td>06-creature-portraits</td><td>Renders of the course animals and creatures.</td></tr>
<tr><td>07-cutscenes</td><td>The opening movie, Clap Hanz logo and ending credits as MP4. Also two Minna no Golf Online promos from the Minna no Golf 4 v1.04 disc.</td></tr>
</table>

<p><strong>08-animations</strong> Animated 3D models (glTF) and GIFs of every animation:</p>
<table>
<tr><td>golfers\</td><td>menu_golfers\</td><td>caddies\</td><td>ku\</td><td>creatures\</td><td>other\</td></tr>
</table>
<pre class="wrap">                         golfers also have "gifs from game cameras": celebrations filmed through the
                         game's own camera moves (the cameras are included in the glTF files too)
                         menu_golfers\   the main menu characters: Alex (the default one, not a
                         playable golfer), Phoebe, Brad and Renee
                         cameras\   every game camera move as glTF + CSV
                         creatures\_all creature gifs   all creature animations in one place</pre>

<table>
<tr><td>09-game-data</td><td>Raw game data files nobody needs to open, kept for reference (height maps, object placements, camera paths, texture animation tables).</td></tr>
</table>

<table>
<tr><td>10-height-maps</td><td>Overhead maps of every hole: a coloured course map (fairway, rough, green, bunkers, water, cart paths) and an elevation map. See _legend.txt. _course overviews\ has one picture per course with every hole side by side, with hole numbers and par.</td></tr>
</table>

<p><strong>11-courses</strong> The courses rebuilt in 3D from the game's own placement data:</p>
<table>
<tr><td>courseNN - Name\holes\hole NN (Season).gltf</td><td>one hole with sky and backdrop</td></tr>
</table>
<p><strong>courseNN - Name\&lt;Name&gt; - all holes (Season).gltf</strong> the whole course laid out in</p>
<pre class="wrap">                                                                          two rows (front 9 / back 9)
                       Each hole includes terrain, trees, buildings, props, creatures, the gallery,
                       the flag, and a "markers" group (pin positions, camera spots, area outlines).</pre>

<table>
<tr><td>12-game-text</td><td>All readable text from the game's program files: menu and shop text, online messages, developer/debug leftovers and Japanese text. Start with _highlights.txt (includes English translations of the Japanese text). The game's font is in 02-images\common\font.</td></tr>
</table>

<table>
<tr><td>12-alpha-game-text</td><td>All readable text from the May 2004 alpha, with early names and wording. Start with _highlights.txt.</td></tr>
</table>

<table>
<tr><td>12-beta-game-text</td><td>All readable text from the same three betas. Start with _highlights.txt.</td></tr>
</table>

<p><strong>13-info</strong> Tables and notes about the game:</p>
<p><strong><a href="../game/golfers/#exact-numbers">golfer names.csv</a></strong> golfer codes (pc00-pc23) and voice-folder codes</p>
<table>
<tr><td></td><td>with real names</td></tr>
<tr><td><a href="../game/golfers/#exact-numbers">golfer stats.csv</a></td><td>every golfer's power (carry yards), control, impact, spin and good/bad conditions, with the standard clubs, as shown in the game</td></tr>
<tr><td><a href="../game/caddies/#file-codes">caddie names.csv</a></td><td>the same for the caddies</td></tr>
<tr><td><a href="../guides/caddie-dialogue-trees/">caddie dialogue trees.txt</a></td><td>UPDATED: which caddie lines mean the shot is going in, safe or in trouble, and when each line plays</td></tr>
<tr><td><a href="../tables/hole-info/">hole info.csv</a></td><td>par, handicap (stroke index) and length of every hole on every course</td></tr>
<tr><td><a href="../game/items/#all-shop-prices">shop prices.csv</a></td><td>every shop item with its price in points, plus the items that are never sold</td></tr>
<tr><td><a href="../guides/shot-system/">shot system.txt</a></td><td>how the swing, impact, spin, ball flight, rolling and putting work, worked out from the game code</td></tr>
<tr><td><a href="../guides/wind-guide/">wind guide.txt</a></td><td>how windy each course gets in each season, the odds of each wind, and the holes where it leans one way</td></tr>
<tr><td><a href="../guides/version-differences/">version differences.txt</a></td><td>what changed between the Japanese, American, European and Korean games, plus the American beta and demo</td></tr>
<tr><td><a href="../guides/beta-differences/">beta differences.txt</a></td><td>every difference we found between the American beta and the final game</td></tr>
<tr><td>beta ... changes.csv</td><td>the same as tables: files, numbers and text</td></tr>
<tr><td><a href="../guides/early-builds/">early builds.txt</a></td><td>a May 2004 alpha, a July 2004 beta and a European beta compared with the final games, with links to the builds (the discs aren't included)</td></tr>
<tr><td>early build ... changes.csv</td><td>the same as tables: files and text</td></tr>
</table>
<p><strong>early builds\</strong> pictures of what changed, such as Jak's Jak II</p>
<table>
<tr><td></td><td>outfit and a different Allan</td></tr>
<tr><td>SCUS-97401_235155D7.pnach</td><td>PCSX2 cheat for the May 2004 alpha that opens its locked menus (it came with the alpha)</td></tr>
</table>
<p><strong><a href="../tables/mng4-national-tournament-passwords/">mng4 national tournament passwords.csv</a></strong> </p>
<table>
<tr><td></td><td>made passwords for Minna no Golf 4's National Tournament (see <a href="../guides/discoveries/">discoveries.txt</a>, section 17)</td></tr>
<tr><td><a href="../game/golfers/#exact-numbers">golfer stats (raw).csv</a></td><td>every golfer's exact stat values from the disc (power, control, impact, spin, curve, etc.)</td></tr>
<tr><td><a href="../game/items/#club-and-ball-numbers">club and ball stats.csv</a></td><td>every club's and ball's stat changes</td></tr>
<tr><td><a href="../tables/impact-windows/">impact windows.csv</a></td><td>inner / outer impact zone (in frames) for every golfer and club</td></tr>
<tr><td><a href="../guides/passwords/">passwords.txt</a> / .csv</td><td>all 102 passwords the game accepts, how they are made, and 32 loyalty passwords</td></tr>
<tr><td><a href="../guides/discoveries/">discoveries.txt</a></td><td>a secret unlock-everything name, shop stock rules, prizes, special rewards, Stage Trials, the AI's score plan, shot cameras, how points are scored, pin and flag sizes and more, from the game's code. The unlock rules are now tested in play; each section says what has been tested. Also the European version's frame rate and swing timing (section 16) and Minna no Golf 4's National Tournament passwords (section 17)</td></tr>
<tr><td>play your best round.pdf</td><td>a 32-page picture guide to impact, putting, aiming, wind, spin, HSG ranks and unlocks</td></tr>
<tr><td><a href="../guides/hsg-rank/">hsg rank.txt</a></td><td>how HSG ranks and XP work, and exactly what HSG Man needs</td></tr>
<tr><td><a href="../tables/vs-xp-table/">vs xp table.csv</a></td><td>the XP a VS win gives, by opponent, Normal or Hard, winning margin and your HSG title</td></tr>
<tr><td><a href="../guides/save-file-format/">save file format.txt</a></td><td>what's stored in the save file</td></tr>
<tr><td><a href="../guides/tournament-prizes/">tournament prizes.txt</a></td><td>all 38 Tournament prizes by rank, and how Stage Trials open</td></tr>
<tr><td><a href="../guides/unlock-conditions/">unlock conditions.txt</a></td><td>how golfers, courses, costumes and shop items are unlocked, and the rules of all 9 Stage Trials</td></tr>
<tr><td><a href="../guides/unused-content/">unused content.txt</a></td><td>objects, models, images and audio that are on the disc (or named in the developers' files) but never appear in the game</td></tr>
<tr><td>SCUS-97401_D7F42600.pnach</td><td>eight PCSX2 cheats for the USA game: Sam and Hubert's unused near-hole lines and a fix for dark bars in hardware renderers (both confirmed in play), "Give me some sugar" for every caddie line (just for fun, untested in play), wind up to 255, chip-in bonuses over 300 points, minigolf points without the 50 and 5 limits, a fix for rounds freezing on "Now Loading" at hole 1 with the gallery on, and copying other golfers' victory poses in replays, as in the Japanese version. Read the notes first</td></tr>
</table>

<p><strong>14-mods</strong> Patch files for your own ISO of the game (no game files):</p>
<p><strong>Sly Cooper mod (replaces Hubert).xdelta</strong> Sly from Sly 3 in Hubert's place,</p>
<pre class="wrap">                                                     with his tail, his cane as every club and his
                                                     own voice lines
                         Minna no Golf 4 English patch (beta)\   UPDATED: puts the Japanese version (v2.00)
                                                     in English: menus, text and pictures. The voices
                                                     stay in Japanese. Has its own README.txt
                       Read "how to install mods.txt" first.</pre>

<p><strong>15-history</strong> The game's history, with links to the sources:</p>
<table>
<tr><td><a href="../history/timeline/">timeline.txt</a></td><td>release dates in each region, when each disc was made, and when online play started and ended</td></tr>
<tr><td><a href="../history/critic-reviews/">critic reviews.txt</a></td><td>59 reviews with scores, short summaries and links</td></tr>
<tr><td><a href="../history/videos/">videos.txt</a></td><td>links to commercials, trailers and other promo videos, plus the 2004 PGA Tour event</td></tr>
<tr><td><a href="../history/legacy/">legacy.txt</a></td><td>guest characters, tie-ins, real golf links, sales and the series since then</td></tr>
<tr><td><a href="../history/records/">records.txt</a></td><td>UPDATED: the best scores on every course, minigolf records and rare shots</td></tr>
<tr><td><a href="../leaderboards/#how-to-read-them">score records.csv</a></td><td>the scores with links to every run and video</td></tr>
<tr><td><a href="../history/credits/">credits.txt</a></td><td>who made the game, the voice actors and their roles, and how the versions' credits differ</td></tr>
<tr><td><a href="../history/credits/#full-staff-list">credits.csv</a></td><td>every name in the credits of all the versions</td></tr>
<tr><td><a href="../history/credits/#voice-cast">voice cast.csv</a></td><td>the voice actors for each golfer and caddy</td></tr>
<tr><td><a href="../history/box-art/">box art.txt</a></td><td>the covers from every region, the magazine ad and the official art, with links</td></tr>
<tr><td><a href="../history/box-art/#serials-and-barcodes">box art.csv</a></td><td>every cover with its serial number and barcode</td></tr>
<tr><td>box art and ads\</td><td>the pictures:</td></tr>
<tr><td>covers\</td><td>box scans from the USA, Japan, Asia, Korea, Europe and Australia, and some discs with the biggest scans in "full quality (large)"</td></tr>
<tr><td>print ad\</td><td>the two-page American magazine ad</td></tr>
<tr><td>manual\</td><td>the whole American manual (PDF, 36 pages)</td></tr>
<tr><td>official art\</td><td>character art, the logo and 13 characters as wallpapers, plus the original files from Sony's 2005 press disc (art, screenshots, press texts)</td></tr>
</table>

<table>
<tr><td>16-typefaces</td><td>NEW: eleven fonts based on the game's lettering, such as the wooden menu signs, the score calls and the trophy names, to install or use on a website. Where the game never uses a letter, it was designed to match. Eight also come in an outlined copy, like in the game, and the score calls and ranks in all their colors. See README.txt and the preview pictures in that folder.</td></tr>
</table>

<table>
<tr><td>xb-tools</td><td>The Python tools used to extract and convert everything.</td></tr>
</table>

## How to Open Things

<p>Audio, images, GIFs and videos open with anything.</p>

<p>3D files (.gltf): use Blender (free, blender.org).</p>
<ol>
<li value="1">File &gt; Import &gt; glTF 2.0, and pick the .gltf file.
</li>
<li value="2">Switch the viewport to Material Preview (third sphere icon, top right) to see textures.
</li>
<li value="3">For course scenes, start with a single hole; the "all holes" files are big.
</li>
<li value="4">If you see lots of thin dashed lines, turn off Viewport Overlays &gt; Relationship Lines.
</li>
<li value="5">Characters: facial expressions are under Object Data &gt; Shape Keys. Animations: open a Dope Sheet, switch it to Action Editor, and pick an animation from the list.
</li>
<li value="6">Golfer files contain the game cameras: select e.g. "ga_bi_r00 Camera01" and press Ctrl+Numpad 0.
</li></ol>
<p class="line" style="margin-left:1em">Windows 3D Viewer can open single models but not the course scenes.</p>

## A Few Findings

<ul>
<li>Caddie "tells": the game simulates the whole shot the moment you hit it, so some caddie lines reveal that the ball is going in before it lands. 13-info\<a href="../guides/caddie-dialogue-trees/">caddie dialogue trees.txt</a> lists them.
</li>
<li>Entering AFGSHA as your player name unlocks everything. It was found in the game's code, and a player has thoroughly verified that it works. It's a name, not a password. Use a spare memory card or back up your save first. See 13-info\<a href="../guides/discoveries/">discoveries.txt</a>.
</li>
<li>All 102 passwords were worked out from the game's code. 32 of them give a character full loyalty. A player has thoroughly verified the loyalty passwords in the game. See 13-info\<a href="../guides/passwords/">passwords.txt</a>.
</li>
<li>Passing Stage Trials 1-8 gives you a new course each time, without buying it, unless you already own it. Found in the game's code and tested in play. See 13-info\<a href="../guides/unlock-conditions/">unlock conditions.txt</a>.
</li>
<li>HSG Man needs a birdie or better on all 450 holes (every course, front and back tees), plus 300 XP and the King rank. See 13-info\<a href="../guides/hsg-rank/">hsg rank.txt</a>, which credits NawidNation and Samiversal.
</li>
<li>One score jingle slot (j_06, most likely meant for double bogey) is empty and never used; double bogey and worse all share j_07.
</li>
<li>The golfers' real names come from the game's results-screen name plates. Three caddies go by short names in the files: "pon" is Mochi, "dax" is Daxter and "kay" is Kayla.
</li>
<li>Several models contain helper geometry the game never draws (collision boxes, marker triangles); it has been removed from these exports.
</li></ul>

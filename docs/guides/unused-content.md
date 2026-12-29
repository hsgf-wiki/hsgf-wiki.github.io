# Unused Content

<p class="source-title">UNUSED AND CUT CONTENT</p>

<p>What the disc holds that the game never shows, or that the course editor's object lists name but the disc doesn't include. It was found by checking each course's object catalogue (entry_cNN.txt, which the developers' course editor left behind) against the placement data that puts objects on each hole (plant_cNN_hNN_0.dat).</p>

<p>Romaji names are the developers' own. The translations in brackets are best guesses from the names.</p>

## 1. Cut Objects: In the Catalogue, Never Placed, Not on the Disc

<p>The editor lists these objects, but no hole uses them and the disc has no model for them. They were most likely planned and then dropped before release.</p>

<p class="line">All or most courses</p>
<table>
<tr><td>tonbo01, tonbo02, tonbo04</td><td>[bunker rakes]</td><td>courses 1-5, 9-13</td></tr>
<tr><td>tyoukoku04g/r/y, 05, 06</td><td>[sculptures]</td><td>courses 1, 11, 12</td></tr>
<tr><td>gall401-404</td><td>[a 4th set of gallery/crowd cards]</td><td>courses 1-12</td></tr>
</table>

<p class="line">Per course</p>
<table>
<tr><td>1 Mt. Sakura</td><td>v-44 (creature), souden</td></tr>
<tr><td>2 Aloha Beach</td><td>boat, cruiser and "cruser" (a typo duplicate), turibasi [rope bridge], g-tmark / g-tmark-b (tee markers)</td></tr>
<tr><td>3 Western Valley</td><td>gc-house01, gc-taru-b [barrel], c3-nanrock</td></tr>
<tr><td>4 Bagpipe Classic</td><td>haka01-04 [gravestones], flagpole, b-ballwasher, b-tmark / b-tmark-b</td></tr>
<tr><td>5 United Forest</td><td>o-car01/02, o-house01, o-koya01 [hut], o-ballwasher, o-tmark / o-tmark-b</td></tr>
<tr><td>6 Northern Fox</td><td>00nanohana [rapeseed flowers], c06-hana-red / c06-hana-yerrow [flowers], c06-sirakaba06 [white birch]</td></tr>
<tr><td>7 Day Dream</td><td>four-tower, lion, o-well [well], w-house2, ba-11 (creature)</td></tr>
<tr><td>8 Wild Green</td><td>c08-nebutu [probably a nebuta festival float]</td></tr>
<tr><td>9 Silk Road</td><td>c12-ballwasher</td></tr>
<tr><td>10 Blue Lagoon</td><td>canoe (as a prop; a canoe structure model does exist), toride [fort], zaihou1/5/6 [treasure], coin, g-tmark / g-tmark-b, c13-ballwasher</td></tr>
<tr><td>11 Fujizakura</td><td>holekanban01 [hole sign], stand_c11 [grandstand]</td></tr>
<tr><td>12 Kawana Hotel</td><td>souden</td></tr>
<tr><td>13 Samurai G.C.</td><td>c15-bench, c15-gomibako [bin], c15-haizara [ashtray], c15-ballwasher, keitora1/2 [small kei trucks], sea-house1 [beach hut]</td></tr>
<tr><td>14 Mini Golf 1</td><td>fujisan [Mt. Fuji], suisya / waterwheel [water wheel], yatai-03/04 [food stalls], okimono-01 [ornament], flag-04, niwaki [garden tree]</td></tr>
<tr><td>15 Mini Golf 2</td><td>w-wheel, coin, gc-house01, zaihou1/5/6</td></tr>
</table>

<p>Some names carry a different course number from the course they are listed on (c12- on 9, c13- on 10, c15- on 13), which suggests the course numbering was reshuffled during development.</p>

## 2. On the Disc but Never Placed on a Hole

<p>03-models\world\database\common has six models: direct, drop, kart [golf cart], obpile, target and undulation. No hole's placement data uses them. Some of them, such as the drop marker, the targets and the green undulation grid, are probably drawn by the game's code rather than placed, so they aren't necessarily unused.</p>

<p class="line">Some creature models are alternate versions (the "a" to "f" suffixes). They never appear in placement data, so the game probably swaps them in at runtime:</p>
<p class="line" style="margin-left:1em">b-07a white duck, b-08a mallard, b-10a black swan, m-45a to m-45f balloon (course 7)</p>

## 3. Test Images

<p>02-images\test has blow.png, check.png and locus.png. The game doesn't seem to show them; they look like debug or test graphics. "locus" probably means the ball's flight path.</p>

## 4. Unused Audio

<p>01-audio-wav\unused has 97 samples from the music banks that no music track plays. Their file names give the course, the season pair and a description of the sound and its pitch.</p>

## 5. Can't Be Checked From Data

<p>The files alone can't show unused menus or modes inside the program code. Those come from decompiling the game, which is still in progress. So far that has turned up a developer menu and unused betting modes (see <a href="../../guides/discoveries/">discoveries.txt</a>). 12-game-text holds every readable string, including debug text.</p>

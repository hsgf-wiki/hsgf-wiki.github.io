# Unused content

~~~~text
UNUSED AND CUT CONTENT
======================

What the disc holds that the game never shows, or that the course editor's object lists
name but the disc doesn't include. It was found by checking each course's object catalogue
(entry_cNN.txt, which the developers' course editor left behind) against the placement data
that puts objects on each hole (plant_cNN_hNN_0.dat).

Romaji names are the developers' own. The translations in brackets are best guesses from
the names.


1. CUT OBJECTS: IN THE CATALOGUE, NEVER PLACED, NOT ON THE DISC
---------------------------------------------------------------
The editor lists these objects, but no hole uses them and the disc has no model for them.
They were most likely planned and then dropped before release.

All or most courses
  tonbo01, tonbo02, tonbo04              [bunker rakes]     courses 1-5, 9-13
  tyoukoku04g/r/y, 05, 06                [sculptures]       courses 1, 11, 12
  gall401-404                            [a 4th set of gallery/crowd cards]  courses 1-12

Per course
  1  Mt. Sakura        v-44 (creature), souden
  2  Aloha Beach       boat, cruiser and "cruser" (a typo duplicate), turibasi [rope bridge],
                       g-tmark / g-tmark-b (tee markers)
  3  Western Valley    gc-house01, gc-taru-b [barrel], c3-nanrock
  4  Bagpipe Classic   haka01-04 [gravestones], flagpole, b-ballwasher, b-tmark / b-tmark-b
  5  United Forest     o-car01/02, o-house01, o-koya01 [hut], o-ballwasher, o-tmark / o-tmark-b
  6  Northern Fox      00nanohana [rapeseed flowers], c06-hana-red / c06-hana-yerrow [flowers],
                       c06-sirakaba06 [white birch]
  7  Day Dream         four-tower, lion, o-well [well], w-house2, ba-11 (creature)
  8  Wild Green        c08-nebutu [probably a nebuta festival float]
  9  Silk Road         c12-ballwasher
  10 Blue Lagoon       canoe (as a prop; a canoe structure model does exist), toride [fort],
                       zaihou1/5/6 [treasure], coin, g-tmark / g-tmark-b, c13-ballwasher
  11 Fujizakura        holekanban01 [hole sign], stand_c11 [grandstand]
  12 Kawana Hotel      souden
  13 Samurai G.C.      c15-bench, c15-gomibako [bin], c15-haizara [ashtray], c15-ballwasher,
                       keitora1/2 [small kei trucks], sea-house1 [beach hut]
  14 Mini Golf 1       fujisan [Mt. Fuji], suisya / waterwheel [water wheel], yatai-03/04
                       [food stalls], okimono-01 [ornament], flag-04, niwaki [garden tree]
  15 Mini Golf 2       w-wheel, coin, gc-house01, zaihou1/5/6

Some names carry a different course number from the course they are listed on (c12- on 9,
c13- on 10, c15- on 13), which suggests the course numbering was reshuffled during development.


2. ON THE DISC BUT NEVER PLACED ON A HOLE
-----------------------------------------
03-models\world\database\common has six models: direct, drop, kart [golf cart], obpile,
target and undulation. No hole's placement data uses them. Some of them, such as the drop
marker, the targets and the green undulation grid, are probably drawn by the game's code
rather than placed, so they aren't necessarily unused.

Some creature models are alternate versions (the "a" to "f" suffixes). They never appear in
placement data, so the game probably swaps them in at runtime:
  b-07a white duck, b-08a mallard, b-10a black swan, m-45a to m-45f balloon (course 7)


3. TEST IMAGES
--------------
02-images\test has blow.png, check.png and locus.png. The game doesn't seem to show them;
they look like debug or test graphics. "locus" probably means the ball's flight path.


4. UNUSED AUDIO
---------------
01-audio-wav\unused has 97 samples from the music banks that no music track plays. Their
file names give the course, the season pair and a description of the sound and its pitch.


5. CAN'T BE CHECKED FROM DATA
-----------------------------
Unused menus, modes or text inside the program code would need the game decompiled, which
it hasn't been. 12-game-text holds every readable string, including debug text.
~~~~

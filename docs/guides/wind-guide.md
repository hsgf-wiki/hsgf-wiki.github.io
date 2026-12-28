# Wind guide

~~~~text
HOT SHOTS GOLF FORE! - WIND GUIDE
=================================
How windy each course gets, from the North American game's code. The odds come from running the game's own
wind formula hundreds of thousands of times. It was also checked against real rounds in save states.
Wind is in meters per second, the number shown in the game.

THE SHORT VERSION
-----------------
* Mt. Sakura is the calmest course. United Forest and Day Dream are the windiest.
* United Forest and Day Dream never go below 3. Every other course can have no wind at all.
* 9 is the most you can get, and only United Forest and Day Dream reach it in a normal round.
* Winter is slightly windier everywhere. Silk Road is windier in fall and winter, Fujizakura in summer,
  and Kawana in winter.
* The wind for all 18 holes is picked when the round starts.

WIND RANGE BY COURSE AND SEASON
-------------------------------
The number in brackets is the average.

Course            Spring       Summer       Fall         Winter
Mt. Sakura        0-6 (2.6)    0-6 (2.6)    0-6 (2.6)    0-7 (2.9)
Aloha Beach       0-7 (3.4)    0-7 (3.4)    0-7 (3.4)    0-7 (3.7)
Western Valley    0-7 (3.4)    0-7 (3.4)    0-7 (3.4)    0-7 (3.7)
Bagpipe           0-8 (4.2)    0-8 (4.2)    0-8 (4.2)    0-8 (4.4)
United Forest     3-9 (5.5)    3-9 (5.5)    3-9 (5.5)    3-9 (5.7)
Northern Fox      0-7 (3.4)    0-7 (3.4)    0-7 (3.4)    0-7 (3.7)
Day Dream         3-9 (5.5)    3-9 (5.5)    3-9 (5.5)    3-9 (5.7)
Wild Green        0-8 (4.2)    0-8 (4.2)    0-8 (4.2)    0-8 (4.4)
Silk Road         0-7 (3.4)    0-7 (3.4)    0-8 (4.2)    0-8 (4.4)
Blue Lagoon       0-7 (3.4)    0-7 (3.4)    0-7 (3.4)    0-7 (3.7)
Fujizakura        0-7 (3.4)    0-8 (4.2)    0-7 (3.4)    0-7 (3.7)
Kawana            0-7 (3.4)    0-7 (3.4)    0-7 (3.4)    0-8 (4.4)
Samurai           0-7 (3.4)    0-7 (3.4)    0-7 (3.4)    0-7 (3.7)

HOW OFTEN EACH WIND COMES UP (%)
--------------------------------
Spring, summer and fall:

Range    0     1     2     3     4     5     6     7     8     9
0-6    5.6  21.2  21.0  21.1  21.1   8.3   1.7     -     -     -
0-7    3.0  14.1  14.1  14.0  28.8  14.7   8.1   3.3     -     -
0-8    1.7     -  16.9  17.0  17.0  28.6   9.0   6.4   3.3     -
3-9      -     -     -  13.1  13.2  26.4  24.2   9.6   7.9   5.5

The dash under 1 for 0-8 courses is real: outside winter, they never get a wind of exactly 1.
In winter, any wind under 7 has a 1 in 4 chance of going up by 1.

HOLES WHERE THE WIND LEANS ONE WAY
----------------------------------
On most holes, the wind can blow in any direction. On 32 holes, the game only picks from half of the
directions. "Headwind" and "tailwind" here mean compared with a straight line from the tee to the pin, so
they can differ from your tee shot on a hole that bends.

Always some headwind:
  Kawana          2, 5
Headwind 3 times out of 4:
  Aloha Beach     4, 13
  Kawana          3, 6, 8, 11, 12, 15
Always from the same side, headwind or tailwind equally often:
  Aloha Beach     6, 10
  Kawana          16
Tailwind 3 times out of 4:
  Aloha Beach     1, 2, 3, 9, 11, 16, 18
  Day Dream       1, 4, 10
  Silk Road       17, 18
  Blue Lagoon     1
  Kawana          1, 7, 17
Always some tailwind:
  Aloha Beach     17
  Day Dream       2
  Silk Road       16

The other courses have no holes like this. A wind can still be mostly sideways on any of these holes.

BREEZE AND WINDY
----------------
The wind can also be set weaker (Breeze) or stronger (Windy). A player confirmed both names. These ranges
come from the code and haven't been tested in play.

Normal range                    Breeze              Windy
0-6 (Mt. Sakura)                0-6, no change      0-8
0-7                             0-6                 3-9
0-8                             0-6                 7-9
3-9 (United Forest, Day Dream)  0-7                 7-9

In winter, Breeze can reach 7 on every course.

WHAT WIND DOES TO THE BALL
--------------------------
* A crosswind pushes the ball about twice as hard as a headwind or tailwind of the same number.
* A headwind pushes about 15% harder than a tailwind.
* Wind builds up with height and reaches full strength 20 m above where you hit from. Low shots feel less
  of it.
More about this is in "shot system.txt" and "discoveries.txt".

NOT CHECKED
-----------
Online play, tournaments that might set their own wind, minigolf, and the European, Japanese and Korean
versions.
~~~~

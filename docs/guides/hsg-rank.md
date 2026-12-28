# HSG rank

~~~~text
HOW HSG RANKS WORK - Hot Shots Golf Fore! (North American version)
==================================================================

QUICK ANSWER: HOW TO BECOME HSG MAN
-----------------------------------
You need all of these:
  1. 300 XP, the most you can have.
  2. The King tournament rank (stage 9), so you need to pass all nine Stage Trials.
  3. A BIRDIE OR BETTER ON EVERY HOLE OF ALL 13 COURSES, FROM BOTH THE FRONT AND BACK TEES. That's 18
     stars per course from each set of tees, or 9 on Samurai. They don't have to be in one round.
       12 courses x 18 holes + 9 holes on Samurai = 225 holes
       225 x 2 sets of tees                       = 450 holes in total
  4. The HSG Almighty title first, which also needs King. You can only go up one title per game.
  5. ONE MORE GAME that updates your rank after all of that. By the code, 0 XP from it is enough. LIKELY
     the round where you finish your last hole doesn't count (see "Saving").

You DON'T need Advanced Mode, full loyalty, albatrosses (double eagles) or every golfer beaten on Hard.

To get XP, win VS games or score well in Tournaments and Stage Trials. For those rounds, hard courses,
back tees and Advanced Mode give more XP, which matters most at high titles.

The 13 courses: Mt. Sakura, Aloha Beach, Western Valley, Bagpipe Classic, United Forest, Northern Fox,
Day Dream, Wild Green, Silk Road, Blue Lagoon, Fujizakura, Kawana and Samurai. Mini-golf doesn't count.


ABOUT THIS FILE
---------------
* The 16 HSG titles are separate from the tournament ranks (Rookie to King).
* "XP" and "rank points" are the same thing. As far as we know, the game never shows the total.
* The exact numbers and formulas come from the code, mainly GAME.BIN 0x67C2D0-0x67C5D8. Players found
  many of the rules first.
* Anything players haven't reported is untested, unless it says otherwise. "LIKELY" means it's partly a
  guess.


WHAT PLAYERS FOUND FIRST
------------------------
NAWIDNATION earned HSG Man and made a video guide (28 November 2024):
    https://www.youtube.com/watch?v=LmiWkQTlY5g
* You need every Stage Trial, 18 stars on every course from both the front and back tees, and 9 from both
  on Samurai. They tested Samurai and found it was needed. The code agrees. A star is 1 course
  experience.
* You don't need maximum loyalty, double eagles or every VS golfer beaten on Hard. Its player was HSG Man
  with almost no loyalty and some Hard golfers unbeaten. The HSG Man code doesn't check any of these.
* You get HSG Man "once you finish another round". This fits the saving order in the code.
* The narration and description don't say how much XP the player had.

SAMIVERSAL FOUND THE HIDDEN XP SYSTEM, as quoted in the video's description:
* XP goes from 0 to 300, with a new rank every 20. The code confirms this.
* VS wins give XP, with more for stronger opponents and bigger wins.
* They had 283 XP after meeting the other known requirements. That's enough for HSG Almighty, but not HSG
  Man. The 300 XP rule shows why stars and Stage Trials alone might not be enough.

@BRADIGAN commented that they got HSG Man after finally playing the short course, which also supports
Samurai being needed.

Two things in the description that the code answers:
* DO YOU NEED ALL THE CHARACTERS? The video wasn't sure. The HSG Man code doesn't check for them, but you
  may need to unlock opponents to play them in VS Mode.
* DO NEW BEST LETTER RANKS GIVE XP? Samiversal thought they might, from about B (-12). Only one piece of
  gameplay code was found that changes XP, and it doesn't use letter ranks or personal bests. For rounds,
  it uses your score, course, tees, mode and current title.
    - A good round can give XP and set a new best at the same time, so they can look connected.
    - At HSG Almighty, 12 under from the front tees in Normal Mode gives 1 XP on Wild Green, but 0 on
      Mt. Sakura.
    - By the formula, the same score gives the same XP again if your title and everything else are the
      same, whether or not it's a new best.


CHECKED AGAINST REAL SAVES (29 November 2026)
---------------------------------------------
NawidNation's saves were only read, not changed. Holes were counted the way the game does it (SYSTEM.BIN
0x2E4290). save file format.txt shows where each value is stored.

  Save            Title         XP   Tournament rank  Course experience
  HSG Man 1-4     HSG Man       300  King             450 of 450 in all four
  Extra save      HSG Almighty  300  King             450 of 450
  Test save       Sub-rank 2     23  Student           33 of 450

* ALL FOUR HSG MAN SAVES MEET EVERY SAVED REQUIREMENT. They're from one player and two are one game
  apart, so they aren't four separate tests. They show the final values, not the order things happened.
* THE HSG ALMIGHTY SAVE HAS EVERYTHING, BUT ISN'T HSG MAN YET. NawidNation believes they made it for the
  2024 video. It fits needing one more game, but doesn't show why. Any of these could cause it:
    - hole scores are saved after the rank check
    - the par 3 game (Samurai) skips the rank check
    - you can only go up one title per game
  Playing one more game on a COPY of it hasn't been tried yet (see "Tests you can try").
* YOU DON'T NEED ADVANCED MODE. All four HSG Man saves have 450 of 450 from Normal Mode scores alone.
* YOU DON'T NEED EVERY GOLFER BEATEN ON HARD. One HSG Man save has beaten only 9 of 24. The most in any
  save is 22, with Ratchet and Jak missing.
* YOU DON'T NEED FULL LOYALTY. Two HSG Man saves have it with only 4 of 24 golfers, and one of those has
  11 golfers with no recorded uses.
* All five of these HSG Man and HSG Almighty saves have all 24 golfers, so they can't show if that's
  needed. The HSG Man code doesn't check it.


THE TITLES
----------
You need this many rank points for each title:

  HSG Sub-rank 1      0        HSG Rank 4        160
  HSG Sub-rank 2     20        HSG Rank 5        180
  HSG Sub-rank 3     40        HSG Master        200
  HSG Sub-rank 4     60        HSG Shogun        220
  HSG Sub-rank 5     80        HSG King          240
  HSG Rank 1        100        HSG Mighty        260
  HSG Rank 2        120        HSG Almighty      280   also needs the King tournament rank
  HSG Rank 3        140        HSG Man           300   also needs King and full course experience

* HSG King (a title) and King (a tournament rank) are different things.
* One game gives 0 to 20 XP. You can't lose XP, so a bad game can't lower your rank.
* You can only go up one title per game, even with enough XP for more.
* Without King, you stop at HSG Mighty. Without full course experience, you stop at HSG Almighty. Your XP
  can still reach 300. Once you have everything else, each title only takes one game that updates your
  rank.
* At HSG Man, your XP stops changing.

In the code:
* The only code found in GAME.BIN that raises your title is at 0x67C5AC. No password or the AFGSHA name
  was found to set it directly, but they may help in other ways, such as unlocking courses.
* Memory: title 0x51BE99 (0-15), XP 0x51BE9A (16-bit, 0-300), tournament rank 0x51BE9C (0-9).


WHICH GAMES COUNT
-----------------
                       Rank points               Course experience
  Tournament           yes, from your score      yes
  Stage Trial          yes, pass or fail         yes
  VS Mode              yes, if you win           no
  Par 3 game (Samurai) no                        yes
  Training             no                        no
  Mini-golf            no                        no
  Multiplayer          no                        no

* THE LARGER CUP SETTING blocks score-based XP and course experience (0x2B7630). It makes the cup 1.857
  times bigger (0x55A3BC).
* The table is for normal offline games. Mode names come from the menu order and help text. A player
  confirmed that Samurai is the par 3 course. Online play wasn't traced, and some online games may not
  count.
* Game type 7 can also count if the value at 0x51BAC5 isn't 0. What it is isn't known.
* Quitting partway through hasn't been traced, so finish the round.


XP FROM TOURNAMENTS AND STAGE TRIALS
------------------------------------
  XP = title number + course number - your score against par     (kept between 0 and 20)

Being under par adds XP. For example, 10 under adds 10.

Add the number for your CURRENT title, which gets lower as you move up:

  Sub-rank 1   6     Sub-rank 5  -3     Rank 4  -11     King      -17
  Sub-rank 2   3     Rank 1      -5     Rank 5  -13     Mighty    -18
  Sub-rank 3   1     Rank 2      -7     Master  -15     Almighty  -19
  Sub-rank 4  -1     Rank 3      -9     Shogun  -16

Then add the course number:

  Course           Front  Back        Course           Front  Back
  Mt. Sakura           0     3        Wild Green           8    11
  Aloha Beach          2     5        Silk Road            5     8
  Western Valley       4     7        Blue Lagoon          6     9
  Bagpipe Classic      6     9        Fujizakura           0     3
  United Forest        8    12        Kawana               4     7
  Northern Fox         1     4        Samurai              0     0
  Day Dream           10    13

  ADVANCED MODE ADDS 7 MORE, except on Samurai, where it adds 3. (Samurai's numbers are on the disc, but
  its 9-hole par 3 game doesn't give XP.)

Examples at HSG Almighty:
  Day Dream, back tees, Advanced Mode, 5 under par:      -19 + 13 + 7 + 5 = 6 XP
  Mt. Sakura, front tees, Normal Mode, 18 under par:     -19 + 0 + 18 = -1, so 0 XP

At HSG Almighty, these scores give at least 1 XP. Each extra stroke under par gives 1 more, up to 20:

  Course           Front  Back  Front+Adv.  Back+Adv.
  Mt. Sakura         -20   -17         -13        -10
  Aloha Beach        -18   -15         -11         -8
  Western Valley     -16   -13          -9         -6
  Bagpipe Classic    -14   -11          -7         -4
  United Forest      -12    -8          -5         -1
  Northern Fox       -19   -16         -12         -9
  Day Dream          -10    -7          -3       even
  Wild Green         -12    -9          -5         -2
  Silk Road          -15   -12          -8         -5
  Blue Lagoon        -14   -11          -7         -4
  Fujizakura         -20   -17         -13        -10
  Kawana             -16   -13          -9         -6

Mirroring the course doesn't change these numbers.

The numbers are in GAME.BIN at 0x6BBC20 (titles) and SYSTEM.BIN at 0x363870 (front tees, then back tees,
then the Advanced Mode bonus, 15 values each).


"YOUR ROUND QUALITY WAS ... LEVEL."
-----------------------------------
This message rates ONE ROUND. It isn't your rank. Up to HSG Mighty, it tells you if you earned XP:

  YOU EARN XP WHEN YOUR ROUND QUALITY IS ABOVE YOUR CURRENT TITLE.

At HSG Rank 3, for example, a round rated HSG Rank 4 or higher gives XP. HSG Rank 3 or lower doesn't.

* This only works with no special rules on. The rating gets 2 strokes easier for each of these: +2 for
  rough, +2 for sand, +2 for hitting a tree, and no backspin. XP doesn't get this bonus, so a round can
  be rated higher than the XP it earns.
* Round quality stops at HSG Almighty. At that title, use the table above instead.
* The rating (GAME.BIN 0x67C5E0) and XP formulas agreed on all 17,934 combinations of title, course
  number and score that were checked.


XP FROM VS MODE
---------------
If you win:
  XP = (opponent level - your title number + 1) x 2     (kept between 0 and 20)
  Add 2 if you win by 4 or more holes (4UP), before the 0 to 20 limit.

* Title numbers here go from 0 (Sub-rank 1) to 14 (HSG Almighty), in the order listed above.
* Samiversal found that stronger opponents and bigger wins give more. In the code, the winning margin
  only adds one bonus of 2. It doesn't keep growing.
* If you lose, you get 0 XP, but the rank check still runs.
* VS XP TABLE.CSV HAS THE XP FOR EVERY OPPONENT at every title from Sub-rank 1 to HSG Almighty, for
  Normal and Hard, with and without the 4UP bonus. Only one result has been tested in play (Emma, below).
  The rest come from the formula. xb-tools\vs_xp_table.py makes the table from the disc.

Opponent levels:

  Golfer   Normal Hard     Golfer   Normal Hard     Golfer   Normal Hard
  Phoebe        0    0     Maya          7   10     Toni          4    8
  Mike          0    0     Falcon        7   10     T-Bone        8   11
  Emma          0    4     Renee         8   12     Lin           1    6
  Sam           3    8     Z             9   14     Louise        7   10
  Misaki        1    6     Mel           0    0     Zeus          7   10
  Brad          1    7     Allan         0    5     Hubert        2    7
  Chaos         5    9     Tiffany       0    0     Ratchet       9   12
  Regis         1    7     Kamala        6    9     Jak           9   13

* HARD MODE Z IS WORTH THE MOST. At HSG Almighty, beating Z gives 2 XP, or 4 with the 4UP bonus.
* At HSG Almighty, beating Hard Mode Jak gives 0 XP, or 2 with the bonus. Nobody else gives any.
* Ratchet and Jak have Hard levels on the disc, but the most complete save hasn't beaten either on Hard.
  Whether you can play them on Hard isn't known.

TESTED IN PLAY (2026-11-29): VS WINS GIVE XP
* NawidNation had 19 XP at Sub-rank 1 and beat Emma by 4UP. The save then had 23 XP (4 more) and
  Sub-rank 2. XP was read from the save before and after.
* Before the new XP was read, the formula predicted (0 - 0 + 1) x 2 + 2 = 4 XP for Normal Emma, or 12 for
  Hard. The player didn't say which mode it was, but only Normal matches. It matches exactly, including
  the 4UP bonus.
* The starting 19 XP came from a test cheat. The result shows the cheat was off for this match.
* This is one match. Other opponents, Hard Mode, smaller wins and losses are still untested.

In the code:
* The level numbers are in GAME.BIN at 0x6BBC30.
* LIKELY the second column is Hard Mode. It's used when the value at 0x51BAB8 is 20 or more, and the game
  uses the same check elsewhere when choosing which VS record to update.
* The four starting golfers (Phoebe, Mike, Mel and Tiffany) are all level 0. This fits the game, and is a
  good sign that the rows are matched to the right golfers.
* One extra check (bit 0 of 0x51BCE8, LIKELY whether player 1 is computer-controlled) can stop a VS game
  from counting.


COURSE EXPERIENCE (STARS)
-------------------------
This is the number of holes where your saved best score is UNDER PAR. It's counted separately for the
front and back tees (SYSTEM.BIN 0x2E4290).
* A birdie, eagle, albatross or hole-in-one each count once. Another birdie on the same hole doesn't add
  more.
* You don't need them all in one round. The game keeps your lowest score on each hole (0x2E3090), so a
  worse score later won't undo it.
* A birdie from the FRONT tees doesn't count for the BACK tees, or the other way round.
* Each set of tees has a Normal and an Advanced Mode record. A hole only needs to be under par in ONE of
  them, so you don't need Advanced Mode.
* Mirrored rounds use the same records. LIKELY each hole number counts the same, mirrored or not. This
  hasn't been tested.
* You need to unlock the back tees on all 13 courses. Course awards unlock back tees, mirrored courses
  and Advanced Mode. They also use holes under par, but need fewer (see section 4 of discoveries.txt).

"Course Experience Up" appears after a hole if you were under par and neither of those two records was
already under par (GAME.BIN 0x625044). These are the same two records the HSG Man check uses. The message
code doesn't check the game type itself. If it appears in a mode that doesn't save scores, that wouldn't
mean the hole was saved. Where the game allows the message wasn't traced.


SAVING: PLAY ONE MORE GAME AFTER YOUR LAST HOLE
-----------------------------------------------
  1. The results screen checks for a new title (GAME.BIN 0x669AC8).
  2. The menu code saves your hole scores afterwards (OFFMN.BIN 0x582850-0x582ACC).

HSG Man only checks saved scores. So LIKELY the round where you finish your last hole can't give it to
you, even with enough XP. This fits the video, but the exact order hasn't been tested on its own.

Play another Tournament, Stage Trial or VS game that counts. Even 0 XP or a lost VS game should work.


TESTS YOU CAN TRY
-----------------
Please post your results in #hsgf-archive. Back up your memory card first.

THE ONE-MORE-GAME TEST (nobody has tried it for this archive yet)
  You need an HSG Almighty save with 300 XP, King and all 450 holes.
  1. Use a COPY of the memory card, with all cheats off. Don't load a save state.
  2. Check that the title is HSG Almighty, then finish one normal offline VS match. Don't quit early.
  3. Write down if you won or lost, and if you became HSG Man.
  By the code, you should become HSG Man, EVEN IF YOU LOSE. A loss is the stronger test, because it should
  give 0 XP. This tests if one more game is enough, not why it's needed.

THE SAVING ORDER TEST
  Get to HSG Almighty with 300 XP, King and one hole left. Finish that hole in a Tournament or Stage
  Trial. See if you become HSG Man after that round or after the next game that counts.

THE TOURNAMENT XP TEST (if you aren't HSG Man)
  Write down your title, course, tees, mode and score, and your XP before and after a Tournament.
  Compare the change with the formula.

HOW TO READ YOUR XP
* From a memory card: open save1 to save5 in BASCUS-97401. Byte 73 is your title (0-15), bytes 74-75 are
  your XP (low byte first) and byte 76 is your tournament rank (0-9). Bytes count from 0 (MENU.BIN
  0x550DA0). In both saves checked after normal play, the title matched the XP: 52 XP was Sub-rank 3 and
  23 XP was Sub-rank 2. ONLY READ THE SAVE. Don't edit it, because it has a check value.
* From memory, if you're HSG Man: look for 15 at 0x51BE99, 300 at 0x51BE9A (2 bytes; 2C 01 in a memory
  viewer) and 9 at 0x51BE9C. You should also have 18 course experience from both sets of tees on every
  course, or 9 on Samurai.
* Values changed with cheats, or from someone else's save, don't test how you earned the title. You can
  still use someone else's save for the one-more-game test, but say so when you post your result.


CAN YOU CHANGE THE NAME OF A RANK?
----------------------------------
Not by editing the save. It only stores a title number from 0 to 15, not the name.
* The Status screen shows your HSG title as a PICTURE, not typed text, so you'd need to replace the
  picture. All 16 titles are in 02-images\menu\bmp\status_index.png, each in a space 128 pixels wide and
  24 high. The first starts at x 384, y 0, and the title number x 24 picks the row (OFFMN.BIN
  0x5AB434-0x5AB4C8).
* Some results messages use typed names from SYSTEM.BIN (pointers at 0x32BD50). Changing those won't
  change the Status screen. For HSG Man, the only offline use found is the promotion message, because
  round quality stops at HSG Almighty.


NOT KNOWN YET
-------------
* What game type 7 is, and how online games affect your rank.
* If you quit partway through a round, whether your hole scores are saved.
* Whether any other code can change your title, apart from loading a save.
~~~~

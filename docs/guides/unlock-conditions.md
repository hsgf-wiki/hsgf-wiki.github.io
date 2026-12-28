# Unlock conditions

~~~~text
UNLOCK CONDITIONS - Hot Shots Golf Fore!
=========================================

QUICK ANSWER
------------
  Golfers      beat them in VS Mode (Normal)
  Costumes     beat the golfer in Hard Mode, or buy the costume
  Shop items   most need a higher rank, more rounds or full loyalty
  Courses      pass Stage Trials 1-8, or play enough rounds to put them in the shop
  Kawana       play 10 rounds that count, on any course
  Loyalty      use a golfer or caddie often
  HSG titles   see hsg rank.txt

This comes from the game's help text (quoted exactly), the shop price table, the code and players. The
project owner reports that these unlock rules all work in the game (2026-12-02). discoveries.txt has the full stock list, prizes, special rewards and a secret
unlock-everything name.


GOLFERS AND COSTUMES (VS Mode)
------------------------------
* Beat a golfer in VS Mode (Normal) to unlock them.
* Beat them again in Hard Mode for their costume. The shop also sells costumes (see shop prices.csv).
* RATCHET AND JAK HAVE NO KNOWN COSTUMES, only slots in the item list. Whether you can play either on
  Hard isn't known.

The game's help text says:
  "Winning in Normal Mode with a character gives you the right to use that character."
  "Clear Normal Mode with an Easy or Complete Win."
  "Finish Easy Win to play the Hard Mode."
  "You can challenge this character in Hard Mode now."
  "Winning in Hard Mode gives you the right to play in costumes."
  "Defeated in Normal & Hard mode."
  "Character icons will change as the VS Mode progresses."


THE SHOP
--------
  "This Item is not yet in stock. It will become available as the game progresses."
  "Current points. (Use to make purchases in shops.)"

shop prices.csv lists all 84 items the shop sells, with their prices in points. The Pinch-hit Coupon
(1,000 points) is in stock from the start. A player saw it in the Rookie shop.

These are NEVER SOLD. Apart from the costume slots, you start with them or earn them another way:
  Clubs:     Standard Club, Beginners Club (and the Everybody's Club, used only in Easy Mode)
  Balls:     Standard Ball
  Courses:   Mt. Sakura C.C., Northern Fox C.C., Fujizakura C.C., Kawana Hotel G.C., Samurai Golf Club
  Caddies:   Amy, Bertha, Greg
  Costumes:  Ratchet's and Jak's slots (no known costumes)


WHEN SHOP ITEMS COME INTO STOCK (read from the code, tested in play)
--------------------------------------------------------------------
Tested in play (the user's report, 2026-12-02). The Rookie shop's stock, and four items after reaching Student, were also
confirmed in recorded tests.
* MOST CLUBS, BALLS, CADDIES AND EXTRAS need a tournament stage (0-9, from Rookie to King). Examples:
  Sophie at stage 4, Simon 5, Kayla and Clank 6, Mochi 7, Kaz and Daxter 9.
* A-CLASS AND SPECIAL CLUBS also need the class below.
* COURSES come from Stage Trials (next section) or this shop chain. Each needs rounds (probably finished
  rounds) on the one before it:
    Kawana > Aloha Beach > Silk Road > Western Valley > Blue Lagoon (5 rounds each)
    Blue Lagoon > Bagpipe Classic > Wild Green > United Forest > Day Dream (10 rounds each)
* MOST COSTUMES need full loyalty (10 uses of that golfer). Mel, Lin, Phoebe and Mike go by stage.
* CAPSULES need 5 or 10 rounds on a course, or 5 from the back tees.
* PASSWORDS can also put many items in stock (see passwords.txt).

Section 4 of discoveries.txt has each item's rule. xb-tools\shop_stock.py reads them from the disc.


STAGE TRIALS GIVE YOU COURSES (read from the code; names and rules from a player)
---------------------------------------------------------------------------------
* A Stage Trial opens when your stage progress reaches 100. It's for your current stage + 1.
* Passing takes you to the next stage and gives you a course. You own it straight away, without buying
  it or playing the shop's rounds. If you already own it, you get no course.
* Your score must be at or below the limit. It's probably your score against par.
* Trials 5-9 use the back tees.
* Tested in play: after passing trial 1, a player got Aloha Beach and the Student rank. The other trials'
  rewards were also tested in play (the user's report, 2026-12-02).

    Trial                  Played on        Score limit  Course you get
    1 Student              Fujizakura       +4           Aloha Beach Resort
    2 National Amateur     Aloha Beach      +1           Silk Road Classic
    3 World Amateur        Silk Road        +1           Western Valley C.C.
    4 Pro                  Western Valley   -3           Blue Lagoon C.C.
    5 Seeded Pro           Blue Lagoon      0            Bagpipe Classic
    6 National Champion    Bagpipe Classic  -3           Wild Green C.C.
    7 Major                Wild Green       -4           United Forest G.C.
    8 World Star           United Forest    -5           Day Dream G.C.
    9 King                 Day Dream        -6           none

    Special rules (the number in brackets is the rule setting on the disc):
    2  hitting a tree costs 2 strokes (0x4)
    3  Phoebe only (0x20)
    5  landing in a sand trap costs 2 strokes (0x2)
    6  landing in the rough costs 2 strokes (0x1); also needs 2,800 points (see below)
    7  Mel only (0x20)
    8  no backspin (0x10)
    Trials 1, 4 and 9 have no special rule, but trial 9 needs a chip-in birdie (see below).

* TRIAL 6 also needs at least 2,800 points in total (0x5127D8).
* TRIAL 9 also needs a chip-in birdie. The code checks for at least 1 hole under par with a flag set, so
  a chip-in for eagle or better should count too.
* MOCHI'S special reward makes the same check on at least 2 holes. A player confirmed this with chip-in
  birdies: one didn't work, but two did.

Where this comes from:
* A player who knows the trials gave their names and special rules, which all fit the rule settings. A
  player also explained the 2,800 points and trial 9's chip-in birdie. The code that sets the points
  total and the hole flag hasn't been traced.
* Stage progress is at 0x51BEA0. The trials are in SYSTEM.BIN 0x364E90, 20 bytes each. The course rewards
  are in GAME.BIN at 0x67C04C-0x67C0E0 and 0x6647A4-0x6647F0, with their table at 0x6BBC10.
* For 0x20, the setting's top byte is the golfer's number (0 = Phoebe, 12 = Mel).
* The no-backspin check (GAME.BIN 0x648978) removes any backspin from the shot. How the other rules are
  applied hasn't been fully traced.
* The Stage Trial course list doesn't include Kawana.


COURSES THAT AREN'T IN THE SHOP (read from the code, partly tested)
-------------------------------------------------------------------
YOU START WITH Mt. Sakura, Northern Fox, Fujizakura and Samurai. These and Mini Golf 1 were tested in
play. A new game gives these courses the same state as the starting clubs (SYSTEM.BIN
0x2E4D60-0x2E4D9C for the first three).

KAWANA HOTEL G.C. is a special reward. It takes 10 rounds that count, on any course. Tested in play (the user's report, 2026-12-02).
* In the code, if you don't own it, a games counter (0x51BEA4) needs to be at least 9 when the round's
  rewards are checked (GAME.BIN 0x67CF38-0x67CF74). This fits 10 rounds if each round is only added to the
  counter after its rewards are checked. That's likely: the only +1 found is in the menu code (OFFMN.BIN
  0x582820-0x58284C), but what calls it wasn't traced. So the 10th round that counts would be the first
  one checked with the counter at 9.
* These add 1: Tournament, Stage Trial, VS, the par 3 game (Samurai), mini-golf and one unidentified game
  type (7). Training and multiplayer don't (OFFMN.BIN 0x5BEF70, a menu routine). Mode names come from
  the menu order and help text.
* In a save checked before and after one VS win, the counter went from 4 to 5.
* LIKELY this is the "Total number of Tournament/VS/Mini-golf games played" record. It fits, but wasn't
  traced.


LOYALTY
-------
Using a golfer or caddie often raises their loyalty (the heart next to their name on the select screen).
  "Frequent use of a character or caddie will strengthen your bond with them. Many changes will follow."
  "The love to <name> becomes deep."


TOURNAMENT RANKS AND HSG TITLES
-------------------------------
The TOURNAMENT RANKS stored on the disc, in order:
  Rookie, Student, National Amateur, World Amateur, Pro, Seeded Pro, National Champion, Major,
  World Star, King

The HSG TITLES are a separate rank that you can earn offline (earlier versions called them online
titles). hsg rank.txt explains how to earn each one, including HSG Man:
  HSG Sub-rank 1-5, HSG Rank 1-5, HSG Master, HSG Shogun, HSG King, HSG Mighty, HSG Almighty, HSG Man


ODDITIES
--------
The master item list has a name, "Erika", that matches no golfer, caddie or item. Why isn't known. It
isn't a shop item: an earlier shop prices.csv gave the Pinch-hit Coupon's slot this name by mistake.


NOT DECODED YET
---------------
* What game type 7 is.
* Whether all the rounds that save records count towards courses and capsules.
If you know either of these from playing, post it in #hsgf-archive and it can be added.
~~~~

# Save file format

~~~~text
SAVE FILE FORMAT - Hot Shots Golf Fore! (North American version)
================================================================

QUICK ANSWER
------------
This shows where your progress is stored on the memory card. The most useful values are your HSG title
(byte 73), XP (bytes 74-75) and tournament rank (byte 76).

DON'T EDIT A SAVE BY HAND. The game compares a check value (byte 0x1F190) when it loads, so a changed
save may not load. Always back up your memory card first.

This comes from the code that builds each save (MENU.BIN 0x550DA0), compared with six real saves, which
were only read. "LIKELY" means it's partly a guess. Some parts haven't been worked out.


THE FILES
---------
* The save folder is BASCUS-97401.
* Your five save slots are save1 to save5, each 127,380 bytes (0x1F194). In the test save, the unused
  slots checked (save2 and save3) were all zeros.
* The other files include the memory card icons.


WHERE THINGS ARE
----------------
Byte numbers count from 0. "16-bit" and "32-bit" numbers are stored with the lowest byte first.

  Byte            Size               What it is
  0               1                  1 if the slot is in use
  1               up to 13           player name, in the game's own letters (A = 0x20, B = 0x21 ...)
  73              1                  HSG title, 0 (Sub-rank 1) to 15 (HSG Man)
  74              16-bit             HSG rank XP, 0 to 300
  76              1                  tournament rank, 0 (Rookie) to 9 (King)
  80              32-bit             Stage Trial progress (see section 4 of discoveries.txt)
  84              32-bit             games played (LIKELY "No. of Games" on the Status screen). In the
                                     code, this is the counter that unlocks Kawana at 9.
  88              16-bit             first-place finishes in Tournament mode, up to 999 (GAME.BIN
                                     0x67BE50). LIKELY "No. of Wins" on the Status screen.
  124             32-bit             points (LIKELY)
  128             59                 items, one byte each. Items 1-24 are the golfers' costumes, in the
                                     golfer order in golfer names.csv. See "States".
  187             1                  next to the items (LIKELY the number of Pinch-hit Coupons)
  212             13                 courses you own, in course order
  225             13                 back tees unlocked, 1 for each course
  238             13                 mirrored course unlocked, 1 for each course
  251             13                 Advanced Mode unlocked, 1 for each course
  264             10                 caddies you own, in the order in caddie names.csv (Amy first)
  274             10                 caddie loyalty state (see "Loyalty")
  284             24                 golfer states (see "Golfers")
  504             63,280             score and play records (see "Records")
  0xF928          2 x 32-bit         best Mini-golf 1 and 2 results, -1 if none. Higher is better
                                     (GAME.BIN 0x6630BC-0x66310C).
  0xF9E4          24 x 16-bit        times each golfer has been used
  0xFA14          10 x 16-bit        times each caddie has been used
  0xFA28          11 x 16-bit        Tournament games at each rank (Rookie first), then the total
  0x1F190         32-bit             check value

The 11 Tournament counters (SYSTEM.BIN 0x2E43F0) were checked in all six saves. The first 10 always added
up to the last one.


STATES
------
Items, courses and caddies use these numbers:
  1   what most items start with
  2   in stock
  3   in stock and already shown to you (LIKELY)
  4   owned
  5   owned from the start

The most complete save owns all 59 items except three, so it doesn't point to any hidden ones:
* Ratchet's and Jak's costume slots. Neither has a known costume, or a known way to unlock one.
* Item 58 (the Pinch-hit Coupon, which you buy and use up).


GOLFERS
-------
Each golfer has one byte, with a number in each half:
  low half    0 = not unlocked, 2 = usable, 3 = half loyalty (5+ uses), 4 = full loyalty (10+ uses)
  high half   2 = beaten on Hard in VS Mode, 0 = not beaten on Hard
For example, 0x24 means full loyalty and beaten on Hard. Written as a normal number, that's 36.
* In all six saves, every usable golfer's low half matched their number of uses.
* In the save with the most Hard wins (22), Ratchet's and Jak's high halves are still 0. It isn't known
  if you can beat them on Hard.


LOYALTY: CLANK AND DAXTER START WITH 10 USES
--------------------------------------------
A new game sets CLANK'S AND DAXTER'S USE COUNTS TO 10 (SYSTEM.BIN 0x2E12E4-0x2E12FC).
                                      CONFIRMED IN CODE AND IN A REAL SAVE
* The loyalty code treats 10 uses as full loyalty, so by that rule THEY START AT FULL LOYALTY.
* A test save that didn't own either of them had exactly 10 uses for each. The other unused caddies
  had 0.
* LIKELY this is why they're the only caddies without a loyalty password: they'd have nothing to gain.
* We haven't searched for whether anyone found this before.

Byte 274 holds the caddie loyalty states:
* Once you own them, the other eight caddies use the same steps as the golfers (2, 3 and 4).
* In saves that own Clank and Daxter, theirs stay at 1, even with 33 to 121 uses. What that 1 does, and
  whether the menu shows them at full loyalty, isn't known.


RECORDS
-------
From byte 504, there are 14 blocks of 4,520 bytes:
* Block 0 is LIKELY your overall totals.
* Blocks 1-13 are the courses, in this order: Mt. Sakura, Aloha Beach, Western Valley, Bagpipe Classic,
  United Forest, Northern Fox, Day Dream, Wild Green, Silk Road, Blue Lagoon, Fujizakura, Kawana and
  Samurai.

Each course block has five records of 904 bytes:
  +0      combined record for the course (LIKELY)
  +904    front tees, Normal Mode
  +1808   front tees, Advanced Mode
  +2712   back tees, Normal Mode
  +3616   back tees, Advanced Mode

Your best score on a hole, compared with par, is a signed 32-bit number at:
  504 + 4520 x (course + 1) + the record's number + 40 x hole + 36
* Courses count from 0 (Mt. Sakura) and holes count from 1. "The record's number" is the + number above.
* -1 is a birdie, -2 an eagle and -3 an albatross. In these saves, 99 LIKELY means there's no score.
* To get your course experience, count the holes where the Normal or Advanced record is below 0. Count
  each set of tees separately. hsg rank.txt explains what it's used for.


NOT WORKED OUT YET
------------------
* Most of the numbers in each record. They probably include drives, putts and perfect impacts.
* Bytes 90-123, 188-211 and 308-503, and most of the data after 0xFA3E.
* How the check value is calculated.
* What the caddie loyalty state of 1 means for Clank and Daxter.
~~~~

# Tournament prizes

~~~~text
TOURNAMENT PRIZES - Hot Shots Golf Fore! (North American version)
================================================================

QUICK ANSWER
------------
* Finish 1ST IN A TOURNAMENT to get a prize draw.
* It uses prizes you don't own yet, from your tournament rank and every rank before it.
* You own your prize straight away. It doesn't go to the shop first.
* For A-class and Special clubs, you need the class below first.
* If fewer than 9 prizes are left, one Pinch-hit Coupon is added.
* All of this was read from the code. The project owner reports that these rules work in the game (2026-12-02).

ALL 38 PRIZES
-------------
  0 Rookie             Big Air Club (B-class), Turbo Spin Club (B-class), Straight Ball, Wallpaper Set 1
  1 Student            100t Hammer Club (B-class), Beginners Ball, Big Air Ball, Mel's costume
  2 National Amateur   Pin Hole Club (B-class), Sidespin Ball, Tiffany's costume, Replay Cam A
  3 World Amateur      Pin Hole Ball, Turbo Spin Ball, Sophie, Wallpaper Set 2
  4 Pro                Turbo Spin Club (A-class), Infinity Club (B-class), Simon, HSG CD/Music
  5 Seeded Pro         Clank, Kayla, Extra Video, Replay Cam B
  6 National Champion  Big Air Club (A-class), Pin Hole Club (A-class), 100t Hammer Club (A-class), Landing Grid
  7 Major              Turbo Spin Club (Special), Infinity Club (A-class), Infinity Ball, Mike's costume
  8 World Star         Big Air Club (Special), Pin Hole Club (Special), Kaz, Daxter
  9 King               Infinity Club (Special), 100t Hammer Club (Special)

The prize list says Lin's costume at National Amateur, but the code gives Tiffany's instead. Why isn't known.

FINISH IN THE TOP 10 TO OPEN STAGE TRIALS
-----------------------------------------
Each top 10 Tournament finish adds progress, until you reach King. At 100, you can take your next Stage Trial. Passing
it takes 100 off. The game's name for this progress isn't known. This is how much each finish adds at each rank:

  Finish  Rookie  Student  Nat. Am.  World Am.  Pro  Seeded  Champion  Major  World Star
  1st         65       55        45         39   34      30        27     25          23
  2nd         42       35        29         25   22      19        17     16          14
  3rd         35       30        24         21   18      16        14     13          12
  4th         29       24        20         17   15      13        12     11          10
  5th         22       19        15         13   11      10         9      8           8
  6-10th      16       13        11          9    8       7         6      6           5

TWO SPECIAL REWARDS
-------------------
These come from meeting a goal, not from the prize draw. Both can also come into stock in the shop: Mini-golf 2 at
Major and Replay Cam C at World Star.
* MINI-GOLF 2: score 120 or more in one mini-golf round. On Mini-golf 1, the rating cutoffs are 200, 161, 120, 81 and
  41, so 120 is the third-highest. (Mini-golf 2 uses 250, 201, 151, 101 and 51.)
* REPLAY CAM C: chip in for par or better this round, and have a saved chip-in (par or better) on at least 4 other
  courses. They can be from different rounds. Any hole-out without the putter should count. This round can't be in VS
  Mode or mini-golf. Which modes save the chip-ins from other courses wasn't fully traced.

IN THE CODE (GAME.BIN, unless marked)
-------------------------------------
* Draw: 0x67B8B0 sets the value at 0x6D1C40 to 0 for 1st place in mode 2 (Tournament). 0x662190 then calls 0x67CB50, which
  builds the prize list. Prizes are at 0x6BBD40.
* Progress: 0x67C180, with its table at 0x6BBBA7 + 9 x finish + rank. Progress is saved at 0x51BEA0.
* Mini-golf 2: 0x67D1AC checks for mode 7 and at least 120 at 0x512502. 0x662190 shows that mode 7 is mini-golf: it
  saves nine hole scores, play counts and holes-in-one. It also saves this value as the best total if it's
  higher (0x52B780 or 0x52B784). The cutoffs are in SYSTEM.BIN at 0x32B190.
* Replay Cam C: 0x67D8B0-0x67D96C checks +772 in this round's record (0x5127E4) and the other courses' saved records. +772
  is the longest chip-in. 0x5643A8-0x5644B8 updates it when the ball is holed without the putter (club 13), for par or
  better, if the starting distance to the pin is longer. OFFMN.BIN 0x5B5C80 converts it to yards.
~~~~

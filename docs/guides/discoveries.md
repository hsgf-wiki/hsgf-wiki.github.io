# Discoveries

~~~~text
DISCOVERIES - Hot Shots Golf Fore! (North American version, SCUS-97401)
=====================================================================

Things found by reading the game's program files.

WHERE TO LOOK
  1  AFGSHA, the secret name that unlocks everything
  2  Prizes                                3  Special rewards, such as Mochi and the capsules
  4  Courses, shop stock, Stage Trials and course awards
  5  The Beginners and Everybody's Clubs   6  The search for more passwords
  7  The reset buttons and developer menu  8  The unused betting modes
  9  How the AI holes shots, the aiming grid, wind and impact icons
  10 The voice line that means the ball is in, or will stop very close
  11 Do caddies or costumes affect your shot?
  12 The AI's score plan, and how far it can go
  13 Shot cameras: what they mean, and which ones give the result away
  14 Points: how every shot is scored during a round, and how water bounces work
  15 Pin, flag, rising and homing shots, with the exact pin and flag sizes
  16 PAL timing: the European version's frame rate, swing meter and physics
  17 Minna no Golf 4's National Tournament mode and its passwords (Japanese version)
  LEADS, at the end, lists what's done and what's still open.

Each finding is marked:
  CONFIRMED IN CODE   read directly from the program or its data
  LIKELY              fits the code, but one step is an interpretation
  UNTESTED            nobody has tried it in the game for this archive yet
  TESTED IN PLAY      the project owner reported that it works in the game
  OPEN                not worked out yet

Scripts in xb-tools (they don't test anything in the game):
* unlock_tables.py re-checks parts of sections 1 and 2, and section 5's club values. shop_stock.py
  re-checks the shop rules in section 4.
* For section 9, compare_hole1.py runs full shots with the game's own code (using ee_emu.py), cup_hole1.py
  adds the cup and flagstick, chipin_hole1.py finds chip-in aims and their chances, hole1_shot_sim.py
  tests the recorded SW shot, and wind_drift.py is a first-landing check. They only print.
* find_secret_name.py looks for a name like AFGSHA in other versions (section 1).
* mng4_passwords.py decodes and makes Minna no Golf 4 National Tournament passwords (section 17).


1. A SECRET NAME: AFGSHA
------------------------
In short: enter AFGSHA as your player name and the game unlocks everything.
                                      CONFIRMED IN CODE AND IN PLAY
WARNING: use a spare memory card, or back up your save first. It changes your progress, and there may be
no way to undo it.

* After it was found in the code, a player entered it and everything was unlocked. They've since verified
  it thoroughly (individual checks aren't listed here).
* The code stores the name in capitals. Small letters haven't been reported.
* IT'S A NAME, NOT A PASSWORD. It isn't one of the 102 passwords, and the Password screen never checks for
  it. The same player tried AFGSHA and AHSGFA there first, and neither worked.
* AFGSHA is AHSGFA (HSGF with an A on each end) backwards. The name check doesn't look for AHSGFA.
* The only way to the name screen found in the menu code is from menu screen 15 (result 0), LIKELY when
  you make a new save. Changing the name on an existing save wasn't traced.

What it does (OFFMN.BIN 0x58FE00)
* Golfers: calls the golfer unlock function for all 24. It also raises golfers' and caddies' use counts
  (probably loyalty).
* Clubs: sets them to state 4 (owned), asking for class 3. The game caps the Standard, Beginners and
  Everybody's clubs at class 1.
* Balls, courses and caddies: sets them all to owned. Any in state 5 (owned from the start) stay that way.
* Course awards: sets all three on every course: mirrored, back tees and Advanced Mode (section 4).
* Sets all 59 "items" (costumes, capsules, extras) to owned, except the Pinch-hit Coupon. It keeps adding
  coupons until the game accepts no more.
* Sets a block of other flags (meaning not known) and changes the VS Mode records.

How the check works
* MENU.BIN 0x546330 copies the name and compares it with hidden text at 0x55C9A8. On a match, it makes two
  calls that look like sound effects, then calls 0x58FE00.
* The text uses the game's own character codes: 20 25 26 32 27 20. SYSTEM.BIN's letter-to-code table
  (0x32A9D0) and the Password screen's separate one (0x32B860) both decode it as AFGSHA, and the default
  name beside it (0x55C9A0) as "HSG F".
* OFFMN.BIN and ONMN.BIN share one memory slot (0x55FB80). The menu loads OFFMN.BIN when it starts, unless
  it's starting on screen 19 (0x53D85C-0x53D898), so the unlock routine should normally be there.
* MENU.BIN calls the save reset (SYSTEM.BIN 0x2E10E0) from two places: menu start type 0 (0x53D744) and
  screen 2 (0x55247C). After you accept a name (screen 16), the menu goes to screen 15 instead. Whether
  screen 15's own code changes the save data wasn't checked.

Was it already known? As far as we can tell, this name wasn't documented before.
* A player checked The Cutting Room Floor (tcrf.net), and it doesn't show AFGSHA.
* WEB SEARCHES THAT FOUND NOTHING: two on 2026-11-28, one of only tcrf.net, four on 2026-11-29 (English
  and Japanese, including forum terms), and more for Neoseeker (including its forums), GameFAQs and
  GameSpot, NeoGAF, Operation Sports, GBAtemp, PSX-Place and older cheat sites.
* PAGES WITHOUT A MATCH: the four readable cheat pages (AbsolutCheats, innerfasr, uw.netlify.app and
  xneo.jp), and five more. The text on three of the four Japanese ones in those five was garbled.
* BLOCKED: GameFAQs' cheats page and Japanese password list, Neoseeker's cheat page and a ResetEra thread.
* LIMITS: a search of GameFAQs' message board showed no threads, but it wasn't clear if it worked. The
  search tool only covers indexed pages, not every old thread, and can't reach Reddit, IGN, GameSpy or the
  Wayback Machine. Magazines, closed forums and private chats weren't searched, so an earlier mention
  can't be ruled out.
* Similar name codes on cheat sites: 2GSH (Hot Shots Golf 2) and 5TNEPO (Open Tee, PSP).

Other versions of the game                            CONFIRMED IN CODE (2026-12-06), UNTESTED in play
xb-tools\find_secret_name.py was run on each disc (all match Redump):
      Version                                  Secret name     Name check (MENU.BIN)
      Hot Shots Golf Fore! (USA)               AFGSHA          0x546370
      US beta (2004-06-09, SCUS-97427)         AFGSHA          0x4FA4A0
      US demo (SCUS-97430)                     AFGSHA          0x442450
      Minna no Golf 4 v1.04 (Japan)            ＡるごんみＡ    0x48E7D0 (unlock routine 0x4CA750)
      Minna no Golf 4 v2.00 (Japan)            ＡるごんみＡ    0x48E750
      Everybody's Golf (Europe, SCES-52582)    none found
      Everybody's Golf 4 (Korea, SCKA-20057)   none found
* THE JAPANESE NAME is a full-width capital Ａ, the hiragana る ご ん み (ru, go, n, mi), and another Ａ. Its
  codes are 20 8C 59 9A 81 20. They were decoded with the Japanese version's code-to-character table
  (SYSTEM.BIN file offset 0xEB610), where the A-Z letters and both kana sets line up exactly.
* THE PATTERN: both names are the title backwards between two A's. AFGSHA backwards is A-HSGF-A, and
  ＡるごんみＡ backwards is A-みんごる-A ("Mingol", the Japanese nickname for Minna no Golf).
* EUROPE AND KOREA: neither has the name check, and neither has a copy of the unlock routine it calls.
  LIKELY removed from those versions. Not proven: the code could be written differently there.
* Minna no Golf Online (Japan) has no name check either.
* find_secret_name.py can't show Japanese kana yet. It prints the raw codes.

Another routine (SYSTEM.BIN 0x2E2CF0) also unlocks a lot, but only a developer setup routine calls it,
and the released game skips that (section 7).


2. PRIZES, NOT SHOP STOCK
-------------------------
In short: finishing 1st in a Tournament gives you a prize draw, with something from your rank or below. It
uses 38 prizes (GAME.BIN 0x6BBD40), each with a lowest stage (0-9, Rookie to King; see section 4).
                                      CONFIRMED IN CODE, and TESTED IN PLAY (the user's report, 2026-12-02).
                                      The draw is for 1st place in mode 2 (Tournament): 0x67B8B0 and 0x662190.

  Stage 0  Big Air Club (B), Turbo Spin Club (B), Straight Ball, Wallpaper Set 1
  Stage 1  100t Hammer Club (B), Beginners Ball, Big Air Ball, Mel's costume
  Stage 2  Pin Hole Club (B), Sidespin Ball, Tiffany's costume (see below), Replay Cam A
  Stage 3  Pin Hole Ball, Turbo Spin Ball, Sophie, Wallpaper Set 2
  Stage 4  Turbo Spin Club (A), Infinity Club (B), Simon, HSG CD/Music
  Stage 5  Clank, Kayla, Extra Video, Replay Cam B
  Stage 6  Big Air Club (A), Pin Hole Club (A), 100t Hammer Club (A), Landing Grid
  Stage 7  Turbo Spin Club (Special), Infinity Club (A), Infinity Ball, Mike's costume
  Stage 8  Big Air Club (Special), Pin Hole Club (Special), Kaz, Daxter
  Stage 9  Infinity Club (Special), 100t Hammer Club (Special)

* 0x67CB50 lists every prize at or below your stage (byte 0x51BE9C) that you don't own. For clubs, you
  must already have the class below. If there are fewer than 9, it adds one Pinch-hit Coupon. Then it
  shuffles the list.
* You own your prize (0x67DC10) straight away. It isn't put in the shop.
* Password XKWGFZ, "lowers the tournament stage", is handled by code that changes the same byte.
* Swapped prize: at stage 2, the table says Lin's costume (reward 69). The ownership check (0x67CBAC) and
  the code that gives the prize (0x6659E4) both replace it with Tiffany's (reward 65). The reason isn't
  known.


3. SPECIAL REWARDS
------------------
In short: 25 rewards each have their own rule. You own them straight away.
                                      CONFIRMED IN CODE, except where marked. All of these rules were
                                      TESTED IN PLAY (the user's report, 2026-12-02). Mochi and Menu Character
                                      Phoebe were also confirmed in recorded tests.
After a game, 0x67CE40 checks them using a list at 0x6BBD90.

  Capsule 01   Blue Lagoon, 7 under or better
  Capsule 02   Western Valley, 10 under or better
  Capsule 03   Wild Green, 5 under or better, + back tees
  Capsule 04   Blue Lagoon, 7 under or better, + back tees
  Capsule 05   Silk Road, 7 under or better
  Capsule 06   Wild Green, 5 under or better
  Capsule 07   Silk Road, 10 under or better, + back tees
  Capsule 08   United Forest, 7 under or better
  Capsule 09   Aloha Beach, 12 under or better
  Capsule 10   Day Dream, 5 under or better, + back tees
  Capsule 11   Day Dream, 5 under or better

  Extra Pose Cam          a hole-in-one
  Extra Swing Cam         a hole at 3 under par or better (an albatross)
  Menu Character Phoebe   any course, 5 under or better
  Menu Character Brad     a VS win, with Brad beaten (Normal)
  Menu Character Renee    a VS win, with Renee beaten (Normal)
  HSG Rules               a VS win, with 3 golfers beaten (Normal)*
  Hecklets                a VS win, with 5 golfers beaten (Normal)*
  HSG CD/Voice            a VS win, with every golfer beaten (Normal)*
  Phoebe's costume        a VS win, with 3 golfers beaten (Hard)*
  Voice Changer           a VS win, with 5 golfers beaten (Hard)*
  * Phoebe, Mike, Mel and Tiffany don't count towards these.

  Kawana Hotel G.C.       10 rounds that count, on any course (TESTED IN PLAY). In the code, a counter (0x51BEA4) must
                          be at least 9 when the round's rewards are checked (0x67CF64, GAME.BIN). LIKELY
                          this round is only added afterwards, back at the menu, so the 10th round is
                          the first one checked at 9. A menu routine (OFFMN.BIN 0x5827F0) adds 1 to it
                          for game types 0, 1, 2 and 4-7 (OFFMN.BIN 0x5BEF70): Tournament, Stage Trial,
                          VS, the par 3 game (Samurai), mini-golf (5 and 6) and type 7 (OPEN). Training
                          and multiplayer don't count. LIKELY it's the "games played" record.
  Mini-golf 2             score 120 or more in one mini-golf round. Mode 7 is mini-golf (0x662190 saves its hole
                          scores and best totals), and 0x512502 is the round's total. On Mini-golf 1, the
                          rating cutoffs are 200, 161, 120, 81 and 41 (SYSTEM.BIN 0x32B190).
  Mochi                   2 chip-ins for birdie or better in one round (see below)
  Replay Cam C            chip in for par or better this round (not VS or mini-golf), with a saved chip-in on at
                          least 4 other courses. +772 in each course record is the longest chip-in (0x5643A8-
                          0x5644B8: holed without the putter, par or better, longer than before; 0x67D8B0).

MOCHI (not in mode 4 or 7) needs at least 2 holes under par that also have the flag at +36 set. Going by
Stage Trial 9 (section 4), the flag marks a chip-in.
* CONFIRMED IN PLAY (2026-11-29): one chip-in birdie didn't unlock Mochi, but two did.
* A player who has seen this reward thinks it's called a chip-in award. They say the game never says how
  many you need.

What the rules mean
* These are LIKELY, not confirmed: "score" is your total against par, mode 4 is VS Mode, "a VS win" means
  the result value is 0, "beaten" means the golfer's VS record is 2, and the course number in memory
  starts at 1. There are two sets of VS records; which is Normal and which is Hard is also LIKELY.
* The capsules, Menu Character Phoebe, Extra Pose Cam and Extra Swing Cam can't be earned in mode 4 or 7.
* "+ back tees" is confirmed: the setting at 0x51BCD3 must be on, and the game's debug page shows it as
  TEE: FRONT or BACK (0x593FA4).
* Unused rule: the code has a rule for Daxter, but Daxter isn't in the list, so this check never reaches
  it. Daxter is a stage 8 prize instead.


4. COURSES, SHOP STOCK, STAGE TRIALS AND COURSE AWARDS
------------------------------------------------------
STARTING COURSES AND CHARACTERS       Courses: CONFIRMED IN CODE AND IN PLAY. The rest: seen in play.
* You start with Mt. Sakura, Northern Fox, Fujizakura and Samurai. New-game setup (SYSTEM.BIN, 0x2E4CE8
  onward) gives them the same state (5) as the starting clubs, ball and caddies.
* A player's new save (2026-11-29) had those four courses and Mini Golf 1. Its golfers were Phoebe, Mike,
  Mel and Tiffany (the four that don't count in section 3), and its caddies were Amy, Bertha and Greg.
* Kawana: 10 rounds that count, on any course (see section 3). TESTED IN PLAY (the user's report, 2026-12-02).

HOW THE SHOP WORKS                    CONFIRMED IN CODE, except where marked
* Item states: 1 = the setting most items start with, 2 = in stock (set by shop passwords and by the rules
  below), 4 = owned, 5 = owned from the start. The shop code changes 2 to 3, LIKELY once an item has been
  shown.
* If the byte at 0x51BAB0 is 1, prices are 80%. This is the shop sale: the MKJEFQ password sets it (OFFMN.BIN
  0x58F4FC), and the shop reads it (0x5A8830). TESTED IN PLAY (the user's report, 2026-12-02). A player says Stacey's voice gets
  lower during the sale. During a sale, two shop calls use different numbers (0x5A5420, 0x5A7668), LIKELY
  different voice clips. The sound data wasn't checked.
* The Pinch-hit Coupon is in stock from the start (SYSTEM.BIN 0x2E4D14). In the shop table (OFFMN.BIN
  0x5BC1B0), row 138 is shop id 99, item 58 (the coupon), and costs 1,000 points. shop prices.csv called
  this slot "Erika" by mistake, so Erika isn't a shop item.
* The shot physics session matched every row by its kind and item number, and fixed three more names: id 14
  is the Straight Ball, 15 the Sidespin Ball and 28 Mini-golf 2. A second check for this file found that
  all 84 priced rows match the fixed CSV. Samurai isn't sold. Ids 74, 97 and 98 have no priced row.

NORMAL SHOP STOCK                     CONFIRMED IN CODE, except where marked. TESTED IN PLAY (the user's report, 2026-12-02).
                                      The Rookie stock and the four items checked at Student rank were
                                      also confirmed in recorded tests.
"Stage 3" means stage 3 or higher, using the same stage byte (0x51BE9C) as the prizes. The stages are the
ranks. The numbers are from the code, and a player confirmed the names of 1-9:
  0 Rookie, 1 Student, 2 National Amateur, 3 World Amateur, 4 Pro, 5 Seeded Pro, 6 National Champion,
  7 Major, 8 World Star, 9 King

  Clubs           B-class    A-class    Special
  Big Air         stage 1    stage 7    stage 9
  Pin Hole        stage 3    stage 7    stage 9
  Turbo Spin      any        stage 5    stage 8
  Infinity        stage 5    stage 8    stage 9
  100t Hammer     stage 2    stage 7    stage 9
  (The A-class and Special rules apply when you have the class below.)

  Balls     Straight: any stage.  Beginners 1, Big Air 2, Sidespin 3, Pin Hole 4, Turbo Spin 4, Infinity 8
  Caddies   Sophie 4, Simon 5, Kayla 6, Clank 6, Mochi 7, Kaz 9, Daxter 9
  Extras    Any stage: Wallpaper Set 1 and Hot Tip 1. Each later Hot Tip needs the one before it.
            HSG Rules 1, Menu Character Phoebe 1, Hecklets 2, Replay Cam A 3, Menu Character Brad 3,
            Wallpaper Set 2 4, HSG CD/Music 5, Menu Character Renee 5, Extra Video 6, Replay Cam B 6,
            Landing Grid 7, Mini-golf 2 7, HSG CD/Voice 8, Voice Changer 8, Replay Cam C 8,
            Extra Pose Cam 9, Extra Swing Cam 9
  Costumes  By stage: Mel 2, Lin 3, Phoebe 4, Mike 8
            Full loyalty (10 uses of that golfer): all the others, except Ratchet and Jak. They have no
            known costumes. Their slots have no rule and aren't sold. 0x2E41D0 gives level 1 at 5 uses and
            level 2 at 10.

  Courses (Stage Trials also give these eight): each needs rounds on the one before it. Kawana uses the
  counter rule in section 3.
    5 rounds each:    Kawana > Aloha Beach > Silk Road > Western Valley > Blue Lagoon
    10 rounds each:   Blue Lagoon > Bagpipe Classic > Wild Green > United Forest > Day Dream
  Course passwords put a course in stock without its rounds rule.

  Capsules also come into stock after enough rounds (separate from the score rewards in section 3):
    5 rounds:               01 Blue Lagoon, 06 Wild Green, 11 Day Dream
    10 rounds:              02 Western Valley, 05 Silk Road, 08 United Forest, 09 Aloha Beach
    5 rounds (back tees):   03 Wild Green, 04 Blue Lagoon, 07 Silk Road, 10 Day Dream

* Some items can also come from the prize draw or special rewards (sections 2 and 3) or a password.
* In play (2026-11-29): as a Rookie, the shop had the Turbo Spin Club (B-class), Straight Ball, Wallpaper
  Set 1, Hot Tip 1 and Pinch-hit Coupon. After trial 1, it had the Big Air Club (B-class), Beginners Ball,
  HSG Rules and Menu Character Phoebe.
* What counts as a round: the record code sets a counter to 1 (0x2E34E0), and saved records are added
  together (0x2E3908). The menu rule uses the course total, or the two back-tee records added together.
  LIKELY the counter is the number of rounds finished. Which game modes count is OPEN.
* OFFMN.BIN 0x5A8700 builds the shop list with these rules. xb-tools\shop_stock.py reads them from the
  disc.

STAGE TRIALS GIVE YOU COURSES         CONFIRMED IN CODE, except where marked. Trial 1 is also CONFIRMED
                                      IN PLAY (2026-11-29): passing it gave Aloha Beach and Student rank.
                                      The other trials were TESTED IN PLAY (the user's report, 2026-12-02).
The first eight trials each give you a course for free, unless you already own it. Each pass also moves
you up one rank. "Limit" is the highest score that passes, LIKELY against par.

       Trial               Played on       Tees   Limit  Course you get   Rule
    1  Student             Fujizakura      front  +4     Aloha Beach      no special rule
    2  National Amateur    Aloha Beach     front  +1     Silk Road        hitting a tree: +2 (0x4)
    3  World Amateur       Silk Road       front  +1     Western Valley   Phoebe only (0x20, golfer 0)
    4  Pro                 Western Valley  front  -3     Blue Lagoon      no special rule
    5  Seeded Pro          Blue Lagoon     back    0     Bagpipe          sand trap: +2 (0x2)
    6  National Champion   Bagpipe         back   -3     Wild Green       rough: +2 (0x1), and 2,800 points
    7  Major               Wild Green      back   -4     United Forest    Mel only (0x20, golfer 12 = 0x0C)
    8  World Star          United Forest   back   -5     Day Dream        no backspin (0x10)
    9  King                Day Dream       back   -6     no course        1 chip-in birdie

* TRIAL 6 needs 2,800 points in total (0x5127D8). TRIAL 9 needs 1 hole under par with flag +36 set, so a
  chip-in for eagle or better should count too. Mochi's reward (section 3) makes the same check on 2 holes.
* The rank names, the special rules, and what the 2,800 and trial 9's check mean (a points total and a
  chip-in birdie) are from a player who knows the trials. The other numbers and the checks are from the
  code. The code that sets the points value and the flag hasn't been traced.
* The rule values fit the player's list. The tree, sand, rough and backspin rules each have their own bit.
  Both one-golfer trials use 0x20. The top byte of each value is the golfer's number in the game's list
  (0 = Phoebe, 12 = Mel). The code for the +2 rules and the golfer limit hasn't been traced.
* NO BACKSPIN is CONFIRMED IN CODE (0x648978-0x6489A0, found by the shot physics session and checked for
  this file). If rule 0x10 is on and the shot has the backspin flag (0x2), the game clears 0x2, 0x20 and
  0x40. 0x588080 returns 1 when backspin is allowed. 0x20 is super backspin or super topspin, and 0x40 is
  the extra spin from a hard press (see SpinType in section 7).

In the code (the course rewards were found by the shot physics session, then checked for this file):
* The trials are at SYSTEM.BIN 0x364E90 (20 bytes each).
* Starting: if the value at 0x51BEA0 is at least 100, the game picks trial number stage + 1 (0x5791BC).
  Passing takes 100 off that value, down to 0 at the lowest. What the game calls it is OPEN.
* Passing (0x67BEDC): your score must be at or below the limit at 0x51BCBC, and you must meet the trial's
  extra condition (0x51BCB8), if it has one. This check is for game mode 3, Stage Trials: 0x67B90C loads
  the mode, and 0x67BB80-0x67BBA0 uses it to pick entry 3 from the table at 0x6CB700.
* Course: 0x67C04C looks it up in the table at 0x6BBC10, using your stage before it goes up.
* Rank: 0x67C0E0 then raises the stage byte (0x51BE9C, also used by the shop and prizes), up to 9. Trials
  1-9 are named after the ranks from Student to King, in stage order, so stages 0-9 are Rookie to King.
* Results: state 12 goes to state 13 if there's a course to give, or to 14 if not (0x664728), unless the
  value at 0x6D1C48 sends it to 17 instead. State 13 sets the course to owned (0x6647F0).

COURSE AWARDS                         CONFIRMED IN CODE, except where marked. The mirrored course rule (10
                                      holes) is also CONFIRMED IN PLAY (2026-11-29). Samurai's numbers and
                                      the other awards were TESTED IN PLAY (the user's report, 2026-12-02).
After a game, 0x67DD10 checks for these on a course you own (Samurai's lower number is in brackets):
  Mirrored course   front tees, 10 holes (5)
  Back tees         front tees, 15 holes (9), after the mirrored course
  Advanced Mode     back tees, 15 holes (9), after the back tees
* LIKELY a hole counts if you finish it under par this round, or if its saved best for those tees is under
  par, so you don't need all the holes in one round.
* Each set of tees has two records: Normal Mode and Advanced Mode. (An earlier version said normal and
  mirrored, which was wrong. The menu saves them using the Advanced Mode setting, 0x8, at OFFMN.BIN
  0x582934-0x582A14.)
* HSG Man uses the same records and needs every hole from both sets of tees. See hsg rank.txt.
* The text for each award is at 0x66A4E0.


5. THE BEGINNERS AND EVERYBODY'S CLUBS
--------------------------------------
                                      CONFIRMED IN CODE AND BY IN-GAME SCREENSHOTS
Their values in the club table (SYSTEM.BIN 0x363470) are all zeros. When the game starts, 0x3674B0 fills
in the real ones:

  Club           Power    Control   Impact   Spin    Copied from
  Beginners      -0.04    0         +0.15    0       0x363430
  Everybody's    -0.06    +0.15     0        0       0x363450
  (Control: lower is straighter. The Standard Club is also filled in this way, with all zeros.)

Every bar in a player's Items screen screenshots is within about 2 points of the game's club bar formula
(OFFMN.BIN 0x588B08-0x588FA0), roughly as close as a bar can be read by eye. "Special" is the class shown.

  Club                     Calculated (P / C / I / S)    Read from the screenshots
  Standard                 50 / 50 / 50 / 50             50 / 50 / 50 / 50
  Everybody's              0 / 25 / not shown / 50       0 / 26 / not shown / 50
  Beginners                17 / 50 / 100 / 50            18 / 50 / 100 / 50
  Big Air (Special)        88 / 50 / 0 / 50              89 / 50 / 0 / 50
  Pin Hole (Special)       50 / 100 / 0 / 50             50 / 100 / 0 / 50
  Turbo Spin (Special)     50 / 50 / 0 / 100             50 / 50 / 0 / 100
  Infinity (Special)       75 / 80 / 0 / 75              76 / 81 / 0 / 76
  100t Hammer (Special)    100 / 0 / 27 / 0              100 / 0 / 27 / 0

The Everybody's Club control bar is a fixed 25 in the code. It isn't worked out from its control value.

Balls, read from the screenshots only (the ball bar code hasn't been decoded):
  Standard 50/50/50/50      Beginners 35/50/75/50     Big Air 70/26/50/50    Pin Hole 50/81/50/50
  Turbo Spin 50/26/50/76    Infinity 64/71/50/64      Straight 50/50/50/50   Sidespin 50/26/50/50
The club formula, used on the ball values in "club and ball stats.csv", also comes within about 2 points.


6. SEARCH FOR MORE HIDDEN PASSWORDS
-----------------------------------
In short: no more passwords were found.
* THE PASSWORD SCREEN: the whole check (0x58EE00) only uses the table at 0x5BF4C0 and has no special
  cases. The table has 102 passwords, the same number as in passwords.txt.
* THE FORMULA: its multiplier is also in SYSTEM.BIN and GAME.BIN, but wasn't found in MENU.BIN or
  ONMN.BIN. The game uses it for random numbers too, but those uses weren't checked one by one.
* TEXT CHECKS: calls to the text-compare routine (0x122ED0) that use fixed text, and several similar
  routines, were checked in SYSTEM, OFFMN, MENU, GAME and ONMN. The only hidden code found is AFGSHA
  (section 1). The other readable text is for files, models and online security (certificates and
  encryption keys).
* NOT RULED OUT: checks that don't use these routines, text filled in while the game runs, button
  combinations (see section 7), anything in the main program file (SCUS_974.01) or MOVIE.BIN, and other
  versions of the game.


7. BUTTON COMBINATIONS AND THE DEVELOPER MENU
---------------------------------------------
In short: no button combination that unlocks anything was found. There's a reset combination, and a full
developer menu that a cheat code can open.

RESET: L1 + L2 + R1 + R2 + Select + Start
                                      CONFIRMED IN PLAY (2026-11-29). The menu version is also
                                      CONFIRMED IN CODE, except where marked.
* Hold the four shoulder buttons, then press Select and Start. SAVE FIRST, because the title screen's code
  can also reset the progress in memory.
* In play: from the menus, it goes to the title screen. During a round, it goes back to the main menu.
* SYSTEM.BIN 0x2B8280 checks all 8 possible controllers. All six buttons must be down (0x90F), and Select
  or Start must be newly pressed.
* Its only direct caller found is the menu (MENU.BIN 0x53F7B4), which then goes to screen 2, the title
  screen. It doesn't work on menu screens 1, 2, 15 and 19, or when the check at 0x2B3A90 (not worked out)
  fails.
* The in-round version's code hasn't been found, even with a second search on 2026-11-29. GAME.BIN doesn't
  call 0x2B8280. So this section's search method can miss button combinations.
* The button names use Sony's usual order, which fits the in-round code: 11 acts as Start and 12-15 as the
  D-pad. Whether this reset is in the manual or on other sites wasn't checked.

THE DEVELOPER MENU                    CONFIRMED IN CODE, except where marked
On 2026-11-29, a player opened this in-round menu using the TCRF code below. Their screenshots show the
main, sound and character pages. "In play" below means what those screenshots show. The other effects
come from the code, and are UNTESTED in play.

Its five text pages (picked at 0x593150) aren't drawn in mode 5 (LIKELY Practice / training mode). The
normal Practice menu uses some of the same code.
  0  Course       COURSE, HOLE, SEASON, TEE, MIRROR, PLAY, MENU (not in the screenshots)
  1  Main         33 lines (in play)
  2  Sound        opened from SOUND (page in play)
  3  Character    opened from CHARA (page in play)
  4  After-shot   NEXT, AGAIN, RESTART, HOLE OUT (not in the screenshots)

THE CHEAT CODE (already on The Cutting Room Floor, https://tcrf.net/Hot_Shots_Golf_Fore!)
This menu was already known. TCRF lists a code for the North American version (SCUS-97401):
  006CD5D0 00000001   turns on the master switch (see "Where the master switch is used")
  D050E9B2 0000FFFB   only runs the next line if the value at 0x50E9B2 is FFFB. LIKELY this means R3 is
                      pressed: FFFB is R3 in the PS2's raw controller format. No code that uses this
                      address was found, so the address itself wasn't confirmed.
  0051BC91 00000000   changes the game mode to 0
* TCRF's instructions: in training mode, once you're fully on a course, press R3, then L3. TCRF says the
  main menu can change various settings and characters, and play sounds and animations.
* This fits the code: R3 changes mode 5 to 0, so the pages can be drawn, then a quick tap of L3 can open
  the main page. Round setup allows the pages in mode 5 without the master switch, but after R3, the L3
  shortcuts need it. To be safe, turn the code on before the round.
* If the round starts in mode 5, SHOT MENU also starts ON. The code only changes the mode. Other code
  checks the mode too, so what else this affects is OPEN.
* LIKELY way to see the course page (UNTESTED): with the code on, start Practice and press R3 on the course
  settings before the hole. If the page is still open, its text should appear. If not, a new press of L3
  should open it.
* Sources: the code and instructions first came from search summaries. On 2026-11-29, a player said they
  had checked TCRF, used the code in PCSX2 and opened the menu without a freeze. A search summary says
  GameHacking.org lists a code with the same R3-then-L3 instructions, credited to punk7890. That site
  refused the request (HTTP 403), so its code wasn't compared.

Opening and closing the pages
* Up and Down move, Left and Right change values, and Circle confirms.
* MAIN: a quick tap of L3 (0x55E364-0x55E390) opens it. It's checked in game state 1 (0x562604; LIKELY
  while setting up a shot), and not for CPU players. This needs the master switch. A new press of Select
  works without it in mode 5, but only the normal Practice menu is drawn there.
* COURSE: outside mode 5, a new press of L3 (0x5604AC-0x5604CC) opens it, with the master switch on. It's
  checked in game state 0 (0x560010; LIKELY before a hole starts), so it won't open while setting up a
  shot. Mode 5 reaches this code without L3 or the master switch.
* CLOSING: a quick tap of L3 closes the main, sound and character pages. A new press closes the course
  page, outside mode 5. Both need the master switch.
* Sound and character always start on the top line.
* If the flag at 0x513D18 is on (LIKELY online play), the main page only lets you change the VTR line
  (0x5944D4-0x5944EC).
* A "quick tap" means letting go of L3 when its last count was under 10 frames. In the button timers
  (0x29D258-0x29D300), 0 is a new press and -1 is the frame a button is let go.
* CORRECTION: an earlier version of this file mixed up the course and main pages. It also said 0x6CD961
  needs the master switch. In fact, round setup (0x559524-0x559584) turns it on if the mode is 5 OR the
  master switch is on, as long as 0x51BCC8 is 0.

Course page (0x5934C0 input, 0x593E00 drawing)
  COURSE   only courses that pass the ownership check (0x2E51B0)
  HOLE     1 up to the number of holes on that course
  SEASON   SPRING, SUMMER, AUTUMN, WINTER
  TEE      FRONT or BACK, if the check at 0x2E51E0 allows it (LIKELY that the back tees are unlocked)
  MIRROR   ON or OFF, if the check at 0x2E5210 allows it (LIKELY that the mirrored course is unlocked)
  PLAY     starts with the chosen settings. It only closes the page if the course, hole and season are the
           same as before.
  MENU     leaves this page (choice 8). Where it goes wasn't traced.
  Two more positions have no text line. Position 0 only works in mode 5 and turns on the setting at
  0x6CDACB. Position 6 needs that setting on, and changes 0x6CDACC. What they do is OPEN.

Main page (0x594320 input, 0x5958F0 drawing), in order
  WIND DIRECTION  change it with an analog stick (which one is OPEN). Shown from -180 to +180, and saved
                  separately for each hole (0x6CDD80).
  WIND FORCE      0-9, also saved for each hole (0x6CDD60)
  CUP             picks a cup position, starting from 1. Outside mode 7, it skips positions too close to
                  the ball.
  WEATHER         SUNNY, CLOUDY, LIGHT RAIN or HEAVY RAIN
  CHARACTER       changes the golfer. Choose one, then press Circle. Only mode 5 checks which golfers are
                  allowed (0x594C70-0x594C80). Outside mode 5, it lists all 24, so LIKELY it can load
                  golfers you haven't unlocked.
  CLUB SET        only club sets that pass the ownership check (0x2E5140): standard, beginners, bigair,
                  pinhole, turbospin, infinity, 100t and minna. LIKELY "minna" is the Everybody's set
                  ("minna" is Japanese for "everyone").
  BALL            only balls that pass the ownership check (0x2E5180): standard, beginners, bigair, pinhole,
                  turbospin, infinity, sidespin and straight
  RESTART         starts a game change (0x55DF50 with 1, 1). It LIKELY replays the hole from the start.
  HOLE_OUT        starts a different game change (0x55DF50 with 0, 0). Where it goes wasn't traced.
  AI              press Circle to make the computer play for the current player (0x5881D0). It sets their
                  computer flag and a target score of one under par for this hole. Holding R1 as well
                  changes a search number from 10 to 3 and turns on an extra score check (0x588B90,
                  0x588C24 and 0x5896E4). LIKELY it looks harder for a good shot without R1. It does
                  nothing if the player is already computer-controlled. 0x588250 turns AI off again for
                  human players; when wasn't traced.
  PC              the same golfer control as CHARACTER
  PC COLOR        the golfer's costume. Press Circle to load it. The limit comes from each golfer's data.
                  Outside mode 5, no ownership check was found on this line.
  CC              shows the current caddie: Amy, Bertha, Kayla, Greg, Simon, Sophie, Kaz, Mochi, Clank or
                  Daxter (0-9)
  CC COLOR        shows the caddie's costume
  CC MOTION       shows the name of the caddie's current animation (the names are below)
                  The page's input code doesn't change the three CC lines.
  KC              0-23, using the golfer names. Press Circle to load it.
  KC COLOR        0-7. Press Circle to load it. The disc's KC folder has 192 files, the same number as
                  24 golfers x 8 colors, so there's LIKELY one file for each combination.
  KC MOTION       0-7. Press Circle to play it. What KC stands for is OPEN.
  CHARA           opens the character page
  SOUND           opens the sound page
  SHOT MENU       turns the after-shot menu on or off (0x6CD962). Round setup turns it on in mode 5 and off
                  in the other modes. One part of the online setup also turns it off (0x55A034).
  BGM             turns music on or off, using the save data's music setting (0x51C040), as MENU.BIN does.
                  LIKELY a change could be saved with your game, so note the setting first.
  TREE            switches 0x6890C8, which starts as ON. Only this menu was found to use it, so LIKELY it
                  does nothing now.
  SHADOW          turns on or off code that uses the flag at 0x32A1B0 (LIKELY shadow drawing). Some other
                  code also sets this flag, so your choice may not stay.
  WATER           -1 to 2, starting at -1. At 1 or 2, one water update is skipped (0x2ABABC). At 2, several
                  pieces of drawing code are also skipped (0x2ABB70, 0x2AFAD8 and 0x2ED1D0), LIKELY the
                  water itself. No difference between -1 and 0 was found in the checks that were read.
  COLLISION       changes how models are drawn (0x505BB8). 0x27ECE8 draws a second version of the model if
                  there is one, LIKELY the collision shape. It also skips one piece of code (0x59B2BC)
                  that uses the wind force.
  WALL            off at the start. When on, it draws one extra object at 0x2ED1F0. LIKELY this shows the
                  course's invisible walls.
  BEND            on at the start. After the test shots, it works out an angle and saves it at 0x6CD970
                  (0x583C5C-0x583D84). LIKELY it corrects the launch direction for how the shot bends. Off
                  skips this step. How the angle is used wasn't traced.
  TRAJECTORY      off at the start. It turns on a test mode (see below).
  VTR             shows LOAD or SAVE (Square switches between them) and a number from 0 to 99. LIKELY its
                  replay LOAD and SAVE don't work: the code skips this line for Circle (0x594180), and its
                  check of the chosen number (0x592FB0) always returns 0.
  CHECK POWER     closes the menu and stores a switch, 100 and -1 (0x55E500)
  CHECK MEMORY    closes the menu and stores a switch and 100 (0x55E528). No code that reads either set of
                  stored values was found, so LIKELY both checks do nothing now.
  SYUZAI MODE     hides the normal on-screen display. In play: with it ON, the hole, wind, club, ball and
                  shot meter aren't shown. 23 other places in GAME.BIN read this switch (0x6CDACA), many
                  of them in display code. The swing code at 0x5650B4 also skips a call to 0x55FF30; what
                  that call does is OPEN. "Syuzai" LIKELY means shuzai (Japanese for news coverage), so
                  this is LIKELY for clean press screenshots.
  In play: the main page is drawn over the normal Practice settings. Its wind direction of -61 is the same
  as the normal menu's 299 degrees (-61 + 360). PC was Mike, CC was Greg and KC was Phoebe.
  CC MOTION names: stand_p0 (listed twice), wait_p0, surprise_p0, l_avoid_p0, r_avoid_p0, glad_p0, hang_p0,
  run_p0, slip_p0, tumble_p0, squat_p0, shout_p0, clap_p0, glad_p0_2, walk_p0, stop_p0, hand_p0, stand_p1,
  extract_p1, l_avoid_p1, r_avoid_p1, wiper_p1, wh_p1 and search_p0

TRAJECTORY: A TEST MODE               CONFIRMED IN CODE, except where marked. UNTESTED in play.
When TRAJECTORY is ON (0x6CD963), the shot code:
  - counts any power of 90% or more as full power (0x5842D8-0x58430C)
  - skips the step that includes the lie % roll (0x583568 jumps to 0x5837C0)
  - skips the steps that include the timing error and random control spread (0x58536C jumps to 0x585FFC)
  - doesn't add wind during the first flight, before the first bounce (0x54B914)
  - skips the test shots, Full Power roll and BEND step while L2 is held (0x583880-0x583898)
  - skips other checks, including one that can decide when the ball stops rolling (0x54C990) and
    one in the code that checks what the ball hits (0x5529CC). What these change is OPEN.
LIKELY it was made for testing the ball's flight without those effects. It isn't just a line showing the
ball's path, and no line drawing was found. It could help check shot system.txt's formulas, but its
results won't match normal shots. 0x581A28 also changes something once; what it does is OPEN.

Sound page (0x596B30 input, 0x596FC0 drawing)
  BLOCK     0-126. 0-31 are PLSE, MESE1, MESE2, SYS2PC, BOOING0, BOOING1, YA_???, CO_???, GALLERY0-3,
            JY0-JY6, SW_01 to SW_10, VSVOICE, GUTSVOICE and CADDIE, in that order. 32 is CUPIN: Cross and
            Triangle choose set 1-4. From 33 on, it shows the block number minus 33. Except for block 63, it
            loads a file called co_ plus that number (two digits).
  BANK      0-127
  NUMBER    0-127
  PITCH     0-16383. It changes by 1, or by 100 with R1 held or 1,000 with R2. Triangle resets it to 4096.
            Triangle also changes the CUPIN set, so it does both on that line.
  VSVOICE   32 choices for the current golfer. 0-23 use files starting with sc (shown as sc00-sc23), and
            24-31 use files starting with vs (vs00-vs07).
  On the first four lines, Circle plays the sound at the chosen PITCH, and Square plays it at 4096. On
  BLOCK, 6 (YA_???) and 7 (CO_???) also load a voice for the current golfer. On VSVOICE, both buttons play
  the chosen voice.

Character page (0x597310 input, 0x5976F0 drawing). Opening it also repositions the golfer.
  VOICE, REBW, JY0, JY1, JY2    show values only
  GUTS CHR   -1 to 23. Shows a golfer's name; press Circle to run 0x57AA20 (LIKELY changes the pose).
  CHG GUTS   always prints 0, and the page's input code does nothing on this line
  CAMERA     0-2, passed to the animation code. What it does is OPEN.
  ALL        chooses a golfer animation from 0-99. The name table ends after entry 25, so 26-99 have no
             name. Whether they have animations wasn't checked, and they could crash the game. The names
             are sw_pc??_ plus w_f, w_h, i_f, i_h, p_f, p_h, w_m and w_d; tu_pc??_w; ad_pc??_ plus w_f,
             i_f, t00_w, t01_w, t00_i and t01_i; re_pc??_ plus ga, os, bw, lp and tp; and ga_pc??_ plus
             ea_r00, bi_r00, pa_r00, bo_r00, bi_r01 and ea_r01. Circle, Cross and Square run different
             animation actions (0x57BFC0, 0x57C190 and 0x57BDA0); LIKELY Circle plays it. For animations
             20 and up, Circle also changes the camera.
  While an animation is playing, only ALL accepts input and you can't move to another line.
  Choices 20-25 (names starting with ga_) get special camera handling. LIKELY they're celebration or
  reaction poses: ea = eagle, bi = birdie, pa = par and bo = bogey.

After-shot page (0x596010 input, 0x5963A0 drawing)
  The text lines are NEXT, AGAIN, RESTART and HOLE OUT. Circle chooses. What they do in play is UNTESTED.
  * It's used in game state 3 (0x5668C0 and 0x567DB8; LIKELY after a shot). Both need SHOT MENU ON, and
    0x5668C0 has more checks (including no CPU players).
  * NEXT's effect depends on which of the two places opened the page. RESTART and HOLE OUT use the same
    main calls as the main page, but both also run 0x55C3C0 here.
  * Choices 2 and 3 have no text line. Outside mode 5, they're skipped.

Where the master switch is used
* GAME.BIN reads it (0x6CD5D0) in nine places: 0x55953C (round setup); 0x55E364, 0x5604B4, 0x593444,
  0x594234, 0x596588, 0x596A54 and 0x597248 (pages); and 0x569E94. 0x596588 is for another screen whose
  text isn't drawn at 0x593150. 0x569E94 creates two objects when the switch is on, or in mode 7. What
  they're for is OPEN. The drawing code that was found only works in mode 7.
* The main program also reads it, at 0x1311A4. The code there uses a table at 0x1DB9E0 and checks the
  course, season and weather. Mode 5, or the master switch, skips only the weather check. What the table
  controls is OPEN.
* LIKELY it's always off, so the developer pages need a cheat code. No direct write was found in any
  program file, and no stored pointer to it in GAME, SYSTEM or the main program. It's past the end of
  GAME.BIN's data, so it has no stored value. A write through a calculated address can't be ruled out.

CLUB DEBUG INFO                       CONFIRMED IN CODE AND IN PLAY, except where marked
TCRF's "Enable Club Debug Info" code is 006BAB01 00000001. On 2026-11-29, a player used it and took five
screenshots. It prints the values below (0x649744-0x649868). GAME.BIN reads this byte at 0x649410 and
stores 0 there. No direct write to it was found in GAME or SYSTEM.

IMPORTANT: Power Atr, Zone Atr and SpinType are in hexadecimal (printed with %x). Each is made of flags
added together, so SpinType 202 is 0x200 + 0x2, not two hundred and two.

  SpinType (0x64D6C0 reads it from the shot's +104)
    1      topspin
    2      backspin
    4      sidespin, left pressed at impact
    8      sidespin, right pressed at impact
    10     super sidespin (opposite directions at power and at impact)
    20     super backspin or super topspin
    40     extra spin, from a fresh, hard press
    80     music-note shot, wider pressure band
    100    music-note shot, narrower pressure band
    200    sky-high skull shot (Down at power and at impact)
    400    low skull shot (Up at power and at impact)
    0      none of these
  * Going by the table, a basic super backspin should show 22, or 62 with extra spin, unless a music-note
    flag is added. Those totals haven't been tested.
  * 202 is the sky-high skull shot (0x200) with backspin (0x2). The player who took the screenshot
    recognised the shot. It shows full power, exact impact, Down on the D-pad and a music note. A Japanese
    site's tests also say D-pad skull shots show a music note (see shot system.txt).
  * The only screenshot with a skull icon is a full miss (Gap Unit 7, Zone Atr 4), with SpinType 0.

  Power Atr  1 = set on every shot this code grades, 2 = exactly full power, 10 = within 3 steps of full
  Zone Atr   1 = inner zone, 2 = outer zone, 4 = outside both zones, 8 = exact impact
  Every screenshot matches:
    Power Unit 56 -> Power Atr 13,  55 -> 11,  52 -> 1
    Gap Unit 0 -> Zone Atr 9,  -1 -> 1,  3 -> 2,  7 -> 4
  * Two more Power Atr flags are set at 0x64809C-0x6480D4. The shot physics session says 4 is for a cursor
    value (+160) above full power (+72). The check that leads there wasn't reread for this file. The code
    then adds 8 if the value is exactly full power + 3 (the number at 0x6BAB04). What they're for is OPEN.
  * Gap is Gap Unit / 7 (3 / 7 = 0.428571), and a negative number is early.
  * Power is very close to Power Unit / 56: 52 / 56 is 0.928571, but the screen shows 0.928581. Why is
    OPEN.
  * Inpact (the game's spelling) is 1.000000 or 0.000000 in the screenshots. Once the swing meter reaches
    state 8, it shows the hardest of five swing-button pressure readings (0x649608, from +140), as
    shot system.txt says. In states 6 and 7, it can hold the latest single reading instead (0x6498B4). Why
    it's 0 in two screenshots is OPEN. They may be from before state 8, but they don't show the state.
  * Gap Bst Unit is 0 in all five; its meaning is OPEN.
  * The code also prepares a bar for the pressure, plus "result... ave, max, min", but these can't appear
    on screen in this version. They go to a print function that has been emptied (0x29C0C0, called at
    0x6498BC, 0x649908 and 0x649950). GAME.BIN calls it 10 times in total. The values above use a
    different print function that still works.

A LEFTOVER 2-IRON: the debug club list (0x6BAAC0) goes 1W, 3W, 4W, 2I, 3I. The club list stored just before
it, the main one (0x6BAA40), goes 1W, 3W, 4W, 5W, 3I. In play, choosing the 5W shows "ClubKind 2I". Where
the 2I came from is OPEN. Possible sources:
  - The Japanese version. The shot physics session found that the Japanese site's impact tables have 2I
    between 4W and 3I, where this version has 5W (mg4_std_4006, linked in shot system.txt). The Japanese
    version itself hasn't been checked.
  - An earlier stage of development, or another game's list.
The debug shot modes (0x6BACE0) are NORMAL, POWER, FULLPOWER, APPROACH, APPROACHS and APPROACHU. What
APPROACHS and APPROACHU mean is OPEN.

DEVELOPER SETUP                       CONFIRMED IN CODE, except where marked
* LIKELY this setup never runs in the normal game. It only runs if the byte at 0x2F9788 is 0. SYSTEM.BIN
  stores 1 there, and only reads of that byte were found.
* GAME.BIN 0x56B3A0 changes settings such as the game mode, uses the names User1-User4, and calls the
  second unlock routine (section 1). It uses the file name "../default.txt", LIKELY to read its settings.
  No default.txt is on the disc.
* Just before that file name are text labels, LIKELY for the settings it reads: playmode, player_num,
  pc1-pc4 character and color, caddie character and color, hole_end_no, course_no, hole_no, season_no,
  file_no, grid_dis_disp, editor_cursor_area and editor_cursor_speed (0x6BD790-0x6BD8E0). The last two
  suggest an editor, but no working editor was found.

OTHER LEFTOVERS                       CONFIRMED IN CODE, except where marked
* Money text: MENU.BIN has the help line "In current debug version, press Start to increase money"
  (0x557090). It's entry 55 in the help table (0x554E20). No code for the money button was traced, so
  whether the text can appear, or Start still works, is OPEN.
* Debug messages for things like loading, online play, shot test results and the caddie are still in the
  program files. Some use the empty print function above. Others use different print functions, and not
  all of those were checked.
* Model viewer: searching the program files for "viewer" and "model view" found nothing, but that doesn't
  rule out a viewer with other text. The character page and KC lines are the closest things found.
* What was searched: text used by the code in GAME, SYSTEM, MENU, MOVIE and OFFMN. The SYSTEM list was cut
  off at 170 results. ONMN and the main program only had a keyword search, plus checks in the main program
  for uses of the switches and calls to the menu code. ONMN's only matches were two memory-debugging names
  (debug_malloc_mode and debug_malloc), which weren't traced.
* The list may not be complete. The search can miss features with no text, text in the game's own
  character codes, and code that builds addresses in other ways.

THE BUTTON COMBINATION SEARCH
* RULED OUT: 0x568F30 and 0x63D27C in GAME.BIN look like combinations, but only continue if none of those
  buttons is held. 0x619BA4 just reads the D-pad. The table at 0x6BAC50 is the super spin combinations in
  shot system.txt. The OFFMN.BIN tables that looked like sequences (0x5BCE08, 0x5BCF22, 0x5BCFF2) are
  LIKELY screen layout numbers. MENU.BIN 0x54A3E8 uses ordinary left, right and confirm controls.
* WHAT WAS CHECKED: tests for several buttons at once in SYSTEM, OFFMN, MENU, GAME, ONMN, MOVIE and the
  main program (xb-tools\button_combos.py). Its other matches in SYSTEM, ONMN and the main program were
  LIKELY not button checks, but most weren't read one by one. Other checks covered held buttons, direct
  button reads in GAME.BIN, groups of single-button checks in GAME.BIN, and tables that look like button
  sequences (not in ONMN or the main program). Some groups weren't read in full.
* NOT RULED OUT: a sequence built from separate checks with no table, unusual ways of reading the buttons,
  checks outside the files covered by each search, and other versions of the game.


8. THE UNUSED BETTING MODES
---------------------------
In short: five of the game's six bets still have scoring code, but nothing was found that lets a player
turn them on. The display for the results is never created either.
                                      CONFIRMED IN CODE, except where marked. Two bets were tried in play
                                      with a code, but showed nothing new.

Text
* GAME.BIN (0x6C7358 onward) has six Japanese bet names: win/loss, skins, Nassau, Olympic, nearest the
  pin and long drive. Nearby is award text, such as the top total or hole score, winning nearest the pin or
  long drive, the top score for the front or back nine, the Olympic medals (diamond, gold, silver, bronze
  and iron), and "+N pts."
* MENU.BIN has English help text: "Betting applied. Multiple selections allowed." It's entry 424 in the
  help table (0x554E20), between points match (422) and HSG rules (426). LIKELY betting was planned as an
  option on the match settings screen. No menu code that uses entry 424 was found, but code that works out
  the entry number in another way can't be ruled out.

Settings (14 bytes each: +0 on/off, +2 amount, +6 each player's total, 2 bytes per player)
  0x51BDCC  nearest the pin
  0x51BDDA  long drive
  0x51BDE8  win/loss
  0x51BDF6  skins
  0x51BE04  Nassau
  Olympic has no setting.

How it works
* 0x60F670 works out the results. Its 8 calls to 0x60F130 use these bet types: nearest the pin (2), long
  drive (3), win/loss (0, twice), skins (1), and Nassau (4, 5 and 6). Nassau checks for 9 or 18 holes, and
  LIKELY needs a full 18-hole round.
* 0x60F130 can show the bet's name, the award and the points. It also adds the points to the player's
  total for that bet, unless a check at 0x6CD97C, 0x6CD9DA and +4656 stops it (not worked out). What the
  totals are used for is OPEN.
* Win/loss and skins use the amount and the number of players. Nearest the pin, long drive and Nassau pass
  1 instead. Whether their amounts are used somewhere else is OPEN.
* Win/loss, nearest the pin and long drive work in modes 0 and 1. Skins and Nassau only work in mode 0.
  Nearest the pin only counts on par 3s (0x60FA50). LIKELY long drive only counts on par 5s (0x60FAF0).
* From the menu's order and help text, LIKELY mode 0 includes multiplayer Stroke Play (menu result 32,
  game type 8), and mode 1 is the two-player match mode (menu result 33, game type 9).
* LIKELY Olympic was never finished, or its scoring was removed. Types 7-11 have text, but none of the 8
  calls use them, and the code that adds up the totals only handles types 0-6.

Can players turn it on? LIKELY not in the normal game.
* The only code found that turns bets on is the developer setup (0x56BCFC-0x56BD48), which LIKELY never
  runs (section 7). It turns on all five, with an amount of 1,000 each. Nothing that turns bets on was
  found in the offline or online menus.
* The other code found that changes these settings only clears them: SYSTEM.BIN 0x2E19C8, 0x2E1F58,
  0x2E2B74, 0x36B4D0, 0x36B51C and 0x36B700, and GAME.BIN 0x559AF0. SYSTEM.BIN 0x2E182C and 0x36B564, and
  MENU.BIN 0x53F920, clear a block that includes most of them.
* A write through a calculated address can't be ruled out. This section only covers the North American
  version.

Tested in PCSX2 (2026-11-29)
* A player tried a code for nearest the pin, then one for long drive. Each writes its bet's on byte and
  amount. They only saw the usual comparison of who was closer or hit it further, which appears without
  codes too. No bet text or points appeared, and nothing froze. The other three bets weren't tested.
* Why (from the code): turning a bet on isn't enough. The bet display and scoring code (0x60F670) are both
  part of on-screen item 11 (table 0x6C6F90, made at 0x604FDC), which is never requested. The game creates
  these items with 0x604910. All 33 direct calls use fixed numbers, and none of them is 11. No stored
  pointer to 0x604910 was found in GAME.BIN either.
* So making betting work would also mean creating item 11. This hasn't been tried.
* Items 6, 13, 15, 29 and 30 are never requested either. Item 6 goes to the same place as an invalid
  number. What 13, 15, 29 and 30 are is OPEN.
* The usual comparison is set up separately (0x60BF94-0x60C010), on par 3s and par 5s. It only checks the
  nearest the pin and long drive settings if the flag at 0x513D18 is on. That flag comes from 0x51BC99,
  and LIKELY means online play.

Was it already known? As far as we can tell, these modes weren't documented before, but don't call them
undiscovered.
* One English web search found no mention. On 2026-11-29, a player who had checked TCRF said it doesn't
  mention them. Japanese sites weren't searched, and the Japanese version hasn't been checked.


9. HOW THE AI HOLES SHOTS, AND AIMING WITH THE GRID
---------------------------------------------------
In short: the AI runs the game's shot simulation several times, then plays a shot that went in if it finds
one. The aiming grid's lines are half a step, then one and a half steps, from the ball-to-pin line. That
fits the 1 to 3 pattern in a player's wind estimate (0.5 m and 1.5 m). Full shots run through the game's
own code give about 0.52 m and 1.57 m for one super backspin shot, from wind alone. Slope is separate.

THE AI'S SHOT SEARCH                  CONFIRMED IN CODE (GAME.BIN 0x5882E0), except where marked
* CPU players (0x56205C) and the developer menu's AI line (section 7) both use this search.
* For each try, it resets the ball, saves the shot's random state ([0x6CDCD0] + 500) and runs the same
  simulation as a real shot (0x5834A0). Then it restores the random state (0x588C88 to 0x588CD4). So every
  try starts with the same random state, which the lie % roll and control spread use.
* Most of the AI's own choices use a separate random function (0x121BC0), so they don't change that state.
* If a try is marked as holed (0x552DC0), the search stops and keeps that shot. Otherwise, it changes the
  aim and power based on where the ball finished, then tries again. It can also change the spin. It
  remembers the best miss, and normally uses it if no try goes in.
* It tries up to 3 times, or 10 for the AI line without R1. At the last try, it adds another if less than
  0.9 seconds have passed, and this can repeat. LIKELY a faster simulation gets more tries. Some shots
  stop sooner: for example, if the aim can't be changed, or if the target isn't the pin and the ball
  finishes close enough to it.
* The AI line without R1 skips the next step, which can add timing errors and change the aim and power
  (0x5896E4 jumps to 0x58A7B4). With R1, or for CPU players, that step can run. It depends on the score,
  the target and other checks, so it doesn't always change the shot. Section 12 has the details.
* The AI's power isn't rounded to the meter's steps. The game copies its exact value into the real shot
  (0x2F8354-0x2F8370). For a player, a 56-step meter moves in steps of about 1.8%. With a 135-yard club,
  that's about 2.4 yards per step. The AI's aim is also stored as an exact angle.
* Before its tries, each search has a 10% chance of adding both music-note flags (0x180), or 80% for
  golfer 5, Brad. This is the starting chance, not how often they're kept. They're removed if the shot has
  a timing error (0x58A898-0x58A8D0). Flag 0x80 gives the best lie % and cuts the control spread to a
  quarter (see shot system.txt).
* LIKELY the main reason for the perfect shots: if the real shot starts with the same random state and
  inputs, it should give the same result. Before a hole (game state 0), the state changes every frame
  (0x560054-0x560074). While setting up a shot (game state 1), no change on every frame was found, but
  some ground checks there can change it (0x561A28). Not every step between the AI's search and its shot
  was traced. The impact flags can also differ: the search uses 8 for an exact hit, while a normal exact
  hit shows 9. It may also miss because no try went in. EMULATOR tests support this: with perfect-impact
  flags (9), all 24 shots went in with the search's random state, but only 5 did with another (section 12).

CAN PLAYERS DO THE SAME?
* LIKELY not in normal play. The random state isn't shown, and players can't set power as exactly. A
  code that shows the result of a test shot might be possible, but none has been made.
* LIKELY with PCSX2 save states (UNTESTED): save while setting up a shot, try it, then load the save. The
  same random state, aim, power, timing, spin and button pressure should give the same result. Changing
  only one thing at a time should show what it does. Even one frame can change the meter result.
* For normal play, these reduce the random part of a shot:
    - Get a double note or G clef (flag 0x80): an average swing-button pressure of 45-55% over the five
      readings. A single note isn't enough (see "Impact icons" below). It always gives the best lie %, and the spread is x 0.25, compared with x 0.5 for an
      exact impact and x 1 for the inner zone. It doesn't guarantee that the ball goes in.
    - Use a golfer, clubs and ball with a lower control total, get full loyalty, and hit an exact impact.
    - Use a normal shot instead of a power shot. Super backspin makes the spread x 1.3 but can stop the
      ball or pull it back.
  Example: a 118-yard 9I with super backspin, a control total of 0.5, power 50/56, a fairway lie and no
  other bonuses can miss sideways by up to about:
      inner zone 0.66 m     exact impact 0.33 m     music note (0x80) 0.16 m
  The cup's radius is 0.07 m. These numbers only cover the random spread, before bounce, roll and slope.

THE AIMING GRID                       CONFIRMED IN CODE (GAME.BIN 0x56C430-0x56DCE0), except where marked.
                                      In play, a screenshot shows the pin halfway between two lines
                                      (30+ yards). The distances in metres haven't been measured.
* When not using the green grids, and the pin is within 150 yards, the grid near the pin is used. Farther
  away, owning item 43 (LIKELY the Landing Grid) uses a grid around the landing spot. Stage Trials can
  turn both off (bit 0x8 at 0x51BCB4).
* From 30 yards or more, the pin grid follows the line from the BALL to the PIN. It doesn't turn with your
  aim (0x56CAB0-0x56CB14). Distances are measured flat along the ground.
* No line points straight from the ball at the pin. That direction is halfway between two lines
  (0x56D47C-0x56D4E4):
      Pin distance         Space between lines      1st line each side   2nd line each side
      30 yards or more     3.048 m (10 ft)          1.524 m (5 ft)       4.572 m (15 ft)
      15 to 30 yards       2.1336 m (7 ft)          1.067 m              3.200 m
      under 15 yards       1.2192 m (4 ft)          0.610 m              1.829 m
      Landing Grid         2.7432 m (9 ft, 3 yds)   1.372 m              4.115 m
  The last three grids turn with your aim. Their distances are measured from the aim direction, so they
  can't be used as fixed marks beside the pin.
* These are the lines that run away from you. The lines that cross them are placed differently.
* The green uses separate grids, so these numbers aren't for putting.

HOW MUCH WIND EACH LINE IS WORTH      LIKELY: from running the game's shot code. The wind has been tested in
                                      play on one no-spin shot, but not with backspin.
* CORRECTIONS (2026-11-29): the first version used the wrong launch angle for speed and lift (0.49 / 1.46
  at landing). The second fixed that (0.61 / 1.82), but compared the player's numbers with where the ball
  FIRST LANDS. The ball keeps moving sideways as it bounces and rolls, so lines 1 and 2 need less wind when
  you compare where it STOPS. The shot physics session found both problems, and they were rechecked here.
* The player's estimate, from years of playing: with super backspin and SpinType flag 40 (extra spin), the
  first line is worth 0.5 m of crosswind and the second 1.5 m. Their golfer, gear and distances weren't
  recorded.
* HOW IT'S SIMULATED: compare_hole1.py (by the shot physics session) runs the game's own launch, flight,
  bounce, roll and stopping code in a small PS2 emulator (ee_emu.py). It uses hole 1's height map. Only
  the loop that searches for the launch power is rewritten. It leaves out the cup, random spread, trees and
  some main-pass effects, and its arithmetic is close to the PS2's, not exact.
* Mt. Sakura hole 1, 9I, 118.5 yards, exact impact, 100% lie, max loyalty. All of these are for 1 m/s of
  wind blowing left. Spaces are 3.048 m, and "stop" includes the bounce and roll. Louise has Big Air
  (Special) and Infinity. Ratchet has the Standard club and ball:
      shot                           spin   landing moves     stop moves        slope alone, no wind
      Louise, super backspin, 49/56   +10   2.47 m (0.81)     3.12 m (1.02)     3.24 m right (1.06)
      Louise, no spin, 49/56            0   1.24 m (0.41)     1.45 m (0.48)     0.93 m right (0.30)
      Ratchet, super + 40, 52/56      +10   2.16 m (0.71)     2.90 m (0.95)     3.25 m right (1.07)
  The numbers in brackets are spaces. Flag 40 makes no difference for Louise: super backspin is already +10.
* For Louise's super backspin shot, K = 1 (1 m/s moves the ball about 1 space) is a good rule for wind alone.
  The other session's search for the wind that cancels an aim at each line gives 0.52 / 1.57 m/s. That's
  within about 5% of the player's 0.5 / 1.5. Ratchet (super + 40) gets 0.60 / 1.79. A full rerun of
  compare_hole1.py here gave the same numbers. This isn't proof, because the player's setup wasn't recorded.
* Drift isn't perfectly proportional to the wind. For Louise's super backspin, 2 m/s moves the stop 5.66 m,
  or 0.93 spaces per 1 m/s. So use K as a starting point.
* SLOPE IS SEPARATE, AND IT'S LARGE HERE: the green falls about 2% to the right. On the super backspin
  shots above, that alone moves the stop about 1.06 spaces right, as much as 1 m/s of wind. So add the two:
      aim left of the pin = spaces the slope moves it right + spaces the wind moves it right
      (wind blowing left counts as negative, and a negative answer means aim right)
  Examples for Louise's super backspin shot above, using K = 1:
      no wind                        aim about 1.06 spaces left
      1 m/s blowing right            aim about 2.06 spaces left
      1 m/s blowing left             aim about 0.06 spaces left
      1 m/s blowing southwest        simulated directly instead: the wind moves the stop 1.90 m left (0.62
                                     spaces), so aim about 1.34 m or 0.44 spaces left. The stop is also
                                     1.07 m (1.2 yards) shorter.
* These aims are for where the ball STOPS. Louise's super backspin shot goes past the pin to 121.36 yards and
  spins back to 118.42. It can be at a different sideways position each time it passes the cup, so
  the best aim for a chip-in can be different. compare_hole1.py doesn't include the cup or flagstick.
  The other session also found the wind blowing left that makes the ball stop level with the pin when aimed
  at the lines on the right: 1.57 m/s for line 1 and 2.62 m/s for line 2, slope included.
* THE PLAYER'S SOUTHWEST AIM: A POSSIBLE EXPLANATION, not proof (UNTESTED in play). The player aims at the
  first line to the RIGHT (1.524 m) with 1 m/s of southwest wind, using super backspin. The 0.44 spaces left
  above is for where a 49/56 shot stops, with no cup or flagstick. It isn't a chip-in aim.
    - xb-tools\cup_hole1.py (by the shot physics session) adds the cup and flagstick. With Louise, the 9I,
      50/56 and 118.5 yards, five of the six aims from 1.50 to 1.55 m right go in (the 1.52 m aim misses).
      In these shots, the ball lands at about 117.8 yards, bounces once, hits the flagstick about 0.73 m up
      and drops in. That's almost exactly the first line. This test was rerun here.
    - With the flagstick removed, none of the 45 aims from 1.30 to 1.74 m go in. With it, 4 to 6 of them
      go in for each of three random seeds, three other flagstick surface codes and one other cup wall
      code, changed one at a time. All of them are between 1.50 and 1.55 m.
    - It's very sensitive. The whole range is about 6 cm wide. For other distances, only these aims were
      found (tested 4 cm apart, so narrower ranges can be missed):
          117.5 and 118.0 yards  1.68 and 1.72 m       118.2 yards  1.60 and 1.64 m
          118.8 yards            1.40 and 1.44 m       119.0 yards  1.36 m
      At 119.5 yards, seven aims to the LEFT (0.72-1.20 m) and two to the right (1.16 and 1.20 m) go in.
      Changing the wind by 10 degrees moves the aim to 1.88 or 1.12 m.
    - CORRECTION: an earlier estimate gave about a 12% chance, but it only used a 100% lie. With the lie roll,
      spread and 118-119 yards included, this aim goes in about 5% of the time with a single note, or 14%
      with a double note or G clef. See CHIP-IN CHANCES below for better aims.
    - The surface codes of the real flagstick and cup wall aren't known, and the flag's cloth isn't included.
      The player's power, pin and distance weren't recorded, and backspin hasn't been checked in play. So
      this shows how their aim COULD work, not that it's a reliable aim. Don't use the 0.5 / 1.5 wind rule
      as if it included the slope.
* Aims also depend on the power used and where the ball lands, so these numbers are only for these shots.
* First landing only: xb-tools\wind_drift.py gives 2.50 m per 1 m/s (0.61 / 1.83 for lines 1 / 2) for a 9I
  landing at 118 yards on flat ground (stat 1.25, +10). It's a quick check, not a full shot. The other
  first-landing examples given earlier shouldn't be used for where the ball stops.
* Wind strength builds up with height, reaching full strength 20 m above the start (0x54B970). So shots
  that fly lower drift less, even with the same spin.

CHIP-IN CHANCES                       SIMULATED, with the cup and flagstick. UNTESTED in play, and backspin
                                      hasn't been checked in play at all.
* Set-up: Louise, Big Air (Special, not the bonus club), Infinity, max loyalty, Mt. Sakura hole 1, 9I, main
  pin marker, 98-100% fairway lie, exact impact, sunny. Only use these aims for this shot.
* chipin_hole1.py tries many aims at five distances from 118 to 119 yards, then "check" tests the chosen
  aims with new random shots. Except for the row marked *,
  each chance below is from 280 new shots over 118-119 yards, accurate to
  about 6 percentage points. That only covers random variation, not mistakes in the simulation.
* SINGLE NOTE: the lie rolls 99% or 100% equally often, and the spread is x 0.5. DOUBLE NOTE OR G CLEF: the lie
  is always 100% and the spread is x 0.25. Both use the same numbers, so other G clef effects aren't
  included. The spread roll is uniform (0x585E7C-0x585FF8), and the lie roll is 0x583630-0x58379C.
* Power is in cursor steps out of 56. Aims are in grid spaces (3.048 m): - = left, + = right.
      wind               shot             power   aim     single note   double note or G clef
      none               super backspin   49      -0.93   15%           61%
      none               backspin         49      -0.75   14%           58%
      none               no spin          50      -0.13   23%           44%
      1 m southwest      no spin          50      +0.18   24%           60%
      1 m southwest      topspin          50      +0.10   18%           52%
      1 m southwest      super backspin   49      -0.31   17%           36%
      1 m southwest      super backspin   50      +0.50    5%           14%   (the player's line 1 aim *)
      0.5 m left         super backspin   49      -0.46   20%           60%
      1 m left           super backspin   49      +0.01   24%           59%
      1.5 m left         super backspin   49      +0.50   26%           61%   (line 1)
      1 m right          super backspin   49      -1.86   17%           63%
  * From 1,680 new shots of each kind by the shot physics session. The first 280 here gave 3% and 16%.
* That session also retested all 11 aims with its own test code and new seeds. 20 of the 22 chances agreed
  within 2 standard errors, and the other two were the line 1 aim above. It's the same simulation, so this
  only checks the sampling and scoring, not whether the simulation matches the game.
* WIND RULE: with super backspin at 49/56, 1 m/s of crosswind moves the best double note or G clef aim 0.93 to
  0.96 spaces. A player's rule (line 1 = 0.5 m, line 2 = 1.5 m) is 1 space per 1 m/s, so it fits these side
  winds closely. The slope is separate: with no wind, the best aim is already 0.93 spaces left. So for this
  shot, line 1 on the right fits about 1.5 m/s blowing left, not 0.5.
* LIMITS OF THE RULE
    - At 50/56, the same aims move about 0.8 spaces per 1 m/s. They start at the pin, and none of those
      side-wind or no-wind chances is above about 20%. They weren't retested.
    - At 49/56, the first scan gave 34% in a 1 m headwind and 11% in a tailwind (double note or G clef).
      They weren't retested, and other powers weren't tried in those winds.
    - Southwest wind includes a headwind, so don't use the crosswind rule on its own.
* The first scan stopped 5 m (1.64 spaces) from the pin, so it missed the best aim for 1 m right and gave 11%.
  The scan now goes 8.12 m (2.66 spaces) each way, and that case was rerun. The others weren't, so their
  aims are only the best found within 5 m.
* In every retest, at least 60% of the shots that went in touched the flagstick. That doesn't mean they'd all
  miss without it. The surface codes of the real flagstick and cup wall aren't known, and the flag's
  cloth isn't included.

TESTED IN PLAY: ONE RECORDED SHOT (2026-11-29)
* Mt. Sakura hole 1, Cup 1: Louise with Big Air and Infinity (Special club assumed), SW, full power (56), exact
  impact, SpinType 0, 98% lie, 92 yards from the pin and 2.1 yards uphill. The wind was 2 m at 82 degrees
  on the Practice menu, blowing mostly right. The debug text in the replay shows the same shot values.
* The pin was 0.494 spaces from line 1 in the aiming screenshot (the code says 0.5). The aim marker was
  about 1.03 spaces left of the pin. This assumes the camera was looking along the aim.
* The ball first landed at about 86.5 yards (between 86.41 and 86.57), about 0.34 spaces left of the
  ball-to-pin line. It then moved right, reached the cup's edge at about 92 yards and showed "Swirl".
  It came out to the left and stopped 1.4 ft away, with 91.89 yards shown.
* xb-tools\hole1_shot_sim.py runs this shot through the game's own code, with that aim. It tries two
  possible pins and five shot directions, because the exact ball position isn't known:
                                  recorded              simulated
      first landing               about 86.5 yards      86.56-87.00 yards
      left of the line there      0.34 spaces           0.21-0.33 spaces
      sideways at 92 yards        reached the cup edge  0.11 left to 0.15 right (spaces). For directions of
                                                        195-200 degrees, within 0.04 spaces of the pin
      stops, with no cup          hit the cup first     92.9-94.7 yards, 0.06-0.28 spaces right
  This replaces an earlier rough model (87.0-88.2 yards, and an aim of 1.15 spaces).
* So the simulation's landing distance and sideways movement both fit this shot. Its random spread isn't
  known (up to about 0.05 spaces for this exact impact), and the aim and landing were measured from images.
  It's one no-spin shot in one wind, so it doesn't test backspin.
* The other session's no-spin 9I check gives 121.03 yards in total for the recorded 100% lie shot, compared
  with 120.29. Its first bounce wasn't compared in detail.
* This shot showed a single music note, with SpinType 0 and a 98% lie. That fits the icon rules below: an
  exact impact with a 96-100% lie rolls 98-100%.

IMPACT ICONS AND BUTTON PRESSURE      CONFIRMED IN CODE, except where marked. The icon names and what players
                                      notice come from a player (2026-11-29).
* The code that picks the icon (0x60C780) stores a number at +100. For normal shots:
      number   when it's used                                  icon
      1        exact impact, without flag 0x80 or 0x100         single note
      0        exact impact with flag 0x80, but not 0x100       double note
      4        flag 0x100                                       G clef
      2        outer zone                                       not worked out
      3        missed both zones                                skull (LIKELY, see below)
  The numbers and their order are confirmed. Which picture goes with each number is LIKELY: it fits the
  player's description, but the code that draws the pictures wasn't fully traced. 1 fits the recorded shot
  above and the SpinType 202 skull shot, which showed a note with an exact impact. 3 fits the full-miss
  screenshot with a skull. Putts and the Everybody's Club have some different rules (0x60C7E8-0x60C8C0).
* The flags use the AVERAGE of five pressure readings, each from 0 to 255 (0x648F1C-0x6491F4):
      flag    icon           average pressure                       total of all five readings
      0x80    double note    45-55% (114.8-140.2 out of 255)        574-701
      0x100   G clef         46.5-53.5% (118.6-136.4 out of 255)    593-682
  The G clef range is inside the double note range. So on normal shots, a G clef also sets flag 0x80, and
  a double note means 45-46.5% or 53.5-55%. Exactly 50% is in the middle of both ranges.
* Normally, the impact must be exact too. Putts can set 0x100 without it (0x64917C), and there's one more
  way past this check that isn't worked out (0x6490B4).
* The pressure can't stay exactly the same. The second reading must be different from BOTH the third
  and the fourth (0x6490CC-0x6490F0 and 0x64917C-0x6491A0). LIKELY a button held at one fixed pressure
  doesn't count, even at exactly 50%.

WHAT EACH ICON DOES (normal shots, not putts. The Everybody's Club doesn't get the exact-impact bonuses.)
      icon          lie %                     control spread       other effects found
      single note   bottom half cut off       x 0.5                none
      double note   always the maximum        x 0.25               none
      G clef        always the maximum        x 0.25               can circle the cup's edge (0x54A92C)
* Examples of the single note's lie roll: 96-100% becomes 98-100%, and 98-100% becomes 99-100%.
* A 100% lie doesn't prove a double note or G clef. A single note can roll it too, and the bonus club gives
  the maximum with an exact or inner-zone impact. It also halves the spread (see shot system.txt).
* The player says a single note doesn't influence the random part. The icon itself wasn't found to change
  anything, but the EXACT IMPACT that shows it does: it gives the x 0.5 spread and the better lie roll
  above. Compared with a double note or G clef, it doesn't guarantee the maximum lie.
* The player says the G clef gives the straightest shot. The code gives it the lowest spread from impact,
  x 0.25, but the double note gets the same x 0.25. Nothing else found in the launch or flight code makes
  a G clef straighter. The only tests of 0x100 found there are for circling the cup and for the AI. A check
  that uses the flag in another way could have been missed, so an in-play comparison is still useful.
* Neither flag removes all the random spread.

Extra details found for the simulation
* The launch speed is V x cos(base angle) x launch power (0x58474C). The lift value starts at
  V x sin(base angle) x sin(90 degrees x launch power, up to 1) (0x584780-0x584794, 0x5860C8-0x5860E4).
  The base angle includes the power and range steps. The spin stat and backspin steps come later
  (0x584DC0-0x584F98), so they only change how much the speed is tilted up (0x5860E8-0x586188). On low
  skull shots, the lift uses 99.6/60 instead of V, for any club (0x584750-0x58477C).
* Each frame adds lift at right angles to the ball's movement: 0.0341 x lift value x speed, or 0.08
  instead of 0.0341 on low skull shots (0x54BA34-0x54BB84). The lift value drops by 1.6% per frame, or
  0.5% on low skull shots (0x551E18-0x551E4C). CORRECTION: an earlier note called this the sidespin
  curve. The sidespin push is separate: 0.00003 x sidespin, starting after 1 second. Sidespin drops by 1%
  per frame from launch, so about 55% is left when the push starts (0x54BB9C-0x54BD1C).
* Each frame moves the ball (0x54C558-0x54FE04) before drag (0x5514B0-0x551694). With that order, the
  standard 9I in wind_drift.py carries 107.2 yards of its 115-yard range at launch power 1, with no spin or
  wind.
* The launch-power search measures where the ball STOPS on flat ground. The shot physics session found
  that the ground is green (code 4), unless the pin is at least 20 yards past the Power mode range. Then
  it's fairway (code 1). This wasn't rechecked here.


10. THE VOICE LINE WHEN THE BALL IS IN, OR VERY CLOSE
-----------------------------------------------------
In short: the golfer says their jy_..3 line when the ball will finish within 0.5 m (1.64 feet) of the middle
of the hole. A player worked out "below around 1.63 feet" from playing, which closely fits the code's limit.
                          CONFIRMED IN CODE (GAME.BIN), except where marked. Lines CONFIRMED IN PLAY by a player.

* The distance is worked out right after the game calculates the whole shot (0x5834A0), before you see
  it. It's the horizontal distance from the pin to the ball (0x563A38-0x563AC0, stored at 0x6CD990). LIKELY the
  ball is where the shot will finish. If so, the line gives away a good result early.
* The check is 0x57EAB4-0x57EBB0. All of these must be true:
    - the distance is 0.5 m or less, so exactly 0.5 m counts too (0x57EB68-0x57EB80)
    - a stroke count for the hole (0x587CB0) isn't above a limit. The limit is 1 when the byte at 0x51BC91 is
      7, and otherwise a number from the hole's data minus 1. LIKELY that number is par. Which strokes
      are counted is OPEN, so the exact score limit isn't known.
    - for a putt (club 13), the ball starts at least 10 m (32.8 feet) from the pin (0x57EB44)
    - the golfer isn't Sam (3) or Hubert (21)
* WHEN IT PLAYS: the game searches backwards through the shot's saved positions for the last one more than
  2 m from the pin, measured horizontally. LIKELY the line plays at the next one, as the ball comes
  within 2 m for the last time (0x57E118-0x57E1D8, checked at 0x57EAB4). If no saved position is more than 2 m
  away, no time is set, so the line LIKELY doesn't play.
* WHICH CLIP: the check plays sound slot 15 (0x57EBA0). A golfer's jy_ clips go in slots starting at 12
  (0x579330), so 15 is clip 3. The developer menu's sound page also lists JY3 as block 15 (section 7).
* SAM AND HUBERT: their clips are on the disc, but a player says neither one plays in the game. That fits
  this check, which skips both golfers. No other direct use of slot 15 was found, but an indirect one could
  have been missed. The code doesn't say why they're skipped. The clips are:
      Sam      01-audio-wav\sound\voice\pc_game\Sam (sam)\jy_sam3 - This is no good!.wav
      Hubert   01-audio-wav\sound\voice\pc_game\Hubert (hub)\jy_hub3 - Failure is imminent.wav
  Their words are automatic transcriptions. On the disc, each golfer's jy_ clips are packed together in
  SND\PC_GAME\SAM\JY_SAM.XB and SND\PC_GAME\HUB\JY_HUB.XB.
  To try one in a round (UNTESTED): play as Sam or Hubert and open the developer menu's sound page. Set BLOCK to
  15 (JY3), and BANK and NUMBER to 0, then press Square. It only works if the clip is already loaded. The
  sound page doesn't load JY clips itself.
* Each golfer's clip is below (01-audio-wav\sound\voice\pc_game). A player corrected Emma's, Louise's, Misaki's
  and T-Bone's lines, and says the others that play are correct. The WAV names match, but leave out
  Emma's "?" because Windows doesn't allow it:
      Allan      jy_all3   SLIDE ON!
      Brad       jy_bra3   Solid!
      Chaos      jy_cha3   I'm freaking out!
      Emma       jy_emm3   Wha?
      Falcon     jy_fal3   Keep going!
      Hubert     jy_hub3   Failure is imminent   (transcription; not played)
      Jak        jy_jak3   Go
      Kamala     jy_kam3   Oh!
      Lin        jy_lin3   Keep it going!
      Louise     jy_lou3   Go in, little fella!
      Maya       jy_may3   Just keep rolling yo!
      Mel        jy_mel3   So close!
      Mike       jy_mik3   It's tanking!
      Misaki     jy_mis3   Roll or die!
      Phoebe     jy_pho3   Please
      Ratchet    jy_rat3   Always room for improvement
      Regis      jy_reg3   Alright!
      Renee      jy_ren3   Go in!
      Sam        jy_sam3   This is no good!   (transcription; not played)
      T-Bone     jy_tbo3   You best roll, ball!
      Tiffany    jy_tif3   I'm out!
      Toni       jy_ton3   Come on, baby!
      Z          jy_zzz3   KICK IT HOSS!
      Zeus       jy_zeu3   Just roll


11. DO CADDIES OR COSTUMES AFFECT YOUR SHOT?
--------------------------------------------
In short: no effect was found. Nothing found in the code lets a caddie (including Clank) or a costume help
or hurt your shots, or change the wind, weather or lie. Only the GOLFER'S loyalty helps.
                          Addresses READ IN CODE (GAME.BIN, unless marked). A player says "no effect" can be
                          marked as TESTED (no test details were recorded). The code search still has the
                          limits listed at the end of this section.

* GOLFER LOYALTY HELPS: half loyalty gives -0.05 control and +2 power shots. Full gives -0.10 and +4. A lower
  control number means less random spread (see shot system.txt).
    - The control code (0x582B10) reads the loyalty level at player +4376. When a round is set up, SYSTEM.BIN
      0x2E1ED8-0x2E1EE8 gets that level from the golfer's use count (0x2E41D0, for 24 golfers). Another
      branch sets it to 0.
    - Caddie loyalty has its own function (SYSTEM.BIN 0x2E4230, for 10 caddies). The search below didn't
      find the shot code calling it. The uses that were read are for caddie reactions and voice clips.
* GOLFERS' COSTUMES: the costume (player +4372) is stored separately from the golfer number, so the golfer's
  stats and loyalty stay the same. Many costumes need full loyalty before the shop sells them. If a golfer
  seems better in one, it could be the loyalty.
* THE SEARCH: it covered 16 main functions for the swing, control, distance, lie, launch, wind on the ball,
  flight and bounces, plus the functions they call directly. Whole functions were searched, including code
  reached through jump tables.
    - It found no reads of the golfer's costume, the caddie (0x51BDC8) or the caddie's costume (0x51BDC9).
    - As a check, the first version of the search found reads of the golfer, club, ball and golfer loyalty,
      and reached the weather code. It missed jump tables, so the whole-function version replaced it.
* TWO THINGS THAT LOOKED SUSPICIOUS:
    - Random rolls: the caddie code does use the shot's random state ([0x6CDCD0] + 500). It saves the value
      (0x5D68E4), sets it to 1 for a ground check, then puts the saved value back (0x5D6920).
    - Ball flight: the flight code can reach code that reads the caddie's position and rotation (0x54B370 ->
      0x554590 -> 0x5EBD70 -> 0x5ED0E0). LIKELY this only places a visual effect. In the parts that were
      read, nothing is written to the ball.
* The caddie code searched (0x5C8000-0x5DD000) has no direct call to the collision test (0x238C00) or the
  shared random function (0x121BC0). Caddie actions 8 and 11 are called SYAGAMI (crouching) and HASIRI
  (running). LIKELY caddies react to the ball, instead of changing where it goes.
* A CADDIE DIFFERENCE THAT WAS FOUND: their voice lines. The code (0x5DCD30) skips line IDs 2-5 and 16 for
  Kayla, and swaps IDs 4 and 5 for Kaz and Clank.
* WHAT ISN'T RULED OUT (OPEN):
    - Calls made through pointers weren't all followed. So the ball hitting a caddie can't be completely
      ruled out.
    - A yes/no value based on the golfer's costume (0x587DE0) is used in four places. LIKELY these choose
      camera shots or scenes, but they weren't fully traced. One (0x63E510) can change how many shared
      random numbers are used. The shot code searched uses its own random state instead.
    - How the wind is chosen wasn't traced. If it uses the shared random numbers, a costume might change
      WHICH random wind you get. Nothing was found that makes the wind better or worse.


12. THE AI'S SCORE PLAN, AND HOW FAR IT CAN GO
----------------------------------------------
In short: CPU players plan a score for the round, and the AI's mistakes depend on that plan. This helps explain
sudden chip-ins. Hard Z's base plan is the lowest, at 19 under par. In emulator tests from one spot, the AI
always found a chip-in within 10 tries with mistakes off. The real shot needs the same random state to repeat
it reliably.
                          Plan and mistake code CONFIRMED IN CODE (GAME.BIN, unless marked), except where
                          marked. The test results come from an EMULATOR running the game's code.
                          The unedited game's plan and mistakes are UNTESTED in play. A player has tried
                          a cheat based on this section (see the end of TESTS OF THE REAL AI SEARCH).

THE SCORE PLAN (0x587F10 calls 0x548160)
* Each golfer has a Normal level (0x6871C0) and a Hard level (0x687240). 0x6872C0 turns the level into a target
  for 18 holes. These are BASE targets. "Keep" is the first keep roll, explained under MISTAKES:
      Golfers                                Normal   Hard Normal keep Hard keep
      Z                                         -11    -19         61%    100%
      Jak                                       -11    -18         61%    100%
      Ratchet                                   -11    -17         61%     94%
      Renee                                     -10    -17         56%     94%
      T-Bone                                    -10    -16         56%     89%
      Falcon, Louise                             -9    -15         50%     83%
      Maya, Zeus                                 -8    -14         44%     78%
      Kamala                                     -6    -13         33%     72%
      Chaos                                      -4    -12         22%     67%
      Toni                                       -2    -11         11%     61%
      Sam                                         0    -10          0%     56%
      Hubert                                     +2     -9          0%     50%
      Brad, Regis                                +4     -8          0%     44%
      Misaki, Lin                                +6     -6          0%     33%
      Allan                                      +8     -4          0%     22%
      Phoebe, Mike, Emma, Mel, Tiffany          +11     -2          0%     11%
* Jak and Ratchet have Hard numbers in this table, but a player says you can't play against Hard versions of
  them.
* The target isn't a fixed final score. Harder pins, the course, the weather and a special course for some
  golfers can change it. The lowest 18-hole plan allowed is -25. One flag (8) uses another rule, which wasn't
  traced.
* The plan is split into hole targets (player +4228). Planned eagles go on easier holes and planned bogeys on
  harder ones. This uses the stroke index, not par.
* Player flags (0x51BCE8, copied to player +4364): 1 = CPU, 2 = Hard, 4 = left-handed. Round setup uses player
  type 10 for a CPU player and 11 for Hard (SYSTEM.BIN 0x2E1E60-0x2E1EA4).
* EMULATOR: 150 plans matched the base targets. That's 25 each for Z, Jak and Phoebe, on Normal and Hard, with
  a made-up par-72 course and the other changes set to 0. Hard Z averaged 3.2 eagles and 12.6 birdies.
* In a player's save state (Hubert, Practice), the plan's total was +2. That's Hubert's Normal target.

MISTAKES (after the search, 0x5896E4 on)
* The AI compares the stroke number with the hole target (0x588BC0). At 0, it has to hole this shot to meet
  the target. Above 0, it's already missed the target.
* If the target is eagle or better, the mistake step is skipped, unless the stroke number is 1 below the
  target.
* For full shots (not putts or the Everybody's Club), at 0 or above:
    - Deliberate power and aim mistakes are normally turned off, and the timing offset goes back to 0.
    - But if the last try went in, the AI can still spoil that shot. The first roll decides whether to keep
      it. The chance is the round's target / -18, from 0% to 100%. If it fails, other checks can still save it.
    - The shot is always kept if the hole target is under 2, or the byte at 0x51BC92 is 3.
* Below 0, mistakes depend on how far below, and whether the AI is aiming at the pin. Full shots (except with
  the Everybody's Club) start with a timing offset that can be changed later. Going by the base plan, the
  chance it starts at 0 is 82% for Hard Z, 66% for Normal Z and 24% for Normal Phoebe.
* Putts have separate rules that aren't fully worked out (OPEN).

CATCHING UP (0x5878C0-0x587C08)
* After each hole, the AI adds the target minus its score, limited to -1 to +1, to a running total. If it's
  behind, it usually lowers a later hole's target by 1. If it's ahead, it can raise one by 1.
* It normally looks at the next 4 holes first. If it's behind, it can look further ahead.

TESTS OF THE REAL AI SEARCH                                            EMULATOR
* These used memory from a player's save state: Hubert in Practice, 135 yards from the pin on Mt. Sakura hole 1.
  They ran the game's AI, shot and collision code with the loaded course. System calls, memory requests, the
  clock and one PS2 vector unit (VU0) box check were replaced. The box check follows the game's own rules.
* In the first test, the three tries finished 2.12 m, 0.25 m and then 0.04 m from the pin. The last one went in.
* Normal AI: 4 of 6 searches found a hole-out within 3 tries. The mistake step then gave all four a timing
  offset of 2 or -2.
* With mistakes turned off and up to 30 tries, 24 random states gave these results:
      Found a hole-out within    1 try   3 tries   5 tries   10 tries
      Searches                   2       18        22        24 of 24
* Each shot was then simulated again as a real shot, with the flags for a perfect impact (9):
      same random state as the search       24 of 24 went in
      a different random state               5 of 24 went in
  So a matching random state matters a lot. It's still OPEN whether the normal game always keeps it the same.
* The game builds the real shot at SYSTEM.BIN 0x2F8280. For CPU players, it uses the exact power saved by the
  search (player +2436). The aim comes from the game object. In 6 tests, both matched the search exactly.
* An experimental Tournament cheat skips mistakes, usually allows 20 tries, and sets the same random state
  before the search and the real shot. All 6 emulator tests of it went in. The test supplied the timing, spin
  and perfect-impact flags. A player then used the cheat in two Tournament rounds and scored -36 in both:
  left-handed Z on Mt. Sakura and Louise on Aloha. The cheat isn't included in this folder.

THE BEST POSSIBLE SCORE                                    DISTANCE ESTIMATE, NOT A LIMIT OR PREDICTION
* On the 12 18-hole courses, distance alone suggests a best score of about 31 to 33 strokes (38 to 41 under
  par), depending on the course and tee. This uses the straight distance from tee to pin, and up to 291 yards
  for the first shot and 257 for the second.
* Those distances use the highest total power (1.22) and the 10 yards a power shot adds. Full Power's random
  extra distance, slopes, wind and extra roll aren't included, and might make a lower score possible. Doglegs,
  trees and bad lies are ignored too, so even this score may not be reachable. Z's own power is 1.17, so Z
  needs gear to reach 1.22.


13. SHOT CAMERAS: WHAT THEY MEAN, AND WHICH ONES GIVE THE RESULT AWAY
---------------------------------------------------------------------
In short: the game works out the whole shot when you hit it, and some camera choices check where the ball will
finish. The useful tells come after you skip a shot. In a normal shot, the miss camera (camera 5) comes at the
very end.
                          The checks are CONFIRMED IN CODE (GAME.BIN). It's LIKELY that every holed ball finishes
                          on the cup surface (19), because the holed check needs it. Everything is UNTESTED in
                          play, except for the recordings at the end. What each camera looks like is OPEN.

* The current camera and part numbers are at +180 and +184 of the camera object ([0x6D0B60]). "5/0" means camera
  5, part 0. The game's own names for the cameras weren't found.
* The shot's final surface is saved at 0x6CDA59. The camera code (0x63C9B0) checks whether it's the cup
  (0x63DA40-0x63DA50).
* 0x6CDA3C is LIKELY the skipped-shot flag. It's set when a button check passes and there are enough frames left
  (0x55FDD8-0x55FF00).

TELLS                                   These apply to the live shot, not replays
      Camera          Means                  When it's used
      5/2             the ball won't go in   after a skip, with any club except the putter
      5/3             the ball won't go in   after a skip, with the putter
      21/1            the ball won't go in   after a skip, if flag 0x6CDA3E is on. It depends on a button check
                                             that isn't worked out
      20/6            final surface: cup     ONLY after a skip. In a normal shot it isn't proof (see below)
      5/0, 5/1, 5/4   the ball won't go in   at the end of a normal shot, so there's almost no warning
* 5/2 and 5/3 are skipped if the final surface is one the surface table marks (0x687C30). Surfaces 20-25 are
  marked. Not seeing one doesn't mean the ball is going in. Other checks can skip any camera here too.
* 5/1 is for the putter. 5/0 is for other clubs. 5/4 has about a 1 in 3 chance to be tried first. It also needs
  a final surface of 3-6, and other checks to pass.
* With the values in the game's files, 5/0, 5/1 and 5/4 wait for the last frame of the saved shot (0x63DA74-
  0x63DAA8, 0x63DFB8). They aren't used in game mode 7 (0x51BC91), LIKELY minigolf.
* No other way to choose camera 5 for a shot was found. It isn't in the first-view lists, and no camera 20 part
  switches to it. The search covered the calls to the camera request function (0x63C990) and the tables they
  use. It didn't cover every possible direct change to the camera.

NOT PROOF
      Camera          When it's used
      20/6            normal shot: the ball gets within about 9.5 cm of the hole, plus other checks and random
                      rolls. This code doesn't check the result unless the shot was skipped
      20/9            the ball passes near the pin, plus speed and direction checks. No result check was found
      20/7, 9/2       putts only. A close pass, plus other checks and random rolls. No result check was found
      20/49, 20/50    the golfer's current animation, plus other checks. Some look at hazards or other shot
                      results. No direct cup check was found, so they don't prove either result
      20/37           used in many places. One place checks for the cup, but the camera alone isn't proof
      20/54, 20/55    start on a saved frame. What the frames mean is OPEN
      20/28           needs more checks that aren't worked out
      16              used when the hole-out celebration starts, so it isn't an early tell

THE FIRST VIEW (0x63BEE0)
* It's picked from these lists (0x6B4A90). Which list is used depends on things like the club, the distance and
  the game mode. Those rules aren't fully worked out:
      0    1/0, 20/56, 20/14, 20/33, 20/22, 7/3, 20/18, 7/1
      1    1/0, 20/56, 20/14, 20/22, 20/35, 20/18, 20/44
      2    1/0
      3    1/0, 10/1, 7/5, 20/51, 20/53, 11/0, 3/3, 20/7
      4    1/0, 20/11, 20/51, 20/7
      5    1/0, 20/11
* The first view checks the result too (0x63C3A8). If the final surface isn't the cup, the game looks for some
  saved shot events. Which events count isn't worked out. If it finds one, that can rule out some views. 7/3 is
  the only one outside camera 20 that this rules out. Camera 20 uses other rules that aren't fully worked out.
* This isn't a reliable tell. Good shots and misses without one of those events can still use any view.

RECORDED IN PLAY (an emulator running the real game, Mt. Sakura hole 7)      ONLY TWO SHOTS
      Ace                   20/48, then 20/9 about 3 m from the pin
      Missed by 1.62 m      20/41, then 5/0 at the end
  This fits the code, but two shots aren't enough to say what 20/48, 20/41 or 20/9 mean.


14. POINTS: HOW EVERY SHOT IS SCORED, AND HOW WATER BOUNCES WORK
----------------------------------------------------------------
In short: the longer the chip-in, the more points it's worth, up to 300 from 260 yards or more. It has to be for
birdie or better. Each water bounce is worth more than the last, up to 80.
                          CONFIRMED IN CODE (GAME.BIN), except where marked. 0x60DEA0 and 0x60CCE0 choose the
                          awards, and 0x60DC40 adds the points. "CONFIRMED IN PLAY" totals came from an
                          emulator running the real game. The other awards are UNTESTED in play.

* Points are added to the round's total at 0x5127D8 (888 bytes apart for each player) and to a second total at
  0x512840. The limit for both is -9,999 to 999,999. Stage Trial 6's 2,800-point check uses the first total.
* This function skips an award if 12 are already listed. In VS Mode (0x51BC91 = 4), it skips CPU players' awards
  unless flag 8 or the byte at 0x51BCA0 is set.

SCORE, WHEN THE BALL GOES IN
      Hole-in-one (any par)                              400
      Double eagle (3 under par)                         500
      Eagle                                              300
      Birdie                                             200
      Par                                                100
* A hole-in-one only gets the 400 for the score. It doesn't also get the double eagle, eagle or chip-in points.
  It can still get Hit the Pin, Hit the Flag and the other bonuses below.

CHIP-INS                                        Not an ace, with the putter, or from the green
      For birdie or better       40 + the distance to the pin in yards, from 50 to 300
      For par or worse           50
* The distance is measured flat (ignoring height), from the ball to the pin before the shot (0x55E700). The
  total is rounded down. 260 yards or more earns the full 300.
* CONFIRMED IN PLAY (Mt. Sakura hole 1). In all 3 tests, the tee shot got 20 (Fairway Hit), and the second shot got
  300 (eagle), its chip-in points and a 20-point bonus (LIKELY Homing Ball):
      Second shot   Chip-in   Expected total   Game's total
      227 yards     266       606              606
      171 yards     211       551              551
      214 yards     253       593              593

TEE AND GREEN SHOTS
      Fairway Hit                 20     first shot on a par 4 or 5, not O.B., final surface 3-6
      On the green from off it    50, 40, 30, 20 or 10, with at least 2 strokes left for par (the game's text
                                         says "Par Pace"). 50 is within 3 ft of the pin, 40 within 6, 30
                                         within 9, 20 within 15, and 10 is farther away
      Under-par opportunity       70     on the green in 1 on a par 4. It can be added to the award above
                                  50     on the green in 1 or 2 on a par 5. It can be added to the award above
      Long Putt                   50 + 2 for each whole foot past 30, up to 100. The putt must go in from at
                                         least 10 m (32.8 ft)
* LIKELY: "Par Pace" means on the green in regulation, so there are two putts left for par.

BONUSES
      Hit the Pin                 30     once per shot, if it hits the pin before it touches the green (section 15)
      Hit the Flag                50     hole-out for birdie or better. It needs the ball's flag hit value (+369)
      Homing Ball                 20     at least 2 counted pole hits (+296). Needs backspin of +7 or more
      Rising Ball                 20     the ball rises up the pole (0x6CDA74). Needs super topspin (section 15)
      Spiral Shot / Spiral Putt   20     hole-out with a spiral, which LIKELY means the ball circled the cup
* Homing Ball and Rising Ball don't need a hole-out. Spiral Shot is for other clubs, and Spiral Putt is for the
  putter.

WATER BOUNCE POINTS (0x60CD70)
      Bounce number      1     2     3     4     5
      Points            20    40    60    80    80          five bounces = 280
* Each bounce gets 20 times its number, up to 80. If the ball then goes in the water, "Bounce Failed..." is listed
  with 0 points. Its water penalty is separate. In the code read here, the bounce points aren't taken back.

PENALTIES                                       The game uses only the first one that fits
      O.B.                       -60
      Water hazard               -40
      Unplayable                 -60
      Sand trap (12-15)          -20

HOW WATER BOUNCES WORK (0x54D960)
* Each shot gets a bounce limit when the ball is set up (0x54AD20-0x54AEE0):
      Low skull shot                                     5
      Other shots, by vertical spin     -10              5
      (ball +172; topspin is negative)  -8 or -9         3 or 4
                                        -7               2 or 3
                                        -6               1 or 2
                                        -1 to -5         0 or 1
      Other normal shots                                 50% chance of 1, otherwise 0
      Shot types 3-5                                     0
* The limits with two values, and the 50% chance, use the shot's random state.
* On each water hit, the ball bounces if all of these are true:
    - it has bounced fewer times than its limit
    - on the first bounce only, a random roll is under 0.8 (an 80% chance)
    - it's moving at 7.2 m/s or faster
    - its angle passes a check that uses 60 degrees. LIKELY it has to be shallow enough, but the exact rule is
      OPEN
* UNTESTED in play. Super topspin and ultra topspin (SpinTypes 21 and 61) reached limits of 2 and 5 in two tests
  each in the real game, but none of those balls hit water.

ALL THE SPIN TYPES A PLAYER CAN MAKE (0x6BAC50, 0x6489A4-0x648A78, 0x64906C-0x6491F8)
* The button table checks each direction separately. If you press diagonally, its vertical and sideways spins
  can be added together. For example, Up+Right at power and Down+Left at impact gives 36. With a fresh, hard
  Down press, it's 76.
* Trying every d-pad direction at power and impact with that table gives 45 SpinTypes, including skull shots. With
  the music-note flags (none, 80, or 80 and 100), that's 135.
* There's no ultra sidespin. Flag 40 is only added to super topspin or super backspin, by a fresh, hard Up or Down
  press. The strongest sidespin is super sidespin (14 or 18).


15. PIN, FLAG, RISING AND HOMING SHOTS
--------------------------------------
In short: a rising ball needs super or ultra topspin, and a homing ball needs backspin of +7 or more. Regular
backspin can reach +7 too. Homing isn't guaranteed. It aims with a random error, can bounce off the pole, and
can reach the hole too fast for the cup to catch it. The slower it arrives, the better its chances.
                          CONFIRMED IN CODE (GAME.BIN, and SYSTEM.BIN at 0x2EA...-0x2EB...), except where
                          marked. The key branches were checked again against the raw code. The sizes and
                          chances come from an EMULATOR running the game's own code. Pin -> rising -> flag shots
                          were also tested in an emulator running the real game. Players haven't tested any of this.

THE PIN AND FLAG                                 MEASURED with the game's own collision test (0x2EB470)
      Pole thickness         1.4 cm (0.046 ft, 0.55 in). It's round in all 8 directions tested. Hit type 24
      Pole height            its top is about 2.04 m (6.7 ft) above the green. It starts at the cup's bottom, 14 cm
                             down
      Ball radius            2.5 cm, so the ball touches the pole when its center is 3.2 cm (0.105 ft) from the
                             middle. To the ball, the pole acts 6.4 cm (0.21 ft) wide
      Flag length            reaches about 37 cm (1.2 ft) from the pole's center. Hit type 26
      Flag height            26 cm (0.85 ft), from 1.74 m (5.7 ft) to 2.00 m (6.6 ft) above the green
      Flag thickness         none. Because of the ball's size, it can hit the flag while its center is up to 2.5
                             cm to either side
      Displayed flag         91 x 64 cm in the model files. How it's scaled in the game wasn't checked
* These were measured on Mt. Sakura hole 7. Other courses' pins haven't been measured.
* FLAG DIRECTION: the game turns the flag using the wind direction (0x6CDAB4) before each pin collision test
  (0x2EABF0). At all 8 wind directions tested, the flag was about 3 degrees from the wind's value. In a separate
  simulation, the ball was blown towards that value. So the flag points the way the wind is blowing. The code
  doesn't check the wind's speed, so this should also apply at 0.
* The pin can't be hit when you play from the green, except in mode 7, LIKELY minigolf (0x55F77C-0x55F7A8).

HIT THE PIN: +30 (0x60CD28)
* The game saves the first frame the ball touches each type of surface (0x5491C0). The bonus checks 0x6CD880, which
  is type 4, the green. It isn't given if the ball touched the green on an earlier frame.
* So the ball can't touch the green first. In the code, bouncing on fairway or rough before hitting the pin
  still counts. Types 15 and 16 are also the green surface, but the bonus only checks type 4. Where 15 and 16 are
  used is OPEN.

RISING BALL: +20 (0x54A90C, 0x54F010, 0x550C94)
* Only super topspin can rise: topspin (1) + super (0x20) + exact impact. That sets 0x6CDA49 to 4, which lets the ball
  rise. Ultra topspin (61) and their combinations with sidespin work too, like 35, 39, 75 and 79.
* When a ball like this hits the pole:
    1. It stops, and its rising speed is set to 0.001 x (9 - vertical spin) m per frame. That's 0.019 at -10, the
       strongest topspin.
    2. It stays in place for 20 frames.
    3. It speeds up for 15 frames. At -10, it can reach about 0.30 m per frame (18 m/s). If it went straight up
       with no air resistance, that would be about 17 m. The real height hasn't been measured.
    4. It gets a small random push towards the hole. At -10, there's no push. At -4 or weaker, the maximum is
       biggest: 0.0003 m per frame. So -10 is also the straightest.
* Stronger topspin (a lower number) makes it rise faster and straighter.

HIT THE FLAG: +50 (0x54E078)
* When the ball hits the flag, the game sets its speed to just 0.003 m per frame (0.18 m/s), straight towards the
  hole, and removes its spin. LIKELY that's why it drops down by the pole and into the cup so often.
* The +50 also needs a hole-out for birdie or better. It can be added to Hit the Pin and Rising Ball. Together,
  they're worth 100 points.

PIN -> RISING -> FLAG: WHEN THE FLAG'S ANGLE WORKS
* A rising ball usually climbs the side of the pole it came from. If the flag is on that side, the ball can hit
  the flag's bottom edge. That happened in every test within 40 degrees of the flag's direction, starting about
  1.72 m up. It missed at 50. The real limit is somewhere between.
* So the flag should point back towards you, within about 40 degrees. That means a HEADWIND.
* At other angles, a rising ball can clear the flag and fall back onto it. In the falling tests, the ball hit the
  flag from 2 to 38 cm out, along the flag's direction. It has to be within about 2.5 cm of the cloth sideways.
* So the plan is: super or ultra topspin, a headwind with the flag pointing at you, and a ball that hits the pole
  before touching the green.
* TESTED in an emulator running the real game, with the CPU choosing the shots (an unreleased AI cheat): 11 of 11
  tries with the flag at a good angle scored exactly 500 points (hole-in-one 400 + 100 in bonuses). In 8 of them,
  all on par 3s, a test script set the headwind. The 40-degree limit wasn't tested this way.
* One simulated shot, frame by frame: it hit the pole 0.80 m up (frame 255), then the flag 1.73 m up (frame 286).

HOMING BALL: +20 (0x54A8F0, 0x54F2B0, 0x550694-0x550C74)
* A ball can home only if its vertical spin is +7 or more when you hit it (+288 starts at 0). In the simulator,
  +6 never homed and +7 did. Super backspin isn't needed, only enough spin.
* Homing starts when the ball bounces, not while it's rolling. It must be on surfaces 1-6 (green or fairway, for
  example) and at least 7 cm from the hole.
* The ball stays in place for 30 frames, then speeds up for 15 frames:
      Before hitting the pole   towards where it came from, NOT at the hole. This is why it can spin back
      After hitting the pole    towards the hole, with twice the acceleration
  The acceleration is 0.0004 x (vertical spin - 3) m per frame, every frame. After a pole hit, it's doubled.
* After a pole hit, the aim has a random error. The most it can be is asin(4.25 cm / distance to the hole), so it
  can pass the hole up to 4.25 cm to either side. Closer than 7 cm, the formula uses 7 cm, so the most it can be
  is about 37 degrees.
* "Homing Ball" counts pole hits (but not flag hits) by a ball that can home. It needs at least 2 for +20.

WHY A HOMING BALL GETS REJECTED
1. SPEED. Stronger backspin isn't always better. With no friction, homing after a pole hit would reach 3.1 m/s at
   +7 and 5.4 m/s at +10. The simulator's fastest were 2.8 and 5.1 m/s. In a simulated putt through the middle, the
   cup caught a ball at 2.07 m/s but not at 2.63. Near the edge, it has to be slower (see shot system.txt).
2. IT CAN BOUNCE OFF THE POLE. Normally, hitting the pole halves the ball's bounce and doubles the friction. That
   doesn't happen once homing has started (+288 above 0), so the pole can throw it back out (0x54D120).
3. THE AIM IS RANDOM. The error can be enough to miss the pole, or to reach the cup off-center.
4. IT CAN'T HOME AGAIN WHILE ROLLING. After a pole hit, homing can restart only if the ball bounces. A ball that's
   rolling keeps going, so it can roll away or spin out around the rim.

SIMULATED: how often a ball that had already hit the pole went in. Flat green, no wind, no flag. Real greens and
shots will be different:
      Speed when it first reaches the hole          Went in
      1.0-1.5 m/s                                   80 of 80    (100%)
      1.5-3.0 m/s                                   275 of 293  (94%)
      3.0-4.0 m/s                                   230 of 284  (81%)
      4.0-5.0 m/s                                   128 of 180  (71%)
      5.0-5.5 m/s                                   17 of 20    (too few to compare)
* With +7, 156 of 160 went in from 0.1-3 m. With +10, 146 of 200 went in from 0.1-5 m.
* This fits a player's observation that homing works best when the ball lands far behind the pin and comes back
  slowly. It has more distance to slow down. With +9 from 8 m and +8 from 5 m, all 30 of 30 went in.
* If it starts too far away, it stops before reaching the hole. That happened with +7 from 4 m, +8 from 6 m and
  +10 from 12 m. The exact limits weren't measured, and +9 reached the hole from 8 m, its farthest test.
* Starting the ball's homing without a pole hit made it go back the way it came, and only one test group went
  in: +7 from 0.1 m (4 of 4). Each test group had 4 balls.

HOMING WITH REGULAR BACKSPIN                      SIMULATED with the game's launch code (0x584160)
* The longest club that reaches +7 with regular backspin (Down only), by total spin stat (golfer + club + ball, up
  to 1.30). Full shots at 100% power from surface 3 (fairway) with a 100% lie:
      Total spin          Exact impact     Inner zone
      1.25-1.30           9I               PW
      1.20                9I               SW
      1.10-1.15           PW               SW
      1.05                PW               can't
      0.95-1.00           SW               can't
      0.90 or less        can't            can't
* This fits the Japanese tests in shot system.txt (9I at high spin, PW at medium, SW at low). They used exact
  impacts.
* Example: Z (0.95) needs an exact impact with the SW using Standard gear. With Turbo Spin Special clubs and the
  Turbo Spin ball (1.25), it's a 9I exact or a PW from the inner zone.
* Lower power and worse lies reduce spin. Outer-zone hits reduce it too, but weren't simulated. The Everybody's
  Club has its own limits: with total spin of 1.10 or more, only the SW reached +7.
* With super backspin and an exact impact, much longer clubs reach +7: the 4W at 1.30, the 5W at 1.15-1.25 and
  the 4I at 1.05-1.10 (not the Everybody's Club).


16. PAL TIMING: THE EUROPEAN VERSION'S FRAME RATE, SWING METER AND PHYSICS
-------------------------------------------------------------------------
Compared with Everybody's Golf (Europe, SCES-52582; matches Redump). CONFIRMED IN CODE, UNTESTED in play.
The European GAME.BIN loads at 0x549900 instead of 0x53CD80, so its addresses are different. Addresses below
are North American unless marked EU.

ALWAYS 50 HZ
* Every call that sets the video mode passes PAL (3) in the European version and NTSC (2) in the North
  American one (SYSTEM.BIN and MOVIE.BIN). No 60 Hz option was found in the code or the menu text.

THE SWING METER IS 20% SLOWER IN REAL TIME
* The meter moves the same amount per frame in both versions: +1 step going up, -1 going down, and +0.5 for
  club kind 13 (0x648DAC, 0x648E50, 0x648E2C; EU 0x657594, 0x657638, 0x657614).
* At 50 frames a second, each step lasts 20 ms instead of 16.7 ms. Impact zones are the same number of frames,
  so each zone also lasts 20% longer. Example: a 2-frame exact zone is 40 ms instead of 33 ms, and the 56-step
  fairway meter takes about 1.12 s instead of 0.93 s.
* So the timing isn't read faster than the frame rate. The windows are counted in frames, and PAL frames are
  longer. This fits players' feeling that the PAL version is easier. LIKELY: one meter update per frame (it
  fits the physics change below).

THE PHYSICS WERE ADJUSTED TO MATCH
* The ball moves the same distance per second in both versions. The time step is 1/60 s in the North American
  version and 1/50 s in the European one (x1.2, near 0x54AB04). Gravity-type values in flight (0x54B624,
  0x54B638, 0x54B7C4) and in bounces (0x54D2FC) are x1.44, which is 1.2 x 1.2.
* The value that makes wind grow with height went from 0.013611 to 0.0164. That's x1.205, not exactly 1.2.
  LIKELY rounding, which would make the wind about 0.4% stronger per second. Unproven.
* OPEN: air drag (0x5514F0) wasn't found in the European code, so it isn't checked.

OTHER DIFFERENCES IN THE METER CODE
* Two button checks are swapped (bits 0x20 and 0x40, and button numbers 5 and 6). LIKELY X and O. Unverified.
* The European version rounds the meter position to whole steps in a comparison where the North American one
  doesn't (near 0x648178-0x6483B8). What that changes isn't known.


17. MINNA NO GOLF 4'S NATIONAL TOURNAMENT MODE AND ITS PASSWORDS (JAPANESE VERSION)
----------------------------------------------------------------------------------
Minna no Golf 4 (Japan, v1.04 SCPS-15059 and v2.00; both match Redump). CONFIRMED IN CODE unless marked.
UNTESTED in play. Addresses are in the Japanese v1.04 files (MENU.BIN and GAME.BIN load at 0x485E00,
SYSTEM.BIN at 0x18B500).

THE "EMPTY" MENU SLOT
* Where the North American game has online play, the Japanese game has 全国大会 (National Tournament). Its
  help text says you enter a password issued on the Internet to join ("Aim to be #1 in Japan!").
* Players registered on the official site, got entry passwords there, then typed the game's RESULT password
  into the site for the rankings (from a 2006 mixi thread). The site is gone, so the mode looks empty now.
* The mode works offline: the password is checked on the disc, not on a server.
* On the disc: 132 tournament names (0x500A10 list), mostly seasonal (New Year Open, Valentine Ladies,
  Halloween Cup, Christmas Open...). Screens in MENU2\NTINFO.XB: tournament period, course, enter, interim
  results, "with prizes!!", "now open!", an "unofficial tournament" stamp, and every rule label.
* No original password was found online, and no website address was found on the disc.

HOW A PASSWORD WORKS (check 0x4A7D70, decoder 0x4A7EC0, bit swap 0x4A9220)
* 16 hiragana. Each one's position in a scrambled 32-letter alphabet gives a number from 0 to 31.
* Letter 1 is a checksum of the other 15. Letter 2 picks which of 8 alphabet sets the rest use. It and one
  bit of letter 3 also pick one of 8 lists of 32 bit swaps.
* The alphabets (0x50E270) and swap lists (0x510270) are XORed with two item names from SYSTEM.BIN:
  インフィニティボール (Infinity Ball) and サイドスピンボール (Sidespin Ball).
* The game also rejects a few combinations (for example, a course number of 12 or more).
* EMULATOR TEST: the game's own decoder, run in ee_emu.py, accepted 40 of 40 random passwords made by
  mng4_passwords.py, with the right name and edition, and agreed on 20 of 20 one-letter changes.

WHAT A PASSWORD SETS (MENU 0x4A39F0 copies it into the round settings at 0x465B90, the same layout as the
North American settings at 0x51BC98)
      Setting              Values
      Tournament name      0-127 of the 132 names
      Edition (第N回)       1-512. 1-256 official; 257-512 LIKELY show the "unofficial" stamp (0x4D5034)
      Course               0-11, the 12 18-hole courses
      Golfer limit         0-23 one golfer, 30 men only, 31 women only, 29 none
      +2 strokes           rough, sand, trees: rule flags 0x1, 0x2, 0x4, the same as the Stage Trials
      No backspin          rule flag 0x10, the same as the Stage Trials
      Big Cup              cup size x2 (rule flag 0x80; 0x4A1450 picks 2.0 instead of 1.0)
      Club / ball limit    none or one set (LIKELY Standard, Beginners, Everybody's / Standard, Beginners)
      Wind                 seed 0-14 fixed, 15 random (GAME 0x4A1E64), plus a strong wind switch that
                           raises each hole's default wind level by 2, up to 5
      Weather              0-13 fixed rain pattern, 14 = light rain on every hole (the "100% rain"
                           option), 15 random. The season gives a rain chance and hole count (0x5BA330)
      Pins                 LIKELY: seed 0-14 fixed, 15 random; picks 1 of 5 positions per hole (0x4A2428)
      Tees                 LIKELY regular or back (lands on the North American tee setting's place)
      Season               LIKELY 0-3
      Advanced Mode        LIKELY (rule flag 0x8; turns off three display settings)
      Mirrored course      LIKELY (a flag checked in about 56 places; 0x58D0F4 flips a sign)
      New Peoria handicap  LIKELY: on/off, plus 1 of 8 sets of 12 "hidden" holes per course (0x276690)
      Tournament ID        LIKELY: 8 bits copied into the result password (0x4A89A0)
* The fixed wind, weather and pin seeds are why every player in a tournament got the same conditions.
* One more 5-bit value is decoded but never used (LIKELY filler).
* Example (made, not from the original site): よむひあせらたりはやきかはらゆあ = 第3回 お正月オープン
  (3rd New Year Open), every rule off. Accepted by the emulated check. TESTED in the game (2026-12-16).
* Second example: はむひらいらくりはやゆきつらしあ = 第3回 お正月オープン with rules on (Big Cup, sand
  and rough +2 strokes, LIKELY Advanced Mode, club limit 3). TESTED in the game (2026-12-16).
* "mng4 national tournament passwords.csv" in this folder has one made password for each of the 128
  names in the table at MENU.BIN 0x500990: 1st edition, every rule off, no golfer limit, and the 12
  courses in turn. Each one passed the decoder's check; none has been tried in the game (UNTESTED).

Normal rounds pick new random weather, pin and wind seeds each time (SYSTEM 0x231B68), apart from one
condition that wasn't traced. So a fixed seed doesn't explain rain always landing on the same holes.


LEADS
-----
1. Shop stock and courses    found: normal stock, prizes, special rewards and courses (sections 2-4).
                             OPEN: the details marked OPEN in sections 3 and 4.
2. Unused betting modes      found: five bets have scoring code, but their display is never created.
                             Olympic has text but no scoring call (section 8).
3. Button combinations       searched: one reset, confirmed in play, and nothing that unlocks anything
                             (section 7, with the search limits). OPEN: the in-round reset's code.
4. Debug features            mostly done: section 7 lists all five developer pages line by line, the club
                             debug info, setup, other leftovers and the search limits. The main, sound and
                             character pages and club debug info are confirmed in play with TCRF's codes,
                             but most individual lines are UNTESTED. The money button is OPEN, and no
                             model viewer text was found.
5. Erika, items 74 and 98    mostly done: shop id 99 ("Erika") is the Pinch-hit Coupon, and ids 74, 97 and
                             98 have no priced row (section 4). OPEN: why those numbers are skipped, and
                             why the name Erika is in the game's list.
6. What loyalty changes      partly done: golfer loyalty improves control and adds power shots. No effect of
                             caddie loyalty on shots was found (section 11). OPEN: everything else that
                             golfer and caddie loyalty change.
7. Stage Trial rules         done: a player gave every rule, and they fit the rule values (section 4). Only
                             the no-backspin code has been traced.
8. Straight-in gravity       OPEN: shot system.txt says the byte at GAME.BIN 0x6CD9CB makes gravity
                             act straight into the green. The code at 0x55FFA8 sets it. Which feature uses
                             it isn't known.
9. AI shots and the grid     mostly done: the AI search, grid spacing and wind are in section 9. OPEN: proof
                             that the real shot starts with the same random state as the AI search, and
                             in-play tests of the chip-in chances (especially with backspin),
                             the grid, wind and save states.
10. Near-hole voice line     mostly done: section 10. OPEN: which strokes are counted, and whether Sam's and
                             Hubert's unused clips can be played in the game with the sound page.
11. Caddies and costumes     mostly done: no effect on shots was found, and a player says that can be marked
                             as tested (section 11). OPEN in the code: pointer calls, the four costume
                             checks and how the wind is chosen.
12. The AI's score plan      mostly done: the plan, mistakes on full shots and catching up (section 12).
                             OPEN: putts, the rule for flag 8, whether the normal game keeps the random state
                             the same (lead 9), and tests of the unedited AI's plan in play.
13. Shot cameras             partly done: the main result checks are in section 13. OPEN: what each camera
                             looks like, tests in play, and the rest of the camera code.
14. Points                   mostly done: the points during a round are in section 14. OPEN: points added after
                             the round, and most awards haven't been checked in play.
15. Pin and homing shots     mostly done: section 15. OPEN: tests by players, other courses' pins, surface types
                             15 and 16, and how high a rising ball really goes.
16. PAL timing               mostly done: section 16. OPEN: air drag, the wind value's extra 0.4%, the
                             swapped buttons, the extra rounding, and a timing test in play.
17. National Tournament      mostly done: section 17. Two passwords work in the game. OPEN: the LIKELY settings, the
                             result password (0x4A89A0) and how rainy holes are picked.
~~~~

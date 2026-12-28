# Passwords

~~~~text
PASSWORDS - Hot Shots Golf Fore! (North American version)
==========================================================

QUICK ANSWER
------------
* Enter these under Options > Password. All 102 passwords are listed at the end, and in passwords.csv.
* 32 LOYALTY passwords raise a golfer or caddie to full loyalty. A player has thoroughly verified them
  in the game.
* 67 SHOP passwords put an item on sale. Going by the game's message ("was displayed in the store"),
  you still have to buy it.
* 3 SPECIAL passwords: REZTWS opens every opponent in VS Mode, XKWGFZ lowers your tournament stage,
  and MKJEFQ starts a price-reduction sale in the shop.
* Nobody has reported testing those other 70 for this archive. If you test one, please post the result
  in #hsgf-archive.

"Since conditions are not fulfilled, a password is not received." means the password is correct, but
you can't use it yet. From the code:
* A club's A-class password needs the basic club first. Its Special-class password needs the A-class
  one first.
* Loyalty passwords check something about the character first, probably that you've unlocked them.


THE LOYALTY PASSWORDS
---------------------
There's one for each of the 24 golfers, and one for each caddie except Clank and Daxter. The game's
message is "The love to <name> becomes deep."
* The code keeps raising that character's loyalty until it reaches level 2. The game calls 5 uses
  level 1 and 10 uses level 2, so this is full loyalty.
* WHY NOT CLANK OR DAXTER? A new game sets both to 10 uses, the number needed for full loyalty.
  LIKELY they don't have passwords because they'd have nothing to gain. See save file format.txt.

ARE THEY A NEW FIND? As far as we can tell, these 32 North American passwords weren't documented before.
* NOT LISTED ON the four cheat sites first checked (GameRevolution, Cheat Code Central, SuperCheats and
  GamesRadar), four more pages read on 2026-11-29 (AbsolutCheats, innerfasr, uw.netlify.app and
  xneo.jp) or Chapter Cheats' password page.
* SEARCHES for three of the codes on Neoseeker (including its forums), GameFAQs and GameHacking's forum
  found nothing.
* COULDN'T BE CHECKED: Neoseeker's page, GameFAQs' cheats page and Japanese password list (all blocked),
  and the Cutting Room Floor wiki's page about this game (tcrf.net). They may be listed there or
  somewhere else.

LOYALTY PASSWORDS THEMSELVES AREN'T NEW. Japanese sites, including uw.netlify.app, xneo.jp and
kakusi.jp, list them for the Japanese version, Minna no Golf 4.
* kakusi.jp has 34: 24 golfers and 10 caddies.
* They're in hiragana and are different from the codes here. For example, the one for Aya (Phoebe's
  likely counterpart) is "fu-ra-wa-mo-se-shi".


HOW THIS WAS CHECKED
--------------------
GameRevolution's list has 70 codes. The formula below gives 67 of them exactly. The other three look
like typing mistakes on that page:
  it says BLVLHSI   the game has BVLHSI   100t Hammer Club, A-class
  it says MSCRUK    the game has MCSRUK   100t Hammer Club, Special class
  it says JVQVKQ    the game has KVQVKQ   Voice Changer
* Other sites also list BVLHSI (Cheat Code Central, SuperCheats) and MCSRUK (SuperCheats). KVQVKQ
  wasn't on any of the sites checked.
* GameRevolution calls two costumes "Suzuki" and "Nanako". In the game's own item list, they're Mel's
  and Lin's.


WHERE THE PASSWORDS COME FROM (technical)
-----------------------------------------
The passwords aren't stored as text. OFFMN.BIN (a program file) has a seed number, reward type and
reward value for each one. When you enter a password, the game builds all the correct ones and compares
them with yours.

Each password is six letters, built from its seed like this (all in 32-bit whole numbers):
  v = seed
  n = ((seed / 8, rounded down) mod 4) + 1
  for each letter:
      do v = v x 214013 + 2531011, n + 1 times
      letter = ((v / 65536, rounded down) mod 32768) mod 26, where 0 = A ... 25 = Z

* This is the standard C library random-number formula, the same one the game uses for shots.
* The whole table can be read, so passwords.csv is the complete list for this password screen.
  xb-tools\passwords.py makes it.
* Other versions (Japan, Europe, Korea) may have different passwords. Their discs haven't been checked.


ALL 102 PASSWORDS
-----------------
* = not on any of the four cheat sites checked

SPECIAL - 3
  REZTWS    all characters can be challenged
  XKWGFZ    lowers the tournament stage
  MKJEFQ    price-reduction sale in the shop

CLUBS (put in the shop) - 14
  DLJMFZ    Big Air Club
  TOSXUJ    Big Air Club - A-class (you need the basic club first)
  JIDTQI    Big Air Club - Special class (you need the A-class club first)
  DGHFRP    Pin Hole Club
  TTIMHT    Pin Hole Club - A-class (you need the basic club first)
  RBXVEL    Pin Hole Club - Special class (you need the A-class club first)
  NIWKWP    Turbo Spin Club - A-class (you need the basic club first)
  DTIZAB    Turbo Spin Club - Special class (you need the A-class club first)
  RZTQGV    Infinity Club
  WTGFOR    Infinity Club - A-class (you need the basic club first)
  EIPCUL    Infinity Club - Special class (you need the A-class club first)
  NFSNHR    100t Hammer Club
  BVLHSI    100t Hammer Club - A-class (you need the basic club first)
  MCSRUK    100t Hammer Club - Special class (you need the A-class club first)

BALLS (put in the shop) - 6
  YFQJJI    Beginners Ball
  CRCGKR    Big Air Ball
  VZLSGP    Pin Hole Ball
  XNETOK    Turbo Spin Ball
  DJXBRG    Infinity Ball
  JAYQRK    Sidespin Ball

COURSES (put in the shop) - 8
  XSREHD    Aloha Beach Resort
  LIBTFL    Western Valley C.C.
  CRCNHZ    Bagpipe Classic
  UIWHLZ    United Forest G.C.
  OQUTNA    Day Dream G.C.
  YZLOXE    Wild Green C.C.
  ZKOGJM    Silk Road Classic
  WVRJQS    Blue Lagoon C.C.

CADDIES (put in the shop) - 7
  MZIMEL    Kayla
  WRHZNB    Simon
  UTWIVQ    Sophie
  LNNZJV    Kaz
  MYPWPA    Mochi
  XCQGWJ    Clank
  WSIKIN    Daxter

COSTUMES, CAPSULES AND EXTRAS (put in the shop) - 32
  RVMIRU    Mini-golf 2
  GJBCHY    Phoebe's costume
  YKCFEZ    Mike's costume
  ARFLCR    Mel's costume
  BBLSKQ    Lin's costume
  WXAFSJ    Capsule 01
  OEINLK    Capsule 02
  WFKVTG    Capsule 03
  FCAVDO    Capsule 04
  YYPOKK    Capsule 05
  GDQDOF    Capsule 06
  HHXKPV    Capsule 07
  UOKXPS    Capsule 08
  LMIRYD    Capsule 09
  MJLJEQ    Capsule 10
  MHNCQI    Capsule 11
  RODDHQ    Wallpaper Set 2
  PAJXLI    HSG CD/Music
  UITUGF    HSG CD/Voice
  FKDHDS    HSG Rules
  DIXWFE    Hecklets
  KVQVKQ *  Voice Changer
  MQTIMV    Landing Grid
  DPYHIU    Extra Video
  PVJEMF    Replay Cam A
  EKENCR    Replay Cam B
  ZUHHAC    Replay Cam C
  UEROOK    Extra Pose Cam
  RJIFQS    Extra Swing Cam
  LWVLCB    Menu Character Phoebe
  ZKJSIO    Menu Character Brad
  AVIQXS    Menu Character Renee

LOYALTY (raises it to full) - 32
  YEHGCK *  Phoebe
  NCHULW *  Mike
  PPSPIS *  Emma
  ZCTKEW *  Sam
  CFDDQN *  Misaki
  UGQXHF *  Brad
  LPQPOC *  Chaos
  GJUTRG *  Regis
  QXOKOL *  Maya
  HGIPAI *  Falcon
  YPREZU *  Renee
  YXLCFA *  Z
  ZROMSI *  Mel
  RNKLCE *  Allan
  ROMUZB *  Tiffany
  VYJOKX *  Kamala
  QFFREF *  Toni
  HIJMBU *  T-Bone
  QLESOF *  Lin
  QNRCVS *  Louise
  ZEDFSN *  Zeus
  BGVBES *  Hubert
  YMDYPI *  Ratchet
  TVBODN *  Jak
  HSNZKP *  Amy
  FXINDP *  Bertha
  IQKMUE *  Kayla
  LTAIWL *  Greg
  OTNAYP *  Simon
  WFSMJQ *  Sophie
  QSPFFT *  Kaz
  BRIIZN *  Mochi
~~~~

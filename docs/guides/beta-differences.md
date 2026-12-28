# Beta differences

~~~~text
HOT SHOTS GOLF FORE! - EVERY DIFFERENCE IN THE BETA
===================================================
The American Public Beta (June 9, 2004) compared with the final American disc. All the files that are on
both discs were compared byte for byte, except the movies, which were compared by samples. The beta hasn't
been played for this list, so it says what's on the disc, not how it looks in play.

Out of 1,619 shared files, 240 are different. The beta has 7 files the final game doesn't, and leaves out
4,552 files that the final game has, mostly the missing golfers, caddies and courses.

THE BEST ONES
-------------
* The Day Dream picture shows the STATUE OF LIBERTY holding her torch. The final game has a statue in a
  cap holding a golf club. The Japanese disc has the Liberty picture too.
* MINI GOLF 1 HAS HOLES 5 AND 8 SWAPPED. The beta's hole 8 is the final game's hole 5, and the beta's hole
  5 is an earlier version of the final hole 8. The beta's order is the Japanese one.
* A loading tip says your golfer can COPY OTHER GOLFERS' POSES. "All you have to do is press the Square
  button during replay." The shop's Hot Tip 4 scroll is about the same trick: move the sticks during a
  replay to "watch your character do things you've never seen". The final game has new text for both.
  The Japanese game has the same tip, which says to tilt a stick as the ball drops to pick the golfer you
  copy. The code shows it only works in the Japanese game. The beta still had the text, but not the code.
* The title logo says "Public Beta Version".
* Losing badly in VS mode LIKELY said "Fold" instead of "Skunked".
* Seven golfers have different stats, and the computer players' skill still comes from the Japanese game.

WHERE THE DIFFERENCES COME FROM
-------------------------------
We also checked the beta's files against the demo and the Japanese (v1.04 and v2.00), European and Korean
discs. The beta is partway between the Japanese game and the final American one.

* THE DEMO is almost the same as the beta. Of the files they share, only the title logo, the programs and
  the start-up settings are different. The demo doesn't have the online files.
* STILL JAPANESE IN THE BETA: 20 of its different files are exactly the ones on both Japanese discs. They
  are the ground of Mini Golf 1 (except holes 4 and 9) and Northern Fox hole 13, the Day Dream and Mini
  Golf 1 pictures, the cup and club effects, and five sets of crowd voices.
* Also Japanese: the movies, the VS levels, the computer players' skill and Sam's winning animation.
* THE NEW VERSIONS WENT TO EUROPE AND KOREA TOO. The final game's Mini Golf 1, Northern Fox 13, Aloha
  Beach 3 and 12, cup and club effects, turf effect and course pictures are identical in Europe and Korea.
  So the Mini Golf 1 hole swap is a difference between Japan and every later version.
* ONLY IN THE BETA: 24 files, which are the title logo, the programs, the online screens, the load and
  keyboard screens, and the leftover developer files.
* The other 202 files are the same in the beta and demo, but no other version has them. Most are American
  text, golfers and voices that were still being worked on.

"beta file changes.csv" shows which versions have each file.

WHAT'S MISSING
--------------
* 18 golfers. Only Phoebe, Sam, Regis, Mel, Tiffany and T-Bone are on the disc.
* 6 caddies. Only Amy, Bertha, Kayla and Greg are on the disc.
* 10 courses. Only Aloha Beach, Northern Fox, Fujizakura, Samurai and Mini Golf 1 are on the disc.
* The menus still have the names, faces and descriptions of everyone and every course.
* The American movies. The beta has the Japanese opening and both Japanese endings.
* Pictures: "New Hole Record!", the E to S rank letters on the course screen, a red X in the golfer list,
  the blue fire for a full power shot, and a wall with a column behind the course screen.
* The special pictures and models for some results screens.

ON THE BETA BUT NOT IN THE FINAL GAME
-------------------------------------
* ED02.PSS, the second Japanese ending.
* GA_13 and GA_14, two sets of crowd voices. The Japanese disc and the demo have them too.
* Three leftover files from the developers' version control (VSSVER.SCC).
* Debug messages about placing the crowd, such as "gallery plant retry!".
* An unused-looking Mini Golf picture for the main menu (top_mini2).
* Its own disc number, SCUS-97427. The final game is SCUS-97401.

GOLFER STATS
------------
Power is the distance number (230 yards x power with a standard driver). Lower control is straighter. The
other golfers are the same, and so are all the clubs and balls. The demo has the beta's numbers.

  Golfer     What changed (beta -> final)
  Allan      power 1.01 -> 1.03, impact 1.20 -> 1.15
  Toni       power shots 10 -> 8
  T-Bone     power 1.17 -> 1.16, now bad at approach shots
  Louise     power 1.15 -> 1.14, impact 0.75 -> 0.85, power shots 12 -> 10
  Hubert     power 1.11 -> 1.08, control 0.90 -> 0.95, impact 0.90 -> 1.00, spin 1.05 -> 1.00,
             curve 1.00 -> 0.90
  Ratchet    power 1.13 -> 1.15, curve 0.80 -> 0.90, power shots 12 -> 10, no longer bad in sand or at
             approach shots
  Jak        power 1.16 -> 1.17, curve 0.60 -> 0.70, power shots 14 -> 12, no longer bad at approach shots

VS MODE LEVELS
--------------
These decide how much XP a win gives. The beta's numbers match the Japanese game's, where some of these
places belong to other golfers. That's why Tiffany, a starter, is level 4 and Ratchet is only level 2.

  Golfer      Beta          Final            Golfer      Beta          Final
              Normal Hard   Normal Hard                  Normal Hard   Normal Hard
  Z             8    14        9    14       Lin           0     0        1     6
  Allan         1     6        0     5       Louise        0     5        7    10
  Tiffany       4     8        0     0       Zeus          6     9        7    10
  Kamala        7    10        6     9       Hubert        7    10        2     7
  Toni          8    11        4     8       Ratchet       2     7        9    12
  T-Bone        8    13        8    11       Jak           8    12        9    13

COMPUTER PLAYER SKILL
---------------------
A higher number is a better player. These also match the Japanese game's.

  Golfer      Beta          Final            Golfer      Beta          Final
              Normal Hard   Normal Hard                  Normal Hard   Normal Hard
  Allan         2     8        1     7       Louise        1     7       10    16
  Tiffany       6    12        0     6       Zeus          8    14        9    15
  Kamala       10    16        8    14       Hubert        9    15        4    10
  Toni         11    17        6    12       Ratchet       4    10       12    18
  T-Bone       12    19       11    17       Jak          12    18       12    19
  Lin           0     6        2     8

Two more things in the program:
* In the final game, a VS match LIKELY doesn't count for XP or rank when player 1 is computer-controlled.
  The beta doesn't check for that.
* Each computer player has one course that changes their score by 2 strokes. The beta uses a different
  list.

NOT CHANGED
-----------
Shop prices and items, club and ball stats, pars and hole handicaps, wind strength and direction, impact
timing, the swing meter, course difficulty levels and the music.

COURSES
-------
* Mini Golf 1: holes 5 and 8 are swapped, and the ground of every other hole is a little different. The
  final game adds ball washers and benches to some holes, and takes a light away from hole 2 and a rock
  and stone lantern from hole 6.
* Mini Golf 2 isn't on the disc, but its picture shows fewer brick walls and a taller tower.
* Northern Fox hole 13: the shape of the ground changed.
* Aloha Beach hole 12: the tree and plant list is about a quarter shorter in the final game.
* Aloha Beach hole 3: one animal or moving object was changed.
* Fujizakura and Samurai are the same as in the final game.

GOLFERS AND CADDIES
-------------------
* Bertha's model file is about twice as big in the beta. Her pictures are the same, so she LIKELY looks
  the same. Five of her animations changed.
* Regis's model has small changes.
* Menu, winning or results animations changed for Phoebe, Sam, Regis and Tiffany.
* Some voice files were changed or re-cut: Phoebe, Regis, Mel, Tiffany, T-Bone, Amy, Bertha, Kayla, Greg
  and three crowd files. For Sam and many others, only the voice settings changed. We haven't listened to
  them.

EFFECTS
-------
* The special effect when the ball goes in the cup is pink in the beta, and red and yellow in the final
  game.
* The fire around the club was redrawn, and so were the light ring, the flash and the turf effect.
* "Clap", "Oh..." and "Oh my..." were redrawn.

WORDS IN PICTURES
-----------------
  Beta                                       Final game
  Fold                                       Skunked
  Easy Victory!                              Easy Win
  Complete Win!                              Complete Win
  Rank-up Test                               Stage Trial
  Progress to next rank-up test              Next Stage Trial
  Rank-up Prerequisites                      Requirements (course screen), Prerequisites (scorecard)
  Pass with score / pts or better!           Finish with a score of / pts or better.
  Chip-ins (Birdie or better)!               Chip-in Birdies.
  Amateur / Pro / All-Star Status            Challenger / Expert / Hall of Famer
  Seed Pro                                   Seeded Pro
  Wonderland C.C.                            Day Dream G.C.
  Match Play (online)                        Rival Mode
  All Skills (online)                        Open
  HSG Sub-rank 1 ... HSG Man (login screen)  Skill 3, Skill 2 or Skill 1
  New Record!                                New Course Record!
  Long Chipin                                Longest Chip-in
  Exit?                                      Quit?
  Retire                                     Quit
  Bogie                                      Bogey
  Nice In                                    Nice Putt
  Score Chart / Ranking Chart                Scorecard / Leaderboard
  Albatross (rankings)                       D.Eagle
  Current Ranking / Weekly Ranking           Current Rankings / Weekly Rankings
  HSG F! Ranking Best 100                    HSGF! Rankings Top 100
  Item chance                                Item Chance
  P1 / P2 (minigolf tabs)                    M1 / M2
  Pinhole                                    Pin Hole
  Start: Back to title                       Circle: Back to title
  Square Button: Select characters           removed from the keyboard screen

Also changed:
* The certificate you get for moving up was white, and is now brown. Both say "Congratulations! be
  promoted".
* HSG ranks are now colored: yellow for Sub-ranks, blue for Ranks and red for the top titles.
* The course screen lost its picture frames, and the big lobby numbers went from pink to green.
* Many labels were redrawn in a slightly different size or font, including most of Training Mode and
  "Super Shot!", "Good Shot!" and the other shot messages.

LOADING TIPS
------------
35 tips were changed. Besides the new names above and small grammar fixes:
* Copying poses: replaced with a tip about outfit colors and extra power shots from loyalty.
* Reducing power with Circle or adding a little with Triangle: the beta had this tip twice. One copy
  became "To unlock the advanced Mini-golf course, you must master Mini-golf 1 with a high score."
* High shots: the beta says down for power and UP at impact. The final game says down for both, and adds
  that you need max power.
* The match tip about points deciding a tied hole calls it "Sudden Death". The final game says "Points
  Match".
* Online rankings: the beta says you need "an even or lower" score. The final game says "score high".
* "Attachment level" became "Loyalty Level", and "course capture level" became "experience level".
* "Falling Point Grid" became "Landing Grid", and "Falling Point Curser" became "Landing Point Cursor".

EVERY CHANGE IN THE MENU TEXT
-----------------------------
B = beta, F = final game. A slash marks the end of one line of text on the disc. A missing B or F means
that the other version doesn't have the line.

B: Play either short course or mini-golf.
F: In the Mini Game mode, you can play either a par 3 / course or Mini-golf.

B: View round results, character familiarity,
F: View round results, character loyalty,

F: Back to the title screen.

B: Satisfies a variety and needs regardless of skill.
F: Satisfies a variety of needs regardless of skill.

B: The resilience club material gives it great distance.
F: The resilient club material gives it great distance.

B: Easy handling, Great for beginners.
F: Easy handling, great for beginners.

B: Light and easy hit makes for less missed shots.
F: Light and easy impact makes for fewer missed shots.

B: Use for 2 on Par 5.
F: Use to get on the green in 2 strokes on Par 5 holes.

B: Top-ranked course in a thick forrest. / "Forest of Trechery" is also known for its difficulty.
F: Top-ranked course in a thick forest. "Forest of / Treachery" is also known for its difficulty.

B: Built on the intricate topography of a small island.
F: Built on an intricate topography of a small island.

B: Top-notch course at the foot of Mt. Fuji / Stage for the 22nd Fuji Sankei Ladie's Classic.
F: Top-notch course at the foot of Mt. Fuji. / Stage for the 22nd Fujisankei Ladies Classic.

B: Stage for the 31st Fuji Sankei Classic. / Par 3 course on the cliffs of the Japan Sea. Don't / take
   it lightly just because it's a short course.
F: Stage for the 31st Fujisankei Classic. / Par 3 course on the Sea of Japan cliffs. Don't take / it
   lightly just because it's a short course.

B: 7 year old caddy who loves to help out as a caddy. / She will give you a sweet and honest advice.
F: 7-year old who loves to help out as a caddie. / She will give you sweet and honest advice.

B: Gentlman manners bring maturity. / 27-year old retuning caddy from Hot Shots 3.
F: Gentleman manners bring maturity. / 27-year old returning caddie from Hot Shots 3.

B: A 2-year old Boston Terrier caddy.
F: A 2-year old Boston Terrier caddie.

B: Clank description / Professional Side-kick and fur meister. / Loves jokes,
F: The perfect robot side-kick for golfers looking to / get a technological edge over the competition! /
   Professional side-kick and fur meister. / Loves jokes, animals, and hair conditioner.

B: Add Reggie's costume to your selection. / Reggie's favorite silk PJ's and doggie slippers.
F: Besides golfing, his passion lies in wrestling. / Add Regis' costume to your selection. / Regis'
   favorite silk PJs and doggie slippers.

B: This chic is ready to take over the world.
F: This chick is ready to take over the world.

B: Add Rene's costume to your selection.
F: Add Renee's costume to your selection.

B: Toni loves to lounge on the weekends in his jumsuit.
F: Toni loves to lounge on the weekends in his jumpsuit.

B: He loves his pin striped suits.
F: He loves his pin-striped suits.

B: The theme of the costume play is Chinese Pants-Look.
F: The theme of this costume is Chinese attire.

B: Additional Wallpaper Sets 6-15.
F: Additional wallpapers 6-15.

B: Additional Wallpaper Sets 16 - 28.
F: Additional wallpapers 16-28.

B: Use special rules, such as,"+2 each time the ball / falls in the sand trap", can be applied. / Press
   L2 / R2 to change jeers. / When emitting a jeer, move the analog stick up / and down to adjust tone
   of voice.
F: Special rules such as, "Sand Trap +2" can be applied / in Multi-Play. / Press the L2 button or R2
   button to change to jeers. / When emitting a jeer, move the right or left analog / stick up and down
   to adjust the tone of voice.

B: Occasionally seen at Wonderland C.C.
F: Occasionally seen at Day Dream G.C.

B: Frequent use of a character or caddy will strengthen
F: Frequent use of a character or caddie will strengthen

B: Press down button during power and at impact. / If pressed together, the ball shall rise upwards. /
   Strike the  pin with a super back-spin. / A blue flame will emerge and continue towards the pin. /
   Shift left and right stick during replay and watch / your character do things you've never seen.
F: Press up when setting power and down at impact. / If timed correctly, the ball shall rise upwards. /
   Strike the pin with super backspin. A blue flame / will appear and the ball will home towards the
   pin. / When using Super Back/Top Spin, press hard on the / C   button during impact to get even more
   spin.

B: Clear Normal Mode with an Easy or Perfect Win. / There are no players available in this region at
   this time.
F: Clear Normal Mode with an Easy or Complete Win. / There are no players available in this region at /
   this time.

B: Beat this guy and you'll be the talk of town.
F: Beat this guy and you'll be the talk of the town.

F: Keep your head up when he's at the tee.

B: She is intelljgent on and off the golf course. / Tiffany's strength is her solid impact shots.
F: She is intelligent on and off the golf course.

B: Winning in Advanced Mode gives you the right to / play in costumes.
F: Winning in Hard Mode gives you the right to play in / costumes.

B: Cheerful energetic girl.  Perfect for beginners.
F: A cheerful, energetic girl. Perfect for beginners.

B: Appropriate text for the respective character / descriptions.
F: Not just a fun character to play, / but he is also a master of spins and curve balls.

B: A true power-hitter with little control. / Has a hard time prodcing spins.
F: A true power-hitter with exceptional control. / Has a hard time producing spins.

B: Great control, but bad in sand traps.
F: Good with control and spin shots. / His favorite club is an omni-wrench. / Total destruction is par
   for the course.

B: Choose your caddy using
F: Choose your caddie using / Select the costume color using

B: Betting applied.   Multiple selections allowed.
F: Betting applied. Multiple selections allowed.

B: in MEMORY CARD slot 1. Continue without saving?
F: 2) found in / MEMORY CARD slot 1. Retry?

B: No memory card (PS2) inserted in MEMORY CARD slot 1. / Continue without saving? / Memory card (PS2)
   is unformatted. / Format memory card (PS2)?
F: Checking data... Do not remove memory card (8MB) / 2) inserted in / MEMORY CARD slot 1. Continue
   without saving? / Memory card (8MB) (for PlayStation / unformatted. Do you want to format it?

B: Refresh play data?
F: Overwrite current play data?

B: Tournament ranking.
F: Tourney Stage.

B: Rate of success for achieving perfect impact on a shot.
F: Success rate for achieving perfect impact on a shot.

B: Score for Wonderland C.C.
F: Score for Day Dream G.C.

B: Putt Success Rate at Wonderland C.C.
F: Putt Success Rate at Day Dream G.C.

B: Available club limited to 1W, 3W, 7I, PW, PT
F: Available clubs limited to 1W, 3W, 7I, PW, and PT.

B: You can take a Rank-up test.
F: You can take a Stage Trial.

F: Choose either a par 3 course or Mini-golf.

B: Connecting to game server through the Internet.
F: Connect to the game server through the Internet.

B: Please choose to retry, or disconnect.
F: Please choose to retry or disconnect.

B: Play data may be lost. OK? / No network adaptor detected.
F: Return to title screen without saving? / No network adaptor (Ethernet/modem) (for PlayStation / 2)
   detected.

B: Your Network Configuration file is from another PS2.
F: Your Network Configuration file is from another PlayStation / 2 console and cannot be used.

B: Authenticating DNAS data... Please wait.
F: Authenticating DNAS data... Please wait. DNAS logotype is a trademark of Sony Computer Entertainment
   Inc.

B: Autosaving user name and password...
F: Auto saving user name and password... Please do not remove the memory card (PS2), the controller, or
   turn off/reset the console.

B: Failed to Autosave. / Failed to connect to internet. (%s)(%d)
F: Failed to Autosave. Memory card (PS2) may have been removed. / Failed to connect to internet.(%d)
   (%s)

F: Localization Error (%d,%d)

B: Disconnecting... Please wait.
F: Network error. Disconnecting... Please wait.

B: Uninitialized. / Initialized. / Processing installation authentication. / Processing data exchange. /
   Normal termination. / Data transfer complete. / Obtaining Unique ID. / Recording data. / Processing
   network interface startup authentication.
F: Disconnecting from the Internet...

F: System Message

B: Eliminate this Replay data?
F: Delete this Video data?

B: 2) inserted in MEMORY CARD slot 1. To save your game data, insert a memory card (PS2) with at least
   801KB of free space. Continue without saving?
F: 2) inserted in MEMORY CARD slot 1. At least 801KB is required to save your game data. Continue
   without saving?

B: Switch game music
F: Switch in-game music

B: select turn the / gallery display / Change to guide
F: turn the gallery / display ON/OFF / during tournaments. / Change the guide

B: A password is different.
F: Data to a memory / The password entered is incorrect.

B: The rank was downed.
F: The Tourney Stage was downed.

F: You can now use %s as your character. / You can now use %s in special outfit.

TEXT IN THE OTHER PROGRAM FILES
-------------------------------
B: Your status has been submit to the rankings.
F: Your status has been submitted to the rankings database.

B: Error (%d-%d)
F: Failed to connect to the Rankings server. (%d-%d)

B: Game continuation is impossible
F: Your game is over.

B: Game finished.  Return to Lobby.
F: Game finished.  Returning to lobby.

B: You can play ... from the next game.
F: You can now play as ...

B: You can use the Advanced Mode
F: You can now use Advanced Mode

B: You can play against the ...
F: You can now play against ...

B: KYOUKO
F: Erika   (a leftover shop name, replaced in the shop by the Pinch-hit Coupon)

Only in the final game: "Left the game.", "Skill %d" and "Game Over!"

NOT KNOWN
---------
* The program files are different, and only the numbers and text above were compared. There may be other
  changes in how the game plays.
* What each changed voice line says, and whether the pose copying works.
* Whether the statue on the Day Dream course itself changed. Only the picture was checked.

EVERY changed file is listed in "beta file changes.csv". If you've played the beta, please post what you
noticed in #hsgf-archive.
~~~~

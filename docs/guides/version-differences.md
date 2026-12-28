# Version differences

~~~~text
HOT SHOTS GOLF FORE! - WHAT CHANGED BETWEEN VERSIONS
====================================================
A comparison of seven discs: their file lists, text, samples of the files, and earlier work on the game's
code. Most of it hasn't been checked in play. Release dates are in timeline.txt.

THE SHORT VERSION
-----------------
* Japan came first, as Minna no Golf 4. It has no online play, but has a National Tournament that no other
  version has.
* North America got its own golfers and caddies, online play, and Ratchet, Clank, Jak and Daxter.
* Europe is the American game with mostly the Japanese golfers and caddies, in five languages. It runs at
  50 Hz, which makes impacts easier to time.
* Korea is the European game without online play, and it runs at 60 Hz.
* The American beta and demo have 6 golfers and 5 courses.
* All the full versions have the same 15 courses (counting the two minigolf ones) and 24 golfer places.

AT A GLANCE
-----------
                       Japan        North America   Europe           Korea
Name                   Minna no     Hot Shots       Everybody's      Everybody's
                       Golf 4       Golf Fore!      Golf             Golf 4
Disc number            SCPS-15059   SCUS-97401      SCES-52582       SCKA-20057
Online play            no           yes             yes              no
Speed                  60 Hz        60 Hz           50 Hz            60 Hz
Menu languages         1            1               5                1
Ratchet and Jak        no           yes             yes              yes
National Tournament    yes          no              no               no
Unlock-all name        yes          yes (AFGSHA)    removed          removed

The Japanese unlock-all name is written in full-width A and hiragana: A ru go n mi A. It was found in the
code and hasn't been tried in play. See "discoveries.txt", section 1.

GOLFERS
-------
Japan          Aya, Kazuma, Purin, Musashi, Sakura, Garuda, Bronson, Doggie, Marion, Falcon, Nina, Z,
               Suzuki, Hitomi, Sylvia, Leila, Cougar, Vader, Nanako, Gonzou, Shark, Gloria, Rin, Rose
North America  Phoebe, Mike, Emma, Sam, Misaki, Brad, Chaos, Regis, Maya, Falcon, Renee, Z, Mel, Allan,
               Tiffany, Kamala, Toni, T-Bone, Lin, Louise, Zeus, Hubert, Ratchet, Jak
Europe and     Aya, Kazuma, Prin, Musashi, Sakura, Garuda, Chaos, Doggy, Marion, Falcon, Nina, Z, Suzuki,
Korea          Jak, Ratchet, Layla, Cougar, Vader, Billie, Gonzo, Shark, Gloria, Lin, Rose

* Europe took out Hitomi and Sylvia to make room for Jak and Ratchet.
* Europe renamed some of the Japanese golfers: Bronson is Chaos, Leila is Layla, Nanako is Billie, Gonzou
  is Gonzo and Rin is Lin. The models are the same.
* Five American golfers use exactly the same main model as a Japanese one: Sam (Musashi), Misaki (Sakura),
  Chaos (Bronson), Falcon and Z.
* The Japanese names here are the ones used in our English patch.

CADDIES
-------
Japan          Mari, Aimi, Yumippe, Sean, Ozzie, Sandy, Gantetsu, Butch, Obaa, Pipo Monkey
North America  Amy, Bertha, Kayla, Greg, Simon, Sophie, Kaz, Mochi, Clank, Daxter
Europe and     Mari, Aimi, Yumi, Sean, Simon, Sandy, Arthur, Daxter, Clank, Pipo Monkey
Korea

* Europe took out Butch the dog and Obaa to make room for Daxter and Clank.
* Three American caddies use the same model as a Japanese one: Greg (Sean), Simon (Ozzie) and Kaz
  (Gantetsu).

STATS
-----
* The first 12 golfer places (Phoebe to Z, or Aya to Z) have exactly the same stats in every version.
* The other 12 are different. The American beta and demo also have different stats for seven of them.

COURSES
-------
* MINI GOLF 1 is different in Japan. Holes 5 and 8 are in each other's places, and the ground of every hole
  is a little different. North America, Europe and Korea share the newer version.
* The ground of Northern Fox hole 13 is also different in Japan.
* Japan's Day Dream picture has the Statue of Liberty. The other versions have a statue in a cap holding a
  golf club.
* Only the files that differ in the beta were checked this way, so there may be more.

ENDING CREDITS
--------------
* North America and Japan each have their own credits. Europe and Korea share one set, in English.
* Japan has two ending movies with the same names. The other versions have one.
* The voice actors are different in North America, Europe and Japan. See "credits.txt" in 15-history.

TIMING: EUROPE IS EASIER
------------------------
* The European game runs at 50 frames a second instead of 60. The swing meter was adjusted to take about
  the same time, but the impact windows weren't.
* So every impact window lasts 20% longer in Europe. An exact impact is 20 ms instead of 16.7 ms.
* The catch: power moves in bigger steps, 2.17% instead of 1.79% on a full meter.

MUSIC, VOICES AND MOVIES
------------------------
* The course music is the same in every version.
* Europe has its own voice files for the golfers it shares with Japan. Korea uses Europe's voice files.
* The opening and ending movies are different files in Japan, North America, Europe and Korea.
* Japan has two ending movies. The others have one.

THE TWO JAPANESE DISCS
----------------------
* v1.04 (November 2003) and v2.00 (May 2004) match in every file we sampled. The program files differ, but
  what was changed isn't known.
* v1.04 has two extra movies, PV01 (4:15) and PV02 (4:36). Both are promotional videos for Minna no Golf
  Online. They show its lobbies, chat and tournaments, and the equipment and fees needed to play.

THE AMERICAN BETA AND DEMO (JUNE 2004)
--------------------------------------
The beta was made on June 9 and the demo on June 17, about a month before the final disc. They match in
almost every file. The big difference is that the beta has the online files and the movies.

What's on both discs:
  Golfers  Phoebe, Sam, Regis, Mel, Tiffany and T-Bone
  Caddies  Amy, Bertha, Kayla and Greg
  Courses  Aloha Beach, Northern Fox, Fujizakura, Samurai and Mini Golf 1

The full list is in "beta differences.txt". What was still unfinished:
* Day Dream was still called Wonderland, its Japanese name.
* The beta still had the Japanese opening and ending movies.
* Clank's shop description just says "Clank description".
* One golfer's description, LIKELY Brad's, is a note to the writers: "Appropriate text for the respective
  character descriptions."
* Lots of typos, such as "Top-ranked course in a thick forrest", "Forest of Trechery", "jumsuit",
  "Gentlman" and "This chic is ready to take over the world".
* Regis is called Reggie in the shop, and Renee is called Rene.

Text that changed before release:
  Beta                           Final game
  caddy                          caddie
  Rank-up test                   Stage Trial
  Tournament ranking             Tourney Stage
  Advanced Mode (VS)             Hard Mode
  Perfect Win                    Complete Win
  character familiarity          character loyalty

One line never got removed. The final game's text still includes "In current debug version, press Start to
increase money". We don't know if it can ever appear.

NOT KNOWN YET
-------------
* What changed in the program of Japan's v2.00.
* Whether the European game swings with Circle instead of Cross. The code suggests it.

If you own the European, Korean or Japanese version, a screenshot or a quick test would help. Please post
it in #hsgf-archive.
~~~~

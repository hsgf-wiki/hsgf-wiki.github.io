# Version differences

<p class="source-title">HOT SHOTS GOLF FORE! - WHAT CHANGED BETWEEN VERSIONS</p>

<p>A comparison of seven discs: their file lists, text, samples of the files, and earlier work on the game's code. Most of it hasn't been checked in play. Release dates are in <a href="../../history/timeline/">timeline.txt</a>.</p>

## THE SHORT VERSION

<ul>
<li>Japan came first, as Minna no Golf 4. It has no online play, but has a National Tournament that no other version has.
</li>
<li>North America got its own golfers and caddies, online play, and Ratchet, Clank, Jak and Daxter.
</li>
<li>Europe is the American game with mostly the Japanese golfers and caddies, in five languages. It runs at 50 Hz, which makes impacts easier to time.
</li>
<li>Korea is the European game without online play, and it runs at 60 Hz.
</li>
<li>The American beta and demo have 6 golfers and 5 courses.
</li>
<li>All the full versions have the same 15 courses (counting the two minigolf ones) and 24 golfer places.
</li></ul>

## AT A GLANCE

<table>
<tr><th></th><th>Japan</th><th>North America</th><th>Europe</th><th>Korea</th></tr>
<tr><td>Name</td><td>Minna no</td><td>Hot Shots</td><td>Everybody's</td><td>Everybody's</td></tr>
<tr><td></td><td>Golf 4</td><td>Golf Fore!</td><td>Golf</td><td>Golf 4</td></tr>
<tr><td>Disc number</td><td>SCPS-15059</td><td>SCUS-97401</td><td>SCES-52582</td><td>SCKA-20057</td></tr>
<tr><td>Online play</td><td>no</td><td>yes</td><td>yes</td><td>no</td></tr>
<tr><td>Speed</td><td>60 Hz</td><td>60 Hz</td><td>50 Hz</td><td>60 Hz</td></tr>
<tr><td>Menu languages</td><td>1</td><td>1</td><td>5</td><td>1</td></tr>
<tr><td>Ratchet and Jak</td><td>no</td><td>yes</td><td>yes</td><td>yes</td></tr>
<tr><td>National Tournament</td><td>yes</td><td>no</td><td>no</td><td>no</td></tr>
<tr><td>Unlock-all name</td><td>yes</td><td>yes (AFGSHA)</td><td>removed</td><td>removed</td></tr>
</table>

<p>The Japanese unlock-all name is written in full-width A and hiragana: A ru go n mi A. It was found in the code and hasn't been tried in play. See "<a href="../../guides/discoveries/">discoveries.txt</a>", section 1.</p>

## GOLFERS

<table>
<tr><td>Japan</td><td>Aya, Kazuma, Purin, Musashi, Sakura, Garuda, Bronson, Doggie, Marion, Falcon, Nina, Z, Suzuki, Hitomi, Sylvia, Leila, Cougar, Vader, Nanako, Gonzou, Shark, Gloria, Rin, Rose</td></tr>
</table>
<p class="line">North America Phoebe, Mike, Emma, Sam, Misaki, Brad, Chaos, Regis, Maya, Falcon, Renee, Z, Mel, Allan,</p>
<table>
<tr><td></td><td>Tiffany, Kamala, Toni, T-Bone, Lin, Louise, Zeus, Hubert, Ratchet, Jak</td></tr>
<tr><td>Europe and</td><td>Aya, Kazuma, Prin, Musashi, Sakura, Garuda, Chaos, Doggy, Marion, Falcon, Nina, Z, Suzuki,</td></tr>
<tr><td>Korea</td><td>Jak, Ratchet, Layla, Cougar, Vader, Billie, Gonzo, Shark, Gloria, Lin, Rose</td></tr>
</table>

<ul>
<li>Europe took out Hitomi and Sylvia to make room for Jak and Ratchet.
</li>
<li>Europe renamed some of the Japanese golfers: Bronson is Chaos, Leila is Layla, Nanako is Billie, Gonzou is Gonzo and Rin is Lin. The models are the same.
</li>
<li>Five American golfers use exactly the same main model as a Japanese one: Sam (Musashi), Misaki (Sakura), Chaos (Bronson), Falcon and Z.
</li>
<li>The Japanese names here are the ones used in our English patch.
</li></ul>

## CADDIES

<table>
<tr><td>Japan</td><td>Mari, Aimi, Yumippe, Sean, Ozzie, Sandy, Gantetsu, Butch, Obaa, Pipo Monkey</td></tr>
<tr><td>North America</td><td>Amy, Bertha, Kayla, Greg, Simon, Sophie, Kaz, Mochi, Clank, Daxter</td></tr>
<tr><td>Europe and</td><td>Mari, Aimi, Yumi, Sean, Simon, Sandy, Arthur, Daxter, Clank, Pipo Monkey</td></tr>
</table>
<p>Korea</p>

<ul>
<li>Europe took out Butch the dog and Obaa to make room for Daxter and Clank.
</li>
<li>Three American caddies use the same model as a Japanese one: Greg (Sean), Simon (Ozzie) and Kaz (Gantetsu).
</li></ul>

## STATS

<ul>
<li>The first 12 golfer places (Phoebe to Z, or Aya to Z) have exactly the same stats in every version.
</li>
<li>The other 12 are different. The American beta and demo also have different stats for seven of them.
</li></ul>

## COURSES

<ul>
<li>MINI GOLF 1 is different in Japan. Holes 5 and 8 are in each other's places, and the ground of every hole is a little different. North America, Europe and Korea share the newer version.
</li>
<li>The ground of Northern Fox hole 13 is also different in Japan.
</li>
<li>Japan's Day Dream picture has the Statue of Liberty. The other versions have a statue in a cap holding a golf club.
</li>
<li>Only the files that differ in the beta were checked this way, so there may be more.
</li></ul>

## ENDING CREDITS

<ul>
<li>North America and Japan each have their own credits. Europe and Korea share one set, in English.
</li>
<li>Japan has two ending movies with the same names. The other versions have one.
</li>
<li>The voice actors are different in North America, Europe and Japan. See "<a href="../../history/credits/">credits.txt</a>" in 15-history.
</li></ul>

## TIMING: EUROPE IS EASIER

<ul>
<li>The European game runs at 50 frames a second instead of 60. The swing meter was adjusted to take about the same time, but the impact windows weren't.
</li>
<li>So every impact window lasts 20% longer in Europe. An exact impact is 20 ms instead of 16.7 ms.
</li>
<li>The catch: power moves in bigger steps, 2.17% instead of 1.79% on a full meter.
</li></ul>

## MUSIC, VOICES AND MOVIES

<ul>
<li>The course music is the same in every version.
</li>
<li>Europe has its own voice files for the golfers it shares with Japan. Korea uses Europe's voice files.
</li>
<li>The opening and ending movies are different files in Japan, North America, Europe and Korea.
</li>
<li>Japan has two ending movies. The others have one.
</li></ul>

## THE TWO JAPANESE DISCS

<ul>
<li>v1.04 (November 2003) and v2.00 (May 2004) match in every file we sampled. The program files differ, but what was changed isn't known.
</li>
<li>v1.04 has two extra movies, PV01 (4:15) and PV02 (4:36). Both are promotional videos for Minna no Golf Online. They show its lobbies, chat and tournaments, and the equipment and fees needed to play.
</li></ul>

## THE AMERICAN BETA AND DEMO (JUNE 2004)

<p>The beta was made on June 9 and the demo on June 17, about a month before the final disc. They match in almost every file. The big difference is that the beta has the online files and the movies.</p>

<p class="line">What's on both discs:</p>
<table>
<tr><th>Golfers</th><th>Phoebe, Sam, Regis, Mel, Tiffany and T-Bone</th></tr>
<tr><td>Caddies</td><td>Amy, Bertha, Kayla and Greg</td></tr>
<tr><td>Courses</td><td>Aloha Beach, Northern Fox, Fujizakura, Samurai and Mini Golf 1</td></tr>
</table>

<p>The full list is in "<a href="../../guides/beta-differences/">beta differences.txt</a>". What was still unfinished:</p>
<ul>
<li>Day Dream was still called Wonderland, its Japanese name.
</li>
<li>The beta still had the Japanese opening and ending movies.
</li>
<li>Clank's shop description just says "Clank description".
</li>
<li>One golfer's description, LIKELY Brad's, is a note to the writers: "Appropriate text for the respective character descriptions."
</li>
<li>Lots of typos, such as "Top-ranked course in a thick forrest", "Forest of Trechery", "jumsuit", "Gentlman" and "This chic is ready to take over the world".
</li>
<li>Regis is called Reggie in the shop, and Renee is called Rene.
</li></ul>

<p class="line">Text that changed before release:</p>
<table>
<tr><th>Beta</th><th>Final game</th></tr>
<tr><td>caddy</td><td>caddie</td></tr>
<tr><td>Rank-up test</td><td>Stage Trial</td></tr>
<tr><td>Tournament ranking</td><td>Tourney Stage</td></tr>
<tr><td>Advanced Mode (VS)</td><td>Hard Mode</td></tr>
<tr><td>Perfect Win</td><td>Complete Win</td></tr>
<tr><td>character familiarity</td><td>character loyalty</td></tr>
</table>

<p>One line never got removed. The final game's text still includes "In current debug version, press Start to increase money". We don't know if it can ever appear.</p>

## NOT KNOWN YET

<ul>
<li>What changed in the program of Japan's v2.00.
</li>
<li>Whether the European game swings with Circle instead of Cross. The code suggests it.
</li></ul>

<p>If you own the European, Korean or Japanese version, a screenshot or a quick test would help. Please post it in #hsgf-archive.</p>

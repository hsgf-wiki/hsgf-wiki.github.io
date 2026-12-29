# Passwords

<p class="source-title">PASSWORDS - Hot Shots Golf Fore! (North American version)</p>

## Quick Answer

<ul>
<li>Enter these under Options &gt; Password. All 102 passwords are listed at the end, and in <a href="../../guides/passwords/#all-102-passwords">passwords.csv</a>.
</li>
<li>32 LOYALTY passwords raise a golfer or caddie to full loyalty. A player has thoroughly verified them in the game.
</li>
<li>67 SHOP passwords put an item on sale. Going by the game's message ("was displayed in the store"), you still have to buy it.
</li>
<li>3 SPECIAL passwords: REZTWS opens every opponent in VS Mode, XKWGFZ lowers your tournament stage, and MKJEFQ starts a price-reduction sale in the shop.
</li>
<li>Nobody has reported testing those other 70 for this archive. If you test one, please post the result in #hsgf-archive.
</li></ul>

<p>"Since conditions are not fulfilled, a password is not received." means the password is correct, but you can't use it yet. From the code:</p>
<ul>
<li>A club's A-class password needs the basic club first. Its Special-class password needs the A-class one first.
</li>
<li>Loyalty passwords check something about the character first, probably that you've unlocked them.
</li></ul>

## The Loyalty Passwords

<p>There's one for each of the 24 golfers, and one for each caddie except Clank and Daxter. The game's message is "The love to &lt;name&gt; becomes deep."</p>
<ul>
<li>The code keeps raising that character's loyalty until it reaches level 2. The game calls 5 uses level 1 and 10 uses level 2, so this is full loyalty.
</li>
<li>WHY NOT CLANK OR DAXTER? A new game sets both to 10 uses, the number needed for full loyalty. LIKELY they don't have passwords because they'd have nothing to gain. See <a href="../../guides/save-file-format/">save file format.txt</a>.
</li></ul>

<p>ARE THEY A NEW FIND? As far as we can tell, these 32 North American passwords weren't documented before.</p>
<ul>
<li>NOT LISTED ON the four cheat sites first checked (GameRevolution, Cheat Code Central, SuperCheats and GamesRadar), four more pages read on 2026-11-29 (AbsolutCheats, innerfasr, uw.netlify.app and xneo.jp) or Chapter Cheats' password page.
</li>
<li>SEARCHES for three of the codes on Neoseeker (including its forums), GameFAQs and GameHacking's forum found nothing.
</li>
<li>COULDN'T BE CHECKED: Neoseeker's page, GameFAQs' cheats page and Japanese password list (all blocked), and the Cutting Room Floor wiki's page about this game (tcrf.net). They may be listed there or somewhere else.
</li></ul>

<p>LOYALTY PASSWORDS THEMSELVES AREN'T NEW. Japanese sites, including uw.netlify.app, xneo.jp and kakusi.jp, list them for the Japanese version, Minna no Golf 4.</p>
<ul>
<li>kakusi.jp has 34: 24 golfers and 10 caddies.
</li>
<li>They're in hiragana and are different from the codes here. For example, the one for Aya (Phoebe's likely counterpart) is "fu-ra-wa-mo-se-shi".
</li></ul>

## How This Was Checked

<p class="line">GameRevolution's list has 70 codes. The formula below gives 67 of them exactly. The other three look like typing mistakes on that page:</p>
<table>
<tr><td>it says BLVLHSI</td><td>the game has BVLHSI</td><td>100t Hammer Club, A-class</td></tr>
<tr><td>it says MSCRUK</td><td>the game has MCSRUK</td><td>100t Hammer Club, Special class</td></tr>
<tr><td>it says JVQVKQ</td><td>the game has KVQVKQ</td><td>Voice Changer</td></tr>
</table>
<ul>
<li>Other sites also list BVLHSI (Cheat Code Central, SuperCheats) and MCSRUK (SuperCheats). KVQVKQ wasn't on any of the sites checked.
</li>
<li>GameRevolution calls two costumes "Suzuki" and "Nanako". In the game's own item list, they're Mel's and Lin's.
</li></ul>

## Where the Passwords Come From

<p class="art">Technical</p>

<p>The passwords aren't stored as text. OFFMN.BIN (a program file) has a seed number, reward type and reward value for each one. When you enter a password, the game builds all the correct ones and compares them with yours.</p>

<p class="line">Each password is six letters, built from its seed like this (all in 32-bit whole numbers):</p>
<p class="line" style="margin-left:1em">v = seed</p>
<p class="line" style="margin-left:1em">n = ((seed / 8, rounded down) mod 4) + 1</p>
<p class="line" style="margin-left:1em">for each letter:</p>
<p class="line" style="margin-left:3em">do v = v x 214013 + 2531011, n + 1 times</p>
<p class="line" style="margin-left:3em">letter = ((v / 65536, rounded down) mod 32768) mod 26, where 0 = A ... 25 = Z</p>

<ul>
<li>This is the standard C library random-number formula, the same one the game uses for shots.
</li>
<li>The whole table can be read, so <a href="../../guides/passwords/#all-102-passwords">passwords.csv</a> is the complete list for this password screen. xb-tools\passwords.py makes it.
</li>
<li>Other versions (Japan, Europe, Korea) may have different passwords. Their discs haven't been checked.
</li></ul>

## All 102 Passwords

A **for sale** password puts the item in the shop, and you still have to buy it. A **full loyalty** password raises that golfer or caddie to full loyalty.

[Download as CSV](../downloads/passwords.csv)

<div class="data" markdown>

| password | kind | what you get | condition | found on the 4 cheat sites checked | seed in the game |
| --- | --- | --- | --- | --- | --- |
| RVMIRU | for sale: course | Mini-golf 2, the advanced mini-golf course |  | yes | 0x7D1E |
| GJBCHY | for sale: costume | Phoebe's Hawaiian print outfit |  | yes | 0x12FE |
| YKCFEZ | for sale: costume | Mike's snowboarding outfit |  | yes | 0x0CD6 |
| ARFLCR | for sale: costume | Mel's costume |  | yes | 0x086F |
| BBLSKQ | for sale: costume | Lin's Chinese outfit |  | yes | 0x3B1D |
| WXAFSJ | for sale: capsule | Capsule 01: a wild bird with red wings, seen at Blue Lagoon |  | yes | 0x113D |
| OEINLK | for sale: capsule | Capsule 02: grass that moves like an animal, seen at Western Valley |  | yes | 0x1E88 |
| WFKVTG | for sale: capsule | Capsule 03: the world's largest freshwater fish, seen at Wild Green |  | yes | 0x5895 |
| FCAVDO | for sale: capsule | Capsule 04: a pirate ship that shows up in bad weather |  | yes | 0x3A78 |
| YYPOKK | for sale: capsule | Capsule 05: a panda, seen at Silk Road |  | yes | 0x684B |
| GDQDOF | for sale: capsule | Capsule 06: a funny animal with a huge body and a big mouth |  | yes | 0x0718 |
| HHXKPV | for sale: capsule | Capsule 07: a super-human riding a cloud, seen at Silk Road |  | yes | 0x6ABA |
| UOKXPS | for sale: capsule | Capsule 08: a supersonic delta-winged airplane, seen at United Forest |  | yes | 0x449D |
| LMIRYD | for sale: capsule | Capsule 09: a tropical flying toy, seen at Aloha Beach |  | yes | 0x4F7C |
| MJLJEQ | for sale: capsule | Capsule 10: a space train on rails of light, seen at Day Dream |  | yes | 0x0425 |
| MHNCQI | for sale: capsule | Capsule 11: a cluster of balloons |  | yes | 0x24FA |
| RODDHQ | for sale: extra | Wallpaper Set 2: wallpapers 16 to 28 |  | yes | 0x6B14 |
| PAJXLI | for sale: extra | HSG CD/Music: listen to the music in Options |  | yes | 0x6FC9 |
| UITUGF | for sale: extra | HSG CD/Voice: listen to the character voices |  | yes | 0x0DC1 |
| FKDHDS | for sale: extra | HSG Rules: special Multi-Play rules, such as "Sand Trap +2" |  | yes | 0x564A |
| DIXWFE | for sale: extra | Hecklets: jeer with L2 or R2 |  | yes | 0x64C7 |
| KVQVKQ | for sale: extra | Voice Changer: bend the pitch of your jeers with an analog stick |  | no | 0x6A09 |
| MQTIMV | for sale: extra | Landing Grid: a grid around the spot you aim at |  | yes | 0x645F |
| DPYHIU | for sale: extra | Extra Video: room to save more super shots |  | yes | 0x01D2 |
| PVJEMF | for sale: extra | Replay Cam A: one more camera angle for replays |  | yes | 0x2F8C |
| EKENCR | for sale: extra | Replay Cam B: another replay angle |  | yes | 0x4670 |
| ZUHHAC | for sale: extra | Replay Cam C: another replay angle |  | yes | 0x50FE |
| UEROOK | for sale: extra | Extra Pose Cam: one more angle for victory poses |  | yes | 0x198F |
| RJIFQS | for sale: extra | Extra Swing Cam: one more angle while setting up a shot |  | yes | 0x61F5 |
| LWVLCB | for sale: extra | Menu Character Phoebe: puts Phoebe in the menus |  | yes | 0x2946 |
| ZKJSIO | for sale: extra | Menu Character Brad: puts Brad in the menus |  | yes | 0x2395 |
| AVIQXS | for sale: extra | Menu Character Renee: puts Renee in the menus |  | yes | 0x2427 |
| DLJMFZ | for sale: club | Big Air Club: more distance |  | yes | 0x595B |
| TOSXUJ | for sale: club | Big Air Club, A-class: even longer | you need the basic club first | yes | 0x68EA |
| JIDTQI | for sale: club | Big Air Club, Special class: the longest of the three | you need the A-class club first | yes | 0x3BC0 |
| DGHFRP | for sale: club | Pin Hole Club: straighter shots |  | yes | 0x0A0E |
| TTIMHT | for sale: club | Pin Hole Club, A-class: even straighter | you need the basic club first | yes | 0x3027 |
| RBXVEL | for sale: club | Pin Hole Club, Special class: the straightest of the three | you need the A-class club first | yes | 0x6108 |
| NIWKWP | for sale: club | Turbo Spin Club, A-class: even more spin | you need the basic club first | yes | 0x27AA |
| DTIZAB | for sale: club | Turbo Spin Club, Special class: the most spin of the three | you need the A-class club first | yes | 0x05D9 |
| RZTQGV | for sale: club | Infinity Club: more distance, accuracy and spin |  | yes | 0x2863 |
| WTGFOR | for sale: club | Infinity Club, A-class: a little more of everything | you need the basic club first | yes | 0x1F19 |
| EIPCUL | for sale: club | Infinity Club, Special class: the best all-rounder | you need the A-class club first | yes | 0x253C |
| NFSNHR | for sale: club | 100t Hammer Club: big distance, but less accuracy and spin |  | yes | 0x4295 |
| BVLHSI | for sale: club | 100t Hammer Club, A-class: even longer | you need the basic club first | yes | 0x6B1B |
| MCSRUK | for sale: club | 100t Hammer Club, Special class: the longest club in the game | you need the A-class club first | yes | 0x0075 |
| YFQJJI | for sale: ball | Beginners Ball: easier impact, slightly less distance |  | yes | 0x73E0 |
| CRCGKR | for sale: ball | Big Air Ball: more distance, less accuracy |  | yes | 0x767F |
| VZLSGP | for sale: ball | Pin Hole Ball: straighter shots, less sidespin |  | yes | 0x441A |
| XNETOK | for sale: ball | Turbo Spin Ball: more spin, less accuracy |  | yes | 0x1187 |
| DJXBRG | for sale: ball | Infinity Ball: more distance, accuracy and spin, less sidespin |  | yes | 0x7D1A |
| JAYQRK | for sale: ball | Sidespin Ball: more sidespin, less accuracy |  | yes | 0x1866 |
| XSREHD | for sale: course | Aloha Beach Resort |  | yes | 0x378F |
| LIBTFL | for sale: course | Western Valley C.C. |  | yes | 0x126D |
| CRCNHZ | for sale: course | Bagpipe Classic |  | yes | 0x5933 |
| UIWHLZ | for sale: course | United Forest G.C. |  | yes | 0x24C3 |
| OQUTNA | for sale: course | Day Dream G.C. |  | yes | 0x07B9 |
| YZLOXE | for sale: course | Wild Green C.C. |  | yes | 0x0695 |
| ZKOGJM | for sale: course | Silk Road Classic |  | yes | 0x23F0 |
| WVRJQS | for sale: course | Blue Lagoon C.C. |  | yes | 0x3E8E |
| MZIMEL | for sale: caddie | Kayla |  | yes | 0x1315 |
| WRHZNB | for sale: caddie | Simon |  | yes | 0x078F |
| UTWIVQ | for sale: caddie | Sophie |  | yes | 0x01C6 |
| LNNZJV | for sale: caddie | Kaz |  | yes | 0x18DD |
| MYPWPA | for sale: caddie | Mochi |  | yes | 0x5718 |
| XCQGWJ | for sale: caddie | Clank |  | yes | 0x0A45 |
| WSIKIN | for sale: caddie | Daxter |  | yes | 0x0FB7 |
| YEHGCK | full loyalty | Phoebe | a check on this character must pass (probably: unlocked) | no | 0x36E8 |
| NCHULW | full loyalty | Mike | a check on this character must pass (probably: unlocked) | no | 0x0027 |
| PPSPIS | full loyalty | Emma | a check on this character must pass (probably: unlocked) | no | 0x69A4 |
| ZCTKEW | full loyalty | Sam | a check on this character must pass (probably: unlocked) | no | 0x5A6F |
| CFDDQN | full loyalty | Misaki | a check on this character must pass (probably: unlocked) | no | 0x545C |
| UGQXHF | full loyalty | Brad | a check on this character must pass (probably: unlocked) | no | 0x16DB |
| LPQPOC | full loyalty | Chaos | a check on this character must pass (probably: unlocked) | no | 0x678A |
| GJUTRG | full loyalty | Regis | a check on this character must pass (probably: unlocked) | no | 0x589E |
| QXOKOL | full loyalty | Maya | a check on this character must pass (probably: unlocked) | no | 0x21E3 |
| HGIPAI | full loyalty | Falcon | a check on this character must pass (probably: unlocked) | no | 0x6675 |
| YPREZU | full loyalty | Renee | a check on this character must pass (probably: unlocked) | no | 0x6FF1 |
| YXLCFA | full loyalty | Z | a check on this character must pass (probably: unlocked) | no | 0x2497 |
| ZROMSI | full loyalty | Mel | a check on this character must pass (probably: unlocked) | no | 0x41F2 |
| RNKLCE | full loyalty | Allan | a check on this character must pass (probably: unlocked) | no | 0x789D |
| ROMUZB | full loyalty | Tiffany | a check on this character must pass (probably: unlocked) | no | 0x2A5B |
| VYJOKX | full loyalty | Kamala | a check on this character must pass (probably: unlocked) | no | 0x7128 |
| QFFREF | full loyalty | Toni | a check on this character must pass (probably: unlocked) | no | 0x5097 |
| HIJMBU | full loyalty | T-Bone | a check on this character must pass (probably: unlocked) | no | 0x38D1 |
| QLESOF | full loyalty | Lin | a check on this character must pass (probably: unlocked) | no | 0x1AB8 |
| QNRCVS | full loyalty | Louise | a check on this character must pass (probably: unlocked) | no | 0x77F3 |
| ZEDFSN | full loyalty | Zeus | a check on this character must pass (probably: unlocked) | no | 0x1F5D |
| BGVBES | full loyalty | Hubert | a check on this character must pass (probably: unlocked) | no | 0x53FC |
| YMDYPI | full loyalty | Ratchet | a check on this character must pass (probably: unlocked) | no | 0x3CFE |
| TVBODN | full loyalty | Jak | a check on this character must pass (probably: unlocked) | no | 0x170C |
| HSNZKP | full loyalty | Amy | a check on this character must pass (probably: unlocked) | no | 0x31D3 |
| FXINDP | full loyalty | Bertha | a check on this character must pass (probably: unlocked) | no | 0x4261 |
| IQKMUE | full loyalty | Kayla | a check on this character must pass (probably: unlocked) | no | 0x2580 |
| LTAIWL | full loyalty | Greg | a check on this character must pass (probably: unlocked) | no | 0x75BA |
| OTNAYP | full loyalty | Simon | a check on this character must pass (probably: unlocked) | no | 0x0AF5 |
| WFSMJQ | full loyalty | Sophie | a check on this character must pass (probably: unlocked) | no | 0x5E6C |
| QSPFFT | full loyalty | Kaz | a check on this character must pass (probably: unlocked) | no | 0x2934 |
| BRIIZN | full loyalty | Mochi | a check on this character must pass (probably: unlocked) | no | 0x4DAB |
| REZTWS | VS Mode | you can challenge every character |  | yes | 0x06E9 |
| XKWGFZ | tournament | moves you down to a lower tournament stage |  | yes | 0x7A9D |
| MKJEFQ | shop | a sale with lower prices |  | yes | 0x7CE0 |

</div>

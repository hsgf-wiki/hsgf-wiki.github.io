# Passwords

<p class="source-title">PASSWORDS - Hot Shots Golf Fore! (North American version)</p>

## Quick Answer

<ul>
<li>Enter these under Options &gt; Password. All 102 passwords are listed at the end, and in <a href="../../tables/passwords/">passwords.csv</a>.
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
<li>The whole table can be read, so <a href="../../tables/passwords/">passwords.csv</a> is the complete list for this password screen. xb-tools\passwords.py makes it.
</li>
<li>Other versions (Japan, Europe, Korea) may have different passwords. Their discs haven't been checked.
</li></ul>

## All 102 Passwords

<ul>
<li>= not on any of the four cheat sites checked
</li></ul>

### Special - 3

<table>
<tr><td>REZTWS</td><td>all characters can be challenged</td></tr>
<tr><td>XKWGFZ</td><td>lowers the tournament stage</td></tr>
<tr><td>MKJEFQ</td><td>price-reduction sale in the shop</td></tr>
</table>

### Clubs (Put in the Shop) - 14

<table>
<tr><td>DLJMFZ</td><td>Big Air Club</td></tr>
<tr><td>TOSXUJ</td><td>Big Air Club - A-class (you need the basic club first)</td></tr>
<tr><td>JIDTQI</td><td>Big Air Club - Special class (you need the A-class club first)</td></tr>
<tr><td>DGHFRP</td><td>Pin Hole Club</td></tr>
<tr><td>TTIMHT</td><td>Pin Hole Club - A-class (you need the basic club first)</td></tr>
<tr><td>RBXVEL</td><td>Pin Hole Club - Special class (you need the A-class club first)</td></tr>
<tr><td>NIWKWP</td><td>Turbo Spin Club - A-class (you need the basic club first)</td></tr>
<tr><td>DTIZAB</td><td>Turbo Spin Club - Special class (you need the A-class club first)</td></tr>
<tr><td>RZTQGV</td><td>Infinity Club</td></tr>
<tr><td>WTGFOR</td><td>Infinity Club - A-class (you need the basic club first)</td></tr>
<tr><td>EIPCUL</td><td>Infinity Club - Special class (you need the A-class club first)</td></tr>
<tr><td>NFSNHR</td><td>100t Hammer Club</td></tr>
<tr><td>BVLHSI</td><td>100t Hammer Club - A-class (you need the basic club first)</td></tr>
<tr><td>MCSRUK</td><td>100t Hammer Club - Special class (you need the A-class club first)</td></tr>
</table>

### Balls (Put in the Shop) - 6

<table>
<tr><td>YFQJJI</td><td>Beginners Ball</td></tr>
<tr><td>CRCGKR</td><td>Big Air Ball</td></tr>
<tr><td>VZLSGP</td><td>Pin Hole Ball</td></tr>
<tr><td>XNETOK</td><td>Turbo Spin Ball</td></tr>
<tr><td>DJXBRG</td><td>Infinity Ball</td></tr>
<tr><td>JAYQRK</td><td>Sidespin Ball</td></tr>
</table>

### Courses (Put in the Shop) - 8

<table>
<tr><td>XSREHD</td><td>Aloha Beach Resort</td></tr>
<tr><td>LIBTFL</td><td>Western Valley C.C.</td></tr>
<tr><td>CRCNHZ</td><td>Bagpipe Classic</td></tr>
<tr><td>UIWHLZ</td><td>United Forest G.C.</td></tr>
<tr><td>OQUTNA</td><td>Day Dream G.C.</td></tr>
<tr><td>YZLOXE</td><td>Wild Green C.C.</td></tr>
<tr><td>ZKOGJM</td><td>Silk Road Classic</td></tr>
<tr><td>WVRJQS</td><td>Blue Lagoon C.C.</td></tr>
</table>

### Caddies (Put in the Shop) - 7

<table>
<tr><td>MZIMEL</td><td>Kayla</td></tr>
<tr><td>WRHZNB</td><td>Simon</td></tr>
<tr><td>UTWIVQ</td><td>Sophie</td></tr>
<tr><td>LNNZJV</td><td>Kaz</td></tr>
<tr><td>MYPWPA</td><td>Mochi</td></tr>
<tr><td>XCQGWJ</td><td>Clank</td></tr>
<tr><td>WSIKIN</td><td>Daxter</td></tr>
</table>

### Costumes, Capsules and Extras (Put in the Shop) - 32

<table>
<tr><td>RVMIRU</td><td>Mini-golf 2</td></tr>
<tr><td>GJBCHY</td><td>Phoebe's costume</td></tr>
<tr><td>YKCFEZ</td><td>Mike's costume</td></tr>
<tr><td>ARFLCR</td><td>Mel's costume</td></tr>
<tr><td>BBLSKQ</td><td>Lin's costume</td></tr>
<tr><td>WXAFSJ</td><td>Capsule 01</td></tr>
<tr><td>OEINLK</td><td>Capsule 02</td></tr>
<tr><td>WFKVTG</td><td>Capsule 03</td></tr>
<tr><td>FCAVDO</td><td>Capsule 04</td></tr>
<tr><td>YYPOKK</td><td>Capsule 05</td></tr>
<tr><td>GDQDOF</td><td>Capsule 06</td></tr>
<tr><td>HHXKPV</td><td>Capsule 07</td></tr>
<tr><td>UOKXPS</td><td>Capsule 08</td></tr>
<tr><td>LMIRYD</td><td>Capsule 09</td></tr>
<tr><td>MJLJEQ</td><td>Capsule 10</td></tr>
<tr><td>MHNCQI</td><td>Capsule 11</td></tr>
<tr><td>RODDHQ</td><td>Wallpaper Set 2</td></tr>
<tr><td>PAJXLI</td><td>HSG CD/Music</td></tr>
<tr><td>UITUGF</td><td>HSG CD/Voice</td></tr>
<tr><td>FKDHDS</td><td>HSG Rules</td></tr>
<tr><td>DIXWFE</td><td>Hecklets</td></tr>
<tr><td>KVQVKQ *</td><td>Voice Changer</td></tr>
<tr><td>MQTIMV</td><td>Landing Grid</td></tr>
<tr><td>DPYHIU</td><td>Extra Video</td></tr>
<tr><td>PVJEMF</td><td>Replay Cam A</td></tr>
<tr><td>EKENCR</td><td>Replay Cam B</td></tr>
<tr><td>ZUHHAC</td><td>Replay Cam C</td></tr>
<tr><td>UEROOK</td><td>Extra Pose Cam</td></tr>
<tr><td>RJIFQS</td><td>Extra Swing Cam</td></tr>
<tr><td>LWVLCB</td><td>Menu Character Phoebe</td></tr>
<tr><td>ZKJSIO</td><td>Menu Character Brad</td></tr>
<tr><td>AVIQXS</td><td>Menu Character Renee</td></tr>
</table>

### Loyalty (Raises It to Full) - 32

<table>
<tr><td>YEHGCK *</td><td>Phoebe</td></tr>
<tr><td>NCHULW *</td><td>Mike</td></tr>
<tr><td>PPSPIS *</td><td>Emma</td></tr>
<tr><td>ZCTKEW *</td><td>Sam</td></tr>
<tr><td>CFDDQN *</td><td>Misaki</td></tr>
<tr><td>UGQXHF *</td><td>Brad</td></tr>
<tr><td>LPQPOC *</td><td>Chaos</td></tr>
<tr><td>GJUTRG *</td><td>Regis</td></tr>
<tr><td>QXOKOL *</td><td>Maya</td></tr>
<tr><td>HGIPAI *</td><td>Falcon</td></tr>
<tr><td>YPREZU *</td><td>Renee</td></tr>
<tr><td>YXLCFA *</td><td>Z</td></tr>
<tr><td>ZROMSI *</td><td>Mel</td></tr>
<tr><td>RNKLCE *</td><td>Allan</td></tr>
<tr><td>ROMUZB *</td><td>Tiffany</td></tr>
<tr><td>VYJOKX *</td><td>Kamala</td></tr>
<tr><td>QFFREF *</td><td>Toni</td></tr>
<tr><td>HIJMBU *</td><td>T-Bone</td></tr>
<tr><td>QLESOF *</td><td>Lin</td></tr>
<tr><td>QNRCVS *</td><td>Louise</td></tr>
<tr><td>ZEDFSN *</td><td>Zeus</td></tr>
<tr><td>BGVBES *</td><td>Hubert</td></tr>
<tr><td>YMDYPI *</td><td>Ratchet</td></tr>
<tr><td>TVBODN *</td><td>Jak</td></tr>
<tr><td>HSNZKP *</td><td>Amy</td></tr>
<tr><td>FXINDP *</td><td>Bertha</td></tr>
<tr><td>IQKMUE *</td><td>Kayla</td></tr>
<tr><td>LTAIWL *</td><td>Greg</td></tr>
<tr><td>OTNAYP *</td><td>Simon</td></tr>
<tr><td>WFSMJQ *</td><td>Sophie</td></tr>
<tr><td>QSPFFT *</td><td>Kaz</td></tr>
<tr><td>BRIIZN *</td><td>Mochi</td></tr>
</table>

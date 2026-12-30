# AFGSHA, the Unlock-Everything Name


<p class="in-short"><strong>In short:</strong> Enter AFGSHA as your player name and the game unlocks everything.</p>
<p class="line"><b class="mark sure">Confirmed in code and in play</b></p>
<p>WARNING: use a spare memory card, or back up your save first. It changes your progress, and there may be no way to undo it.</p>

<ul>
<li>After it was found in the code, a player entered it and everything was unlocked. They've since verified it thoroughly (individual checks aren't listed here).
</li>
<li>The code stores the name in capitals. Small letters haven't been reported.
</li>
<li>IT'S A NAME, NOT A PASSWORD. It isn't one of the 102 passwords, and the Password screen never checks for it. The same player tried AFGSHA and AHSGFA there first, and neither worked.
</li>
<li>AFGSHA is AHSGFA (HSGF with an A on each end) backwards. The name check doesn't look for AHSGFA.
</li>
<li>The only way to the name screen found in the menu code is from menu screen 15 (result 0), <b class="mark maybe">Likely</b> when you make a new save. Changing the name on an existing save wasn't traced.
</li></ul>

<p>What it does (OFFMN.BIN 0x58FE00)</p>
<ul>
<li>Golfers: calls the golfer unlock function for all 24. It also raises golfers' and caddies' use counts (probably loyalty).
</li>
<li>Clubs: sets them to state 4 (owned), asking for class 3. The game caps the Standard, Beginners and Everybody's clubs at class 1.
</li>
<li>Balls, courses and caddies: sets them all to owned. Any in state 5 (owned from the start) stay that way.
</li>
<li>Course awards: sets all three on every course: mirrored, back tees and Advanced Mode (<a href="../../../guides/discoveries/shop-and-stage-trials/">Shop, Stage Trials and Course Awards</a>).
</li>
<li>Sets all 59 "items" (costumes, capsules, extras) to owned, except the Pinch-hit Coupon. It keeps adding coupons until the game accepts no more.
</li>
<li>Sets a block of other flags (meaning not known) and changes the VS Mode records.
</li></ul>

<p>How the check works</p>
<ul>
<li>MENU.BIN 0x546330 copies the name and compares it with hidden text at 0x55C9A8. On a match, it makes two calls that look like sound effects, then calls 0x58FE00.
</li>
<li>The text uses the game's own character codes: 20 25 26 32 27 20. SYSTEM.BIN's letter-to-code table (0x32A9D0) and the Password screen's separate one (0x32B860) both decode it as AFGSHA, and the default name beside it (0x55C9A0) as "HSG F".
</li>
<li>OFFMN.BIN and ONMN.BIN share one memory slot (0x55FB80). The menu loads OFFMN.BIN when it starts, unless it's starting on screen 19 (0x53D85C-0x53D898), so the unlock routine should normally be there.
</li>
<li>MENU.BIN calls the save reset (SYSTEM.BIN 0x2E10E0) from two places: menu start type 0 (0x53D744) and screen 2 (0x55247C). After you accept a name (screen 16), the menu goes to screen 15 instead. Whether screen 15's own code changes the save data wasn't checked.
</li></ul>

<p>Was it already known? As far as we can tell, this name wasn't documented before.</p>
<ul>
<li>A player checked The Cutting Room Floor (tcrf.net), and it doesn't show AFGSHA.
</li>
<li>WEB SEARCHES THAT FOUND NOTHING: two on 2026-11-28, one of only tcrf.net, four on 2026-11-29 (English and Japanese, including forum terms), and more for Neoseeker (including its forums), GameFAQs and GameSpot, NeoGAF, Operation Sports, GBAtemp, PSX-Place and older cheat sites.
</li>
<li>PAGES WITHOUT A MATCH: the four readable cheat pages (AbsolutCheats, innerfasr, uw.netlify.app and xneo.jp), and five more. The text on three of the four Japanese ones in those five was garbled.
</li>
<li>BLOCKED: GameFAQs' cheats page and Japanese password list, Neoseeker's cheat page and a ResetEra thread.
</li>
<li>LIMITS: a search of GameFAQs' message board showed no threads, but it wasn't clear if it worked. The search tool only covers indexed pages, not every old thread, and can't reach Reddit, IGN, GameSpy or the Wayback Machine. Magazines, closed forums and private chats weren't searched, so an earlier mention can't be ruled out.
</li>
<li>Similar name codes on cheat sites: 2GSH (Hot Shots Golf 2) and 5TNEPO (Open Tee, PSP).
</li></ul>

<table>
<tr><td>Other versions of the game</td><td><b class="mark sure">Confirmed in code</b> (2026-12-06), <b class="mark maybe">Untested</b> in play</td></tr>
</table>
<p class="line">xb-tools\find_secret_name.py was run on each disc (all match Redump):</p>
<table>
<tr><th>Version</th><th>Secret name</th><th>Name check (MENU.BIN)</th></tr>
<tr><td>Hot Shots Golf Fore! (USA)</td><td>AFGSHA</td><td>0x546370</td></tr>
<tr><td>US beta (2004-06-09, SCUS-97427)</td><td>AFGSHA</td><td>0x4FA4A0</td></tr>
<tr><td>US demo (SCUS-97430)</td><td>AFGSHA</td><td>0x442450</td></tr>
<tr><td>Minna no Golf 4 v1.04 (Japan)</td><td>ＡるごんみＡ</td><td>0x48E7D0 (unlock routine 0x4CA750)</td></tr>
<tr><td>Minna no Golf 4 v2.00 (Japan)</td><td>ＡるごんみＡ</td><td>0x48E750</td></tr>
</table>
<table>
<tr><td>Everybody's Golf (Europe, SCES-52582)</td><td>none found</td></tr>
<tr><td>Everybody's Golf 4 (Korea, SCKA-20057)</td><td>none found</td></tr>
</table>
<ul>
<li>THE JAPANESE NAME is a full-width capital Ａ, the hiragana る ご ん み (ru, go, n, mi), and another Ａ. Its codes are 20 8C 59 9A 81 20. They were decoded with the Japanese version's code-to-character table (SYSTEM.BIN file offset 0xEB610), where the A-Z letters and both kana sets line up exactly.
</li>
<li>THE PATTERN: both names are the title backwards between two A's. AFGSHA backwards is A-HSGF-A, and ＡるごんみＡ backwards is A-みんごる-A ("Mingol", the Japanese nickname for Minna no Golf).
</li>
<li>EUROPE AND KOREA: neither has the name check, and neither has a copy of the unlock routine it calls. <b class="mark maybe">Likely</b> removed from those versions. Not proven: the code could be written differently there.
</li>
<li>Minna no Golf Online (Japan) has no name check either.
</li>
<li>find_secret_name.py can't show Japanese kana yet. It prints the raw codes.
</li></ul>

<p>Another routine (SYSTEM.BIN 0x2E2CF0) also unlocks a lot, but only a developer setup routine calls it, and the released game skips that (<a href="../../../guides/discoveries/developer-menu/">Reset Buttons and Developer Menu</a>).</p>

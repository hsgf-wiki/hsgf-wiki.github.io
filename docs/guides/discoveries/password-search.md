# The Search for More Passwords


<p class="in-short"><strong>In short:</strong> No more passwords were found.</p>
<ul>
<li>THE PASSWORD SCREEN: the whole check (0x58EE00) only uses the table at 0x5BF4C0 and has no special cases. The table has 102 passwords, the same number as in <a href="../../../guides/passwords/">Passwords</a>.
</li>
<li>THE FORMULA: its multiplier is also in SYSTEM.BIN and GAME.BIN, but wasn't found in MENU.BIN or ONMN.BIN. The game uses it for random numbers too, but those uses weren't checked one by one.
</li>
<li>TEXT CHECKS: calls to the text-compare routine (0x122ED0) that use fixed text, and several similar routines, were checked in SYSTEM, OFFMN, MENU, GAME and ONMN. The only hidden code found is AFGSHA (<a href="../../../guides/discoveries/afgsha/">AFGSHA, the Unlock-Everything Name</a>). The other readable text is for files, models and online security (certificates and encryption keys).
</li>
<li>NOT RULED OUT: checks that don't use these routines, text filled in while the game runs, button combinations (see <a href="../../../guides/discoveries/developer-menu/">Reset Buttons and Developer Menu</a>), anything in the main program file (SCUS_974.01) or MOVIE.BIN, and other versions of the game.
</li></ul>

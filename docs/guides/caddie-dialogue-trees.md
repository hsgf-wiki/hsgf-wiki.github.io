# Caddie dialogue trees

<p class="line">Caddie dialogue trees on a long shot - Hot Shots Golf Fore!</p>
<p>WORK IN PROGRESS - this file may contain inaccuracies. Corrections are welcome in #hsgf-archive. Built from the game's own event table (GAME.BIN VA 0x6911F0) and the labelled caddie lines.</p>

<p>How it works: the moment you hit the ball the game already knows the result and picks one of three line banks - cup-in (the ball will go in), normal, or bad shot (OB / water / bad). Each bank has 3 sets. The caddie says a line after the swing (sometimes an alternative one, e.g. Kayla's "I'm in a beauty pageant!"), a second line after the camera change, then a line when the ball lands on the green. The "lands on the green" line never plays after a bad shot - the OB / water lines take over instead.</p>

<p class="line">IN / guaranteed IN = only the cup-in bank says it there.</p>
<p class="line">"going in OR OB/water/bad" = only the cup-in and bad-shot banks say it there.</p>
<p class="line">[..] = which bank and set (1-3) produces that line.</p>
<p>Moment names marked * were confirmed against a fan-made YouTube playlist of caddie lines; the others are worked out from what the lines say.</p>

## Amy

<p class="line">Tree: after the swing -&gt; after the camera change -&gt; lands on the green</p>
<p class="line" style="margin-left:1em">"Please go in" -&gt; IN [cup-in 2]</p>
<p class="line" style="margin-left:1em">"Nice shot!" [cup-in 1, normal 1]</p>
<p class="line" style="margin-left:3em">"That's a healthy shot" [cup-in 1, normal 1]</p>
<p class="line" style="margin-left:5em">"Your stat!" -&gt; undecided [cup-in 1, normal 1]</p>
<p class="line" style="margin-left:1em">"That's a clean bill of health" [cup-in 3, normal 3]</p>
<p class="line" style="margin-left:3em">"It's heading for the hole!" -&gt; IN [cup-in 3]</p>
<p class="line" style="margin-left:3em">"Pin to win!" -&gt; not going in [normal 3]</p>
<p class="line" style="margin-left:1em">"You get a lollipop" -&gt; not going in [bad/OB/water 2, normal 2]</p>
<p class="line" style="margin-left:1em">"It's those vitamins" -&gt; OB/water/bad shot [bad/OB/water 3]</p>
<p class="line" style="margin-left:1em">"You have poorly connected freckles" -&gt; OB/water/bad shot [bad/OB/water 1]</p>

<p class="line">Sometimes the line after the swing is one of these instead (the rest goes the same way):</p>
<p class="line" style="margin-left:1em">"I bet your blood never clots" [cup-in 2, bad/OB/water 2, bad/OB/water 3, normal 2] "You get a lollipop" -&gt; IN [cup-in 2]</p>
<p class="line" style="margin-left:3em">"Please go in" -&gt; not going in [bad/OB/water 2, normal 2]</p>
<p class="line" style="margin-left:3em">"Pin to win!" -&gt; OB/water/bad shot [bad/OB/water 3]</p>
<p class="line" style="margin-left:1em">"You have poorly connected freckles" [cup-in 1, cup-in 3, normal 1, normal 3] "It's heading for the hole!" -&gt; IN [cup-in 3]</p>
<p class="line" style="margin-left:3em">"That's a healthy shot" [cup-in 1, normal 1]</p>
<p class="line" style="margin-left:5em">"Your stat!" -&gt; undecided [cup-in 1, normal 1]</p>
<p class="line" style="margin-left:3em">"Pin to win!" -&gt; not going in [normal 3]</p>
<p class="line" style="margin-left:1em">"Nice shot!" -&gt; OB/water/bad shot [bad/OB/water 1]</p>

<p class="line">Other moments that give the result away:</p>
<p class="line" style="margin-left:1em">swirl / big surprise: "For everyone!" -&gt; guaranteed IN [cup-in 2] (also said by other banks as: "Fore!") "Whoa!/Oops!": "The next one's a gimme" -&gt; guaranteed IN [cup-in 2] (also said by other banks as: nice touch) nice touch: "You okay" -&gt; guaranteed IN [cup-in 2] (also said by other banks as: "Whoa!/Oops!") ball nearly hits the caddie*: "HIT DRAMA!" -&gt; guaranteed IN [cup-in 3] "Fore!": "Goodness!" -&gt; guaranteed IN [cup-in 2] (also said by other banks as: swirl / big surprise) as it goes in: "Good health!" / "In the pocket!" / "Wow!"</p>

<p class="line">OB / water hazard (bad-shot bank):</p>
<p class="line" style="margin-left:1em">OB: "Here, have some rubber gloves" / "That's okay, I'll get it" / "You're just having a bad day" water hazard: "Here on your own here" / "I'm not getting that" / "Splashdown!" safe: "Here's another ball" / "Whew!" / "You got lucky"</p>
<p class="line" style="margin-left:1em">another ball please: "Let's try that again" / "Too close!" / "What's that on your neck" unplayable: "Time for a sponge bath" / "You can't play that one" / "You should let it go"</p>

## Bertha

<p class="line">Tree: after the swing -&gt; after the camera change -&gt; lands on the green</p>
<p class="line" style="margin-left:1em">"Give me some sugar!" -&gt; IN [cup-in 3]</p>
<p class="line" style="margin-left:1em">"Nice shot!" [cup-in 1, bad/OB/water 3, normal 3]</p>
<p class="line" style="margin-left:3em">"Don't overshoot it!" -&gt; IN [cup-in 1]</p>
<p class="line" style="margin-left:3em">"Keep rolling, baby!" -&gt; not going in [bad/OB/water 3, normal 3]</p>
<p class="line" style="margin-left:1em">"You are too cute!" [cup-in 2, bad/OB/water 1, normal 1]</p>
<p class="line" style="margin-left:3em">"It's gonna hit that pin!" [cup-in 2, bad/OB/water 1, normal 1]</p>
<p class="line" style="margin-left:5em">"Praise the Lord!" -&gt; IN [cup-in 2]</p>
<p class="line" style="margin-left:5em">"Unstoppable!" -&gt; not going in [normal 1]</p>
<p class="line" style="margin-left:1em">"I'll cook you sausages!" -&gt; not going in [bad/OB/water 2, normal 2]</p>

<p class="line">Sometimes the line after the swing is one of these instead (the rest goes the same way):</p>
<p class="line" style="margin-left:1em">"Tofu Freak!" [cup-in 1, cup-in 3, bad/OB/water 1, bad/OB/water 3, normal 1, normal 3] "Don't overshoot it!" -&gt; IN [cup-in 1]</p>
<p class="line" style="margin-left:3em">"Keep rolling, baby!" [cup-in 3, bad/OB/water 3, normal 3]</p>
<p class="line" style="margin-left:5em">"Unstoppable!" -&gt; undecided [cup-in 3, normal 3]</p>
<p class="line" style="margin-left:3em">"It's gonna hit that pin!" -&gt; not going in [bad/OB/water 1, normal 1] "You're too skinny!" [cup-in 2, bad/OB/water 2, normal 2]</p>
<p class="line" style="margin-left:3em">"It's gonna hit that pin!" -&gt; IN [cup-in 2]</p>
<p class="line" style="margin-left:3em">"Don't overshoot it!" -&gt; not going in [bad/OB/water 2, normal 2]</p>

<p class="line">Other moments that give the result away:</p>
<p class="line" style="margin-left:1em">swirl / big surprise: "Mm-hmm" -&gt; guaranteed IN [cup-in 3]</p>
<p class="line" style="margin-left:1em">light joy: "You know it!" -&gt; guaranteed IN [cup-in 3]</p>
<p class="line" style="margin-left:1em">"Go in!": "It's going!" -&gt; guaranteed IN [cup-in 3]</p>
<p class="line" style="margin-left:1em">"Fore!": "Aye aye aye!" -&gt; guaranteed IN [cup-in 3]</p>
<p class="line" style="margin-left:1em">as it goes in: "Oh honey!" / "Oi!" / "Perfect!"</p>

<p class="line">OB / water hazard (bad-shot bank):</p>
<p class="line" style="margin-left:1em">OB: "I've never been in there before" / "Is that a restaurant over there" / "Why you go and do a thing like that" water hazard: "I don't float!" / "I'm not going in there!" / "You crazy!" safe: "Heaven's on our side!" / "Oh thank goodness" / "Sife!" another ball please: "Guess I'll fetch it" / "Hit again, please!" / "You want a couple of candy balls" unplayable: "Oh shoot, I didn't bring the glasses!" / "Oh, how did this look like trouble" / "That's unplayable"</p>

## Clank

<p class="line">Tree: after the swing -&gt; after the camera change -&gt; lands on the green</p>
<p class="line" style="margin-left:1em">"That got my circuits buzzing" [cup-in 2, bad/OB/water 2]</p>
<p class="line" style="margin-left:3em">"The ball has an optimal trajectory" [cup-in 2, bad/OB/water 2]</p>
<p class="line" style="margin-left:5em">"You are highly proficient" -&gt; IN [cup-in 2]</p>
<p class="line" style="margin-left:1em">"Good shot!" [cup-in 3, bad/OB/water 3, normal 3]</p>
<p class="line" style="margin-left:3em">"Well done!" [cup-in 3, bad/OB/water 3, normal 3]</p>
<p class="line" style="margin-left:5em">"You are highly proficient" -&gt; undecided [cup-in 3, normal 3]</p>
<p class="line" style="margin-left:1em">"Not bad" [cup-in 1, normal 2]</p>
<p class="line" style="margin-left:3em">"Right on target" -&gt; IN [cup-in 1]</p>
<p class="line" style="margin-left:3em">"The ball has an optimal trajectory" -&gt; not going in [normal 2]</p>
<p class="line" style="margin-left:1em">"Not bad for an organic life form" -&gt; not going in [bad/OB/water 1, normal 1]</p>

<p class="line">Sometimes the line after the swing is one of these instead (the rest goes the same way):</p>
<p class="line" style="margin-left:1em">"Organic life forms have no game" [cup-in 2, cup-in 3, bad/OB/water 3, normal 3] "The ball has an optimal trajectory" -&gt; IN [cup-in 2]</p>
<p class="line" style="margin-left:3em">"Well done!" [cup-in 3, bad/OB/water 3, normal 3]</p>
<p class="line" style="margin-left:5em">"You are highly proficient" -&gt; undecided [cup-in 3, normal 3]</p>
<p class="line" style="margin-left:1em">"You have ears like a florana dung beaver" [cup-in 1, bad/OB/water 1, bad/OB/water 2, normal 1, normal 2] "Right on target" [cup-in 1, bad/OB/water 1, normal 1]</p>
<p class="line" style="margin-left:5em">"We should hang out more!" -&gt; undecided [cup-in 1, normal 1]</p>
<p class="line" style="margin-left:3em">"The ball has an optimal trajectory" -&gt; not going in [bad/OB/water 2, normal 2]</p>

<p class="line" style="margin-left:1em">as it goes in: "Nice!" / "There it is!"</p>

<p class="line">OB / water hazard (bad-shot bank):</p>
<p class="line" style="margin-left:1em">OB: "Check please" / "Oh no!" / "Out of bounds"</p>
<p class="line" style="margin-left:1em">water hazard: "I am afraid my circuits are not waterproof" / "I hate ducks" safe: "Disengaging Remote Control Device" / "Nice save!"</p>
<p class="line" style="margin-left:1em">another ball please: "Again, please" / "I would sigh if I could" / "Is this your first time playing" unplayable: "I will get my shower attachment" / "This does not look good" / "You are going to need a tractor beam"</p>

## Daxter

<p class="line">Tree: after the swing -&gt; after the camera change -&gt; lands on the green</p>
<p class="line" style="margin-left:1em">"Right between the eyes!" [cup-in 2, bad/OB/water 2, normal 2]</p>
<p class="line" style="margin-left:3em">"That thing's got Sona!" [cup-in 2, bad/OB/water 2, normal 2]</p>
<p class="line" style="margin-left:5em">"Ta-da!" -&gt; IN [cup-in 2]</p>
<p class="line" style="margin-left:5em">"Shazam!" -&gt; not going in [normal 2]</p>
<p class="line" style="margin-left:1em">"Stylin'!" [cup-in 3, bad/OB/water 3, normal 3]</p>
<p class="line" style="margin-left:3em">"Come on, my thing!" [cup-in 3, bad/OB/water 3, normal 3]</p>
<p class="line" style="margin-left:5em">"Shazam!" -&gt; IN [cup-in 3]</p>
<p class="line" style="margin-left:5em">"Ta-da!" -&gt; not going in [normal 3]</p>
<p class="line" style="margin-left:1em">"That's the ticket!" [cup-in 1, bad/OB/water 1, normal 1]</p>
<p class="line" style="margin-left:3em">"I can't watch!" [cup-in 1, bad/OB/water 1, normal 1]</p>
<p class="line" style="margin-left:5em">"Shazam!" -&gt; undecided [cup-in 1, normal 1]</p>

<p class="line">Sometimes the line after the swing is one of these instead (the rest goes the same way):</p>
<p class="line" style="margin-left:1em">"Maybe someday you'll be a hero like me, maybe" [cup-in 1, bad/OB/water 1, normal 1] "I can't watch!" [cup-in 1, bad/OB/water 1, normal 1]</p>
<p class="line" style="margin-left:5em">"Shazam!" -&gt; undecided [cup-in 1, normal 1]</p>
<p class="line" style="margin-left:1em">"Talk to the tail, buddy!" [cup-in 2, cup-in 3, bad/OB/water 2, bad/OB/water 3, normal 2, normal 3] "Come on, my thing!" [cup-in 3, bad/OB/water 3, normal 3]</p>
<p class="line" style="margin-left:5em">"Shazam!" -&gt; IN [cup-in 3]</p>
<p class="line" style="margin-left:5em">"Ta-da!" -&gt; not going in [normal 3]</p>
<p class="line" style="margin-left:3em">"That thing's got Sona!" [cup-in 2, bad/OB/water 2, normal 2]</p>
<p class="line" style="margin-left:5em">"Ta-da!" -&gt; IN [cup-in 2]</p>
<p class="line" style="margin-left:5em">"Shazam!" -&gt; not going in [normal 2]</p>

<p class="line">Other moments that give the result away:</p>
<p class="line" style="margin-left:1em">"Whoa!/Oops!": "SHIT!" -&gt; guaranteed IN [cup-in 1]</p>
<p class="line" style="margin-left:1em">as it goes in: "Crazy!" / "Gift-tastic!" / "Wowie!"</p>

<p class="line">OB / water hazard (bad-shot bank):</p>
<p class="line" style="margin-left:1em">OB: "I suppose you want me to get it!" / "Nice shot, Nat!" / "Rough riding, are we" water hazard: "Do I look like a fish to you" / "H2O NO!" / "Note to self, balls don't swim!" safe: "Making a run for the border" / "My precursor power is kept it in!" / "Sheesh, you like living dangerously!" another ball please: "Smack it again!" / "Swing away!" / "You've been in the sun too long!" unplayable: "If you can hit this, you can hit me!" / "Let's just let the gopher hit it" / "You really like to live dangerously!"</p>

## Greg

<p class="line">Tree: after the swing -&gt; after the camera change -&gt; lands on the green</p>
<p class="line" style="margin-left:1em">"Blimey!" [cup-in 2, bad/OB/water 2, normal 2]</p>
<p class="line" style="margin-left:3em">"Be the ball!" -&gt; IN [cup-in 2]</p>
<p class="line" style="margin-left:3em">"Picture it going in!" -&gt; not going in [bad/OB/water 2, normal 2]</p>
<p class="line" style="margin-left:1em">"Nice shot!" [cup-in 1, bad/OB/water 1, normal 1]</p>
<p class="line" style="margin-left:3em">"Will it in" [cup-in 1, bad/OB/water 1, normal 1]</p>
<p class="line" style="margin-left:5em">"You're a pro!" -&gt; undecided [cup-in 1, normal 1]</p>
<p class="line" style="margin-left:1em">"Roger that one!" [cup-in 3, normal 3]</p>
<p class="line" style="margin-left:3em">"Keep rolling, mama!" -&gt; IN [cup-in 3]</p>
<p class="line" style="margin-left:3em">"Be the ball!" -&gt; not going in [normal 3]</p>
<p class="line" style="margin-left:1em">"My toes curled!" -&gt; OB/water/bad shot [bad/OB/water 3]</p>

<p class="line">Sometimes the line after the swing is one of these instead (the rest goes the same way):</p>
<p class="line" style="margin-left:1em">"You're weak" [cup-in 1, cup-in 2, cup-in 3, bad/OB/water 1, normal 1, normal 3] "Keep rolling, mama!" -&gt; IN [cup-in 3]</p>
<p class="line" style="margin-left:3em">"Be the ball!" [cup-in 2, normal 3]</p>
<p class="line" style="margin-left:5em">"You're a pro!" -&gt; undecided [cup-in 2, normal 3]</p>
<p class="line" style="margin-left:3em">"Will it in" [cup-in 1, bad/OB/water 1, normal 1]</p>
<p class="line" style="margin-left:5em">"You're a pro!" -&gt; undecided [cup-in 1, normal 1]</p>
<p class="line" style="margin-left:1em">"You lazy-eyed mongrel!" -&gt; not going in [bad/OB/water 2, normal 2]</p>
<p class="line" style="margin-left:1em">"You couldn't raise a monkey!" -&gt; OB/water/bad shot [bad/OB/water 3]</p>

<p class="line">Other moments that give the result away:</p>
<p class="line" style="margin-left:1em">rolling toward the hole: "KICK UP ALICE!" -&gt; guaranteed IN [cup-in 3]</p>
<p class="line" style="margin-left:1em">hits the top of the flag*: "Oh, man!" -&gt; going in OR OB/water/bad [cup-in 3, bad/OB/water 3] "Whoa!/Oops!": "What's that" -&gt; going in OR OB/water/bad [cup-in 3, bad/OB/water 3] light joy: "Interesting" -&gt; going in OR OB/water/bad [cup-in 2, bad/OB/water 2] as it goes in: "Amazing!" / "Great ship!" / "IT'S IN!"</p>

<p class="line">OB / water hazard (bad-shot bank):</p>
<p class="line" style="margin-left:1em">OB: "Are you tanking on purpose" / "There's a bitter manure there!" / "Tryin' to lose your tour card!" water hazard: "Fun with plankton!" / "Got a towel" / "Swim for it!" safe: "Nice save!" / "That's only why!" / "You got lucky!" another ball please: "I've had more fun at a funeral!" / "It's called fairways and greens" / "Run the tractor over me!" unplayable: "It's a worm feast!" / "This is the part where you scream"</p>

## Kayla

<p class="line">Tree: after the swing -&gt; after the camera change -&gt; lands on the green</p>
<p class="line" style="margin-left:1em">"Good one, Captain!" -&gt; IN [cup-in 2]</p>
<p class="line" style="margin-left:1em">"Go, golf ball!" [cup-in 3, bad/OB/water 3, normal 3]</p>
<p class="line" style="margin-left:3em">"Are you a vegetarian" [cup-in 3, bad/OB/water 3, normal 3]</p>
<p class="line" style="margin-left:5em">"You dress like a Martian!" -&gt; IN [cup-in 3]</p>
<p class="line" style="margin-left:5em">"I like your style!" -&gt; not going in [normal 3]</p>
<p class="line" style="margin-left:1em">"Hit that pin!" [cup-in 1, bad/OB/water 1, normal 1]</p>
<p class="line" style="margin-left:3em">"Is that a prank" [cup-in 1, bad/OB/water 1, normal 1]</p>
<p class="line" style="margin-left:5em">"You're better than the zoo!" -&gt; undecided [cup-in 1, normal 1]</p>
<p class="line" style="margin-left:1em">"Are you trying to ditch me" -&gt; not going in [bad/OB/water 2, normal 2]</p>

<p class="line">Sometimes the line after the swing is one of these instead (the rest goes the same way):</p>
<p class="line" style="margin-left:1em">"I golf better than you" -&gt; IN [cup-in 2]</p>
<p class="line" style="margin-left:1em">"I'm in a beauty pageant!" [cup-in 3, bad/OB/water 3]</p>
<p class="line" style="margin-left:3em">"Are you a vegetarian" [cup-in 3, bad/OB/water 3]</p>
<p class="line" style="margin-left:5em">"You dress like a Martian!" -&gt; IN [cup-in 3]</p>
<p class="line" style="margin-left:1em">"Yummy hamburger!" [cup-in 1, bad/OB/water 1, normal 1]</p>
<p class="line" style="margin-left:3em">"Is that a prank" [cup-in 1, bad/OB/water 1, normal 1]</p>
<p class="line" style="margin-left:5em">"You're better than the zoo!" -&gt; undecided [cup-in 1, normal 1]</p>
<p class="line" style="margin-left:1em">"All thanks to me!" -&gt; not going in [normal 3]</p>
<p class="line" style="margin-left:1em">"Good one, Captain!" -&gt; not going in [bad/OB/water 2, normal 2]</p>

<p class="line" style="margin-left:1em">as it goes in: "HOLY!" / "Huh" / "Super!"</p>

<p class="line">OB / water hazard (bad-shot bank):</p>
<p class="line" style="margin-left:1em">OB: "Holy smokes!" / "I don't wanna go in there" / "Why are you doing that" water hazard: "No surrender!" / "Rubber Ducky!" / "That's real bad!" safe: "I woulda spanked you!" / "Too close for comfort!" / "You're lucky!" another ball please: "It's not fair" / "MOMMY!" / "Wanna have a thumb war" unplayable: "You're in trouble!"</p>

## Kaz

<p class="line">Tree: after the swing -&gt; after the camera change -&gt; lands on the green</p>
<p class="line" style="margin-left:1em">"That's the ticket!" [cup-in 2, bad/OB/water 2, normal 2]</p>
<p class="line" style="margin-left:3em">"Destroy the flag!" [cup-in 2, bad/OB/water 2, normal 2]</p>
<p class="line" style="margin-left:5em">"You rock!" -&gt; IN [cup-in 2]</p>
<p class="line" style="margin-left:5em">"Out of way!" -&gt; not going in [normal 2]</p>
<p class="line" style="margin-left:1em">"That's why you listen to me!" [cup-in 1, bad/OB/water 1, normal 1]</p>
<p class="line" style="margin-left:3em">"GO BALL!" [cup-in 1, normal 1]</p>
<p class="line" style="margin-left:5em">"You rock!" -&gt; undecided [cup-in 1, normal 1]</p>
<p class="line" style="margin-left:3em">"GABAL!" -&gt; OB/water/bad shot [bad/OB/water 1]</p>
<p class="line" style="margin-left:1em">"Why does he scream" [cup-in 3, bad/OB/water 3, normal 3]</p>
<p class="line" style="margin-left:3em">"GET SHOT!" [cup-in 3, normal 3]</p>
<p class="line" style="margin-left:5em">"Out of the way!" -&gt; IN [cup-in 3]</p>
<p class="line" style="margin-left:5em">"Out of way!" -&gt; not going in [normal 3]</p>
<p class="line" style="margin-left:3em">"Great shot!" -&gt; OB/water/bad shot [bad/OB/water 3]</p>

<p class="line">Sometimes the line after the swing is one of these instead (the rest goes the same way):</p>
<p class="line" style="margin-left:1em">"I feel sorry for your parents" [cup-in 3, bad/OB/water 2, bad/OB/water 3, normal 3] "GET SHOT!" [cup-in 3, normal 3]</p>
<p class="line" style="margin-left:5em">"Out of the way!" -&gt; IN [cup-in 3]</p>
<p class="line" style="margin-left:5em">"Out of way!" -&gt; not going in [normal 3]</p>
<p class="line" style="margin-left:3em">"Destroy the flag!" -&gt; OB/water/bad shot [bad/OB/water 2]</p>
<p class="line" style="margin-left:3em">"Great shot!" -&gt; OB/water/bad shot [bad/OB/water 3]</p>
<p class="line" style="margin-left:1em">"Let's thumb wrestle!" [cup-in 1, cup-in 2, bad/OB/water 1, normal 1, normal 2] "Destroy the flag!" [cup-in 2, normal 2]</p>
<p class="line" style="margin-left:5em">"You rock!" -&gt; IN [cup-in 2]</p>
<p class="line" style="margin-left:5em">"Out of way!" -&gt; not going in [normal 2]</p>
<p class="line" style="margin-left:3em">"GO BALL!" [cup-in 1, normal 1]</p>
<p class="line" style="margin-left:5em">"You rock!" -&gt; undecided [cup-in 1, normal 1]</p>
<p class="line" style="margin-left:3em">"GABAL!" -&gt; OB/water/bad shot [bad/OB/water 1]</p>

<p class="line">Other moments that give the result away:</p>
<p class="line" style="margin-left:1em">swirl / big surprise: "Bonzai!" -&gt; guaranteed IN [cup-in 1]</p>
<p class="line" style="margin-left:1em">swirl / big surprise: "Holy Tofu!" -&gt; guaranteed IN [cup-in 2]</p>
<p class="line" style="margin-left:1em">swirl / big surprise: "Let me shock!" -&gt; going in OR OB/water/bad [cup-in 3, bad/OB/water 3] (also said by other banks as: hits the top of the flag*) hits the top of the flag*: "TEN-A-B-R-E-G-O-D!" -&gt; guaranteed IN [cup-in 3] (also said by other banks as: nice on (on the green)*) "Go in!": "GO BUNG GO!" -&gt; guaranteed IN [cup-in 1]</p>
<p class="line" style="margin-left:1em">"Go in!": "KEEP ROLLING!" -&gt; guaranteed IN [cup-in 3]</p>
<p class="line" style="margin-left:1em">nice touch: "So cross in yet!" -&gt; going in OR OB/water/bad [cup-in 1, bad/OB/water 1] as it goes in: "Funkydance!" / "In the hole!" / "You owe that!"</p>

<p class="line">OB / water hazard (bad-shot bank):</p>
<p class="line" style="margin-left:1em">OB: "Go home!" / "You don't deserve to be here!" / "You just lost another sponsor!" water hazard: "I can't swim!" / "What are you a duck" / "You only have two balls left" safe: "Could have been bad!" / "Lucky again!" / "Not shooting!" another ball please: "Hey! The course is over here!" / "Hey, don't mind me!" / "Hit again now!" unplayable: "I don't have a microscope!" / "Is that necessary" / "You are done for!"</p>

## Simon

<p class="line">Tree: after the swing -&gt; after the camera change -&gt; lands on the green</p>
<p class="line" style="margin-left:1em">"Smashing good!" [cup-in 3, bad/OB/water 3, normal 3]</p>
<p class="line" style="margin-left:3em">"That's a Knuckles!" [cup-in 3, bad/OB/water 3, normal 3]</p>
<p class="line" style="margin-left:5em">"Cheerio!" -&gt; undecided [cup-in 3, normal 3]</p>
<p class="line" style="margin-left:1em">"This is a cause for celebration" [cup-in 2, bad/OB/water 2, normal 2]</p>
<p class="line" style="margin-left:3em">"Bye George, I think he's got it" [cup-in 2, bad/OB/water 2]</p>
<p class="line" style="margin-left:5em">"Cheerio!" -&gt; IN [cup-in 2]</p>
<p class="line" style="margin-left:3em">"Watch out!" -&gt; not going in [normal 2]</p>
<p class="line" style="margin-left:1em">"You are quite powerful" [cup-in 1, bad/OB/water 1, normal 1]</p>
<p class="line" style="margin-left:3em">"Poor!" -&gt; IN [cup-in 1]</p>
<p class="line" style="margin-left:3em">"That ball has eyes" -&gt; not going in [bad/OB/water 1, normal 1]</p>

<p class="line">Sometimes the line after the swing is one of these instead (the rest goes the same way):</p>
<p class="line" style="margin-left:1em">"You are a mcooth" -&gt; IN [cup-in 2, cup-in 3]</p>
<p class="line" style="margin-left:1em">"I break wind in your general direction" [cup-in 1, bad/OB/water 1, normal 1] "Poor!" -&gt; IN [cup-in 1]</p>
<p class="line" style="margin-left:3em">"That ball has eyes" -&gt; not going in [bad/OB/water 1, normal 1]</p>
<p class="line" style="margin-left:1em">"You are uncouth" -&gt; not going in [bad/OB/water 2, bad/OB/water 3, normal 2, normal 3]</p>

<p class="line">Other moments that give the result away:</p>
<p class="line" style="margin-left:1em">nice touch: "The cup won't come to the ball" -&gt; going in OR OB/water/bad [cup-in 2, bad/OB/water 2] (also said by other banks as: putt stops short) "Fore!": "That ball has eyes" -&gt; guaranteed IN [cup-in 1] (also said by other banks as: second line) "Fore!": "Watch out!" -&gt; going in OR OB/water/bad [cup-in 2, bad/OB/water 2] (also said by other banks as: second line) as it goes in: "Good shot!" / "No putt needed!" / "Shibaru!"</p>

<p class="line">OB / water hazard (bad-shot bank):</p>
<p class="line" style="margin-left:1em">OB: "I can't go back in that mess" / "I still have prickers in my ankles" / "Sure, don't mind me" water hazard: "I didn't bring my flippers" / "I didn't bring my suit" / "I thought you'd never do it" safe: "Oh, thank you, sir" / "Should I be concerned" / "You're testing my patience" another ball please: "Do you have any boots" / "My feet are already wet" / "Try that again" unplayable: "I'll get the shovel" / "I'm afraid it's quite lost" / "You're in a heap of trouble"</p>

## Sophie

<p class="line">Tree: after the swing -&gt; after the camera change -&gt; lands on the green</p>
<p class="line" style="margin-left:1em">"There's nothing you can't do" [cup-in 2, bad/OB/water 2]</p>
<p class="line" style="margin-left:3em">"I know where it's going!" [cup-in 2, bad/OB/water 2]</p>
<p class="line" style="margin-left:5em">"Can I dust your nose" -&gt; IN [cup-in 2]</p>
<p class="line" style="margin-left:1em">"Good shot!" [cup-in 3, bad/OB/water 3, normal 2]</p>
<p class="line" style="margin-left:3em">"I have a little surprise for you" [cup-in 3, bad/OB/water 3]</p>
<p class="line" style="margin-left:5em">"I'm so proud!" -&gt; IN [cup-in 3]</p>
<p class="line" style="margin-left:3em">"I know where it's going!" -&gt; not going in [normal 2]</p>
<p class="line" style="margin-left:1em">"Stop staring and stop playing!" [cup-in 1, normal 1]</p>
<p class="line" style="margin-left:3em">"The pin awaits" [cup-in 1, normal 1]</p>
<p class="line" style="margin-left:5em">"I'll go shopping for you!" -&gt; undecided [cup-in 1, normal 1]</p>
<p class="line" style="margin-left:1em">"Oui oui!" -&gt; not going in [normal 3]</p>
<p class="line" style="margin-left:1em">"I am so proud of you!" -&gt; OB/water/bad shot [bad/OB/water 1]</p>

<p class="line">Sometimes the line after the swing is one of these instead (the rest goes the same way):</p>
<p class="line" style="margin-left:1em">"I am so proud of you!" -&gt; IN [cup-in 1]</p>
<p class="line" style="margin-left:1em">"Eyes on the course!" [cup-in 2, cup-in 3, bad/OB/water 2, bad/OB/water 3, normal 2, normal 3] "I have a little surprise for you" [cup-in 3, bad/OB/water 3, normal 3] "I'm so proud!" -&gt; undecided [cup-in 3, normal 3]</p>
<p class="line" style="margin-left:3em">"I know where it's going!" [cup-in 2, bad/OB/water 2, normal 2]</p>
<p class="line" style="margin-left:5em">"Can I dust your nose" -&gt; undecided [cup-in 2, normal 2]</p>
<p class="line" style="margin-left:1em">"There's nothing you can't do" -&gt; not going in [normal 1]</p>
<p class="line" style="margin-left:1em">"Stop staring and stop playing!" -&gt; OB/water/bad shot [bad/OB/water 1]</p>

<p class="line">Other moments that give the result away:</p>
<p class="line" style="margin-left:1em">rolling toward the hole: "KICK IN THAT!" -&gt; guaranteed IN [cup-in 2]</p>
<p class="line" style="margin-left:1em">hits the top of the flag*: "Wow!" -&gt; going in OR OB/water/bad [cup-in 1, bad/OB/water 1] (also said by other banks as: nice approach*, swirl / big surprise) "Whoa!/Oops!": "BIAH!" -&gt; guaranteed IN [cup-in 1] (also said by other banks as: light joy) as it goes in: "It went in!" / "Nice ship!" / "Surprise!"</p>

<p class="line">OB / water hazard (bad-shot bank):</p>
<p class="line" style="margin-left:1em">OB: "Do I have to get that" / "I am so sorry, my dear" / "My perfect face!" water hazard: "I'm going to get all wet" / "Let me get my swimsuit" / "Splash it!" safe: "I say a little prayer for you" / "Oh, Krammy!" / "You are up to no good!" another ball please: "Is your trigger finger hurting" / "Oh thank you!" / "another oopsie" unplayable: "Forget that one!" / "I dread the next shot" / "I'll move it when they're not looking"</p>

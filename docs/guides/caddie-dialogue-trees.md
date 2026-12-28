# Caddie dialogue trees

~~~~text
Caddie dialogue trees on a long shot - Hot Shots Golf Fore!
WORK IN PROGRESS - this file may contain inaccuracies. Corrections are welcome in #hsgf-archive.
Built from the game's own event table (GAME.BIN VA 0x6911F0) and the labelled caddie lines.

How it works: the moment you hit the ball the game already knows the result and picks one of three
line banks - cup-in (the ball will go in), normal, or bad shot (OB / water / bad). Each bank has 3 sets.
The caddie says a line after the swing (sometimes an alternative one, e.g. Kayla's "I'm in a beauty
pageant!"), a second line after the camera change, then a line when the ball lands on the green.
The "lands on the green" line never plays after a bad shot - the OB / water lines take over instead.

IN / guaranteed IN = only the cup-in bank says it there.
"going in OR OB/water/bad" = only the cup-in and bad-shot banks say it there.
[..] = which bank and set (1-3) produces that line.
Moment names marked * were confirmed against a fan-made YouTube playlist of caddie lines; the others
are worked out from what the lines say.

==========================================================================
Amy
==========================================================================
Tree: after the swing -> after the camera change -> lands on the green
  "Please go in"  ->  IN   [cup-in 2]
  "Nice shot!"   [cup-in 1, normal 1]
      "That's a healthy shot"   [cup-in 1, normal 1]
          "Your stat!"  ->  undecided   [cup-in 1, normal 1]
  "That's a clean bill of health"   [cup-in 3, normal 3]
      "It's heading for the hole!"  ->  IN   [cup-in 3]
      "Pin to win!"  ->  not going in   [normal 3]
  "You get a lollipop"  ->  not going in   [bad/OB/water 2, normal 2]
  "It's those vitamins"  ->  OB/water/bad shot   [bad/OB/water 3]
  "You have poorly connected freckles"  ->  OB/water/bad shot   [bad/OB/water 1]

Sometimes the line after the swing is one of these instead (the rest goes the same way):
  "I bet your blood never clots"   [cup-in 2, bad/OB/water 2, bad/OB/water 3, normal 2]
      "You get a lollipop"  ->  IN   [cup-in 2]
      "Please go in"  ->  not going in   [bad/OB/water 2, normal 2]
      "Pin to win!"  ->  OB/water/bad shot   [bad/OB/water 3]
  "You have poorly connected freckles"   [cup-in 1, cup-in 3, normal 1, normal 3]
      "It's heading for the hole!"  ->  IN   [cup-in 3]
      "That's a healthy shot"   [cup-in 1, normal 1]
          "Your stat!"  ->  undecided   [cup-in 1, normal 1]
      "Pin to win!"  ->  not going in   [normal 3]
  "Nice shot!"  ->  OB/water/bad shot   [bad/OB/water 1]

Other moments that give the result away:
  swirl / big surprise:  "For everyone!"  ->  guaranteed IN   [cup-in 2]   (also said by other banks as: "Fore!")
  "Whoa!/Oops!":         "The next one's a gimme"  ->  guaranteed IN   [cup-in 2]   (also said by other banks as: nice touch)
  nice touch:            "You okay"  ->  guaranteed IN   [cup-in 2]   (also said by other banks as: "Whoa!/Oops!")
  ball nearly hits the caddie*: "HIT DRAMA!"  ->  guaranteed IN   [cup-in 3]
  "Fore!":               "Goodness!"  ->  guaranteed IN   [cup-in 2]   (also said by other banks as: swirl / big surprise)
  as it goes in:         "Good health!" / "In the pocket!" / "Wow!"

OB / water hazard (bad-shot bank):
  OB:                    "Here, have some rubber gloves" / "That's okay, I'll get it" / "You're just having a bad day"
  water hazard:          "Here on your own here" / "I'm not getting that" / "Splashdown!"
  safe:                  "Here's another ball" / "Whew!" / "You got lucky"
  another ball please:   "Let's try that again" / "Too close!" / "What's that on your neck"
  unplayable:            "Time for a sponge bath" / "You can't play that one" / "You should let it go"

==========================================================================
Bertha
==========================================================================
Tree: after the swing -> after the camera change -> lands on the green
  "Give me some sugar!"  ->  IN   [cup-in 3]
  "Nice shot!"   [cup-in 1, bad/OB/water 3, normal 3]
      "Don't overshoot it!"  ->  IN   [cup-in 1]
      "Keep rolling, baby!"  ->  not going in   [bad/OB/water 3, normal 3]
  "You are too cute!"   [cup-in 2, bad/OB/water 1, normal 1]
      "It's gonna hit that pin!"   [cup-in 2, bad/OB/water 1, normal 1]
          "Praise the Lord!"  ->  IN   [cup-in 2]
          "Unstoppable!"  ->  not going in   [normal 1]
  "I'll cook you sausages!"  ->  not going in   [bad/OB/water 2, normal 2]

Sometimes the line after the swing is one of these instead (the rest goes the same way):
  "Tofu Freak!"   [cup-in 1, cup-in 3, bad/OB/water 1, bad/OB/water 3, normal 1, normal 3]
      "Don't overshoot it!"  ->  IN   [cup-in 1]
      "Keep rolling, baby!"   [cup-in 3, bad/OB/water 3, normal 3]
          "Unstoppable!"  ->  undecided   [cup-in 3, normal 3]
      "It's gonna hit that pin!"  ->  not going in   [bad/OB/water 1, normal 1]
  "You're too skinny!"   [cup-in 2, bad/OB/water 2, normal 2]
      "It's gonna hit that pin!"  ->  IN   [cup-in 2]
      "Don't overshoot it!"  ->  not going in   [bad/OB/water 2, normal 2]

Other moments that give the result away:
  swirl / big surprise:  "Mm-hmm"  ->  guaranteed IN   [cup-in 3]
  light joy:             "You know it!"  ->  guaranteed IN   [cup-in 3]
  "Go in!":              "It's going!"  ->  guaranteed IN   [cup-in 3]
  "Fore!":               "Aye aye aye!"  ->  guaranteed IN   [cup-in 3]
  as it goes in:         "Oh honey!" / "Oi!" / "Perfect!"

OB / water hazard (bad-shot bank):
  OB:                    "I've never been in there before" / "Is that a restaurant over there" / "Why you go and do a thing like that"
  water hazard:          "I don't float!" / "I'm not going in there!" / "You crazy!"
  safe:                  "Heaven's on our side!" / "Oh thank goodness" / "Sife!"
  another ball please:   "Guess I'll fetch it" / "Hit again, please!" / "You want a couple of candy balls"
  unplayable:            "Oh shoot, I didn't bring the glasses!" / "Oh, how did this look like trouble" / "That's unplayable"

==========================================================================
Clank
==========================================================================
Tree: after the swing -> after the camera change -> lands on the green
  "That got my circuits buzzing"   [cup-in 2, bad/OB/water 2]
      "The ball has an optimal trajectory"   [cup-in 2, bad/OB/water 2]
          "You are highly proficient"  ->  IN   [cup-in 2]
  "Good shot!"   [cup-in 3, bad/OB/water 3, normal 3]
      "Well done!"   [cup-in 3, bad/OB/water 3, normal 3]
          "You are highly proficient"  ->  undecided   [cup-in 3, normal 3]
  "Not bad"   [cup-in 1, normal 2]
      "Right on target"  ->  IN   [cup-in 1]
      "The ball has an optimal trajectory"  ->  not going in   [normal 2]
  "Not bad for an organic life form"  ->  not going in   [bad/OB/water 1, normal 1]

Sometimes the line after the swing is one of these instead (the rest goes the same way):
  "Organic life forms have no game"   [cup-in 2, cup-in 3, bad/OB/water 3, normal 3]
      "The ball has an optimal trajectory"  ->  IN   [cup-in 2]
      "Well done!"   [cup-in 3, bad/OB/water 3, normal 3]
          "You are highly proficient"  ->  undecided   [cup-in 3, normal 3]
  "You have ears like a florana dung beaver"   [cup-in 1, bad/OB/water 1, bad/OB/water 2, normal 1, normal 2]
      "Right on target"   [cup-in 1, bad/OB/water 1, normal 1]
          "We should hang out more!"  ->  undecided   [cup-in 1, normal 1]
      "The ball has an optimal trajectory"  ->  not going in   [bad/OB/water 2, normal 2]

  as it goes in:         "Nice!" / "There it is!"

OB / water hazard (bad-shot bank):
  OB:                    "Check please" / "Oh no!" / "Out of bounds"
  water hazard:          "I am afraid my circuits are not waterproof" / "I hate ducks"
  safe:                  "Disengaging Remote Control Device" / "Nice save!"
  another ball please:   "Again, please" / "I would sigh if I could" / "Is this your first time playing"
  unplayable:            "I will get my shower attachment" / "This does not look good" / "You are going to need a tractor beam"

==========================================================================
Daxter
==========================================================================
Tree: after the swing -> after the camera change -> lands on the green
  "Right between the eyes!"   [cup-in 2, bad/OB/water 2, normal 2]
      "That thing's got Sona!"   [cup-in 2, bad/OB/water 2, normal 2]
          "Ta-da!"  ->  IN   [cup-in 2]
          "Shazam!"  ->  not going in   [normal 2]
  "Stylin'!"   [cup-in 3, bad/OB/water 3, normal 3]
      "Come on, my thing!"   [cup-in 3, bad/OB/water 3, normal 3]
          "Shazam!"  ->  IN   [cup-in 3]
          "Ta-da!"  ->  not going in   [normal 3]
  "That's the ticket!"   [cup-in 1, bad/OB/water 1, normal 1]
      "I can't watch!"   [cup-in 1, bad/OB/water 1, normal 1]
          "Shazam!"  ->  undecided   [cup-in 1, normal 1]

Sometimes the line after the swing is one of these instead (the rest goes the same way):
  "Maybe someday you'll be a hero like me, maybe"   [cup-in 1, bad/OB/water 1, normal 1]
      "I can't watch!"   [cup-in 1, bad/OB/water 1, normal 1]
          "Shazam!"  ->  undecided   [cup-in 1, normal 1]
  "Talk to the tail, buddy!"   [cup-in 2, cup-in 3, bad/OB/water 2, bad/OB/water 3, normal 2, normal 3]
      "Come on, my thing!"   [cup-in 3, bad/OB/water 3, normal 3]
          "Shazam!"  ->  IN   [cup-in 3]
          "Ta-da!"  ->  not going in   [normal 3]
      "That thing's got Sona!"   [cup-in 2, bad/OB/water 2, normal 2]
          "Ta-da!"  ->  IN   [cup-in 2]
          "Shazam!"  ->  not going in   [normal 2]

Other moments that give the result away:
  "Whoa!/Oops!":         "SHIT!"  ->  guaranteed IN   [cup-in 1]
  as it goes in:         "Crazy!" / "Gift-tastic!" / "Wowie!"

OB / water hazard (bad-shot bank):
  OB:                    "I suppose you want me to get it!" / "Nice shot, Nat!" / "Rough riding, are we"
  water hazard:          "Do I look like a fish to you" / "H2O NO!" / "Note to self, balls don't swim!"
  safe:                  "Making a run for the border" / "My precursor power is kept it in!" / "Sheesh, you like living dangerously!"
  another ball please:   "Smack it again!" / "Swing away!" / "You've been in the sun too long!"
  unplayable:            "If you can hit this, you can hit me!" / "Let's just let the gopher hit it" / "You really like to live dangerously!"

==========================================================================
Greg
==========================================================================
Tree: after the swing -> after the camera change -> lands on the green
  "Blimey!"   [cup-in 2, bad/OB/water 2, normal 2]
      "Be the ball!"  ->  IN   [cup-in 2]
      "Picture it going in!"  ->  not going in   [bad/OB/water 2, normal 2]
  "Nice shot!"   [cup-in 1, bad/OB/water 1, normal 1]
      "Will it in"   [cup-in 1, bad/OB/water 1, normal 1]
          "You're a pro!"  ->  undecided   [cup-in 1, normal 1]
  "Roger that one!"   [cup-in 3, normal 3]
      "Keep rolling, mama!"  ->  IN   [cup-in 3]
      "Be the ball!"  ->  not going in   [normal 3]
  "My toes curled!"  ->  OB/water/bad shot   [bad/OB/water 3]

Sometimes the line after the swing is one of these instead (the rest goes the same way):
  "You're weak"   [cup-in 1, cup-in 2, cup-in 3, bad/OB/water 1, normal 1, normal 3]
      "Keep rolling, mama!"  ->  IN   [cup-in 3]
      "Be the ball!"   [cup-in 2, normal 3]
          "You're a pro!"  ->  undecided   [cup-in 2, normal 3]
      "Will it in"   [cup-in 1, bad/OB/water 1, normal 1]
          "You're a pro!"  ->  undecided   [cup-in 1, normal 1]
  "You lazy-eyed mongrel!"  ->  not going in   [bad/OB/water 2, normal 2]
  "You couldn't raise a monkey!"  ->  OB/water/bad shot   [bad/OB/water 3]

Other moments that give the result away:
  rolling toward the hole: "KICK UP ALICE!"  ->  guaranteed IN   [cup-in 3]
  hits the top of the flag*: "Oh, man!"  ->  going in OR OB/water/bad   [cup-in 3, bad/OB/water 3]
  "Whoa!/Oops!":         "What's that"  ->  going in OR OB/water/bad   [cup-in 3, bad/OB/water 3]
  light joy:             "Interesting"  ->  going in OR OB/water/bad   [cup-in 2, bad/OB/water 2]
  as it goes in:         "Amazing!" / "Great ship!" / "IT'S IN!"

OB / water hazard (bad-shot bank):
  OB:                    "Are you tanking on purpose" / "There's a bitter manure there!" / "Tryin' to lose your tour card!"
  water hazard:          "Fun with plankton!" / "Got a towel" / "Swim for it!"
  safe:                  "Nice save!" / "That's only why!" / "You got lucky!"
  another ball please:   "I've had more fun at a funeral!" / "It's called fairways and greens" / "Run the tractor over me!"
  unplayable:            "It's a worm feast!" / "This is the part where you scream"

==========================================================================
Kayla
==========================================================================
Tree: after the swing -> after the camera change -> lands on the green
  "Good one, Captain!"  ->  IN   [cup-in 2]
  "Go, golf ball!"   [cup-in 3, bad/OB/water 3, normal 3]
      "Are you a vegetarian"   [cup-in 3, bad/OB/water 3, normal 3]
          "You dress like a Martian!"  ->  IN   [cup-in 3]
          "I like your style!"  ->  not going in   [normal 3]
  "Hit that pin!"   [cup-in 1, bad/OB/water 1, normal 1]
      "Is that a prank"   [cup-in 1, bad/OB/water 1, normal 1]
          "You're better than the zoo!"  ->  undecided   [cup-in 1, normal 1]
  "Are you trying to ditch me"  ->  not going in   [bad/OB/water 2, normal 2]

Sometimes the line after the swing is one of these instead (the rest goes the same way):
  "I golf better than you"  ->  IN   [cup-in 2]
  "I'm in a beauty pageant!"   [cup-in 3, bad/OB/water 3]
      "Are you a vegetarian"   [cup-in 3, bad/OB/water 3]
          "You dress like a Martian!"  ->  IN   [cup-in 3]
  "Yummy hamburger!"   [cup-in 1, bad/OB/water 1, normal 1]
      "Is that a prank"   [cup-in 1, bad/OB/water 1, normal 1]
          "You're better than the zoo!"  ->  undecided   [cup-in 1, normal 1]
  "All thanks to me!"  ->  not going in   [normal 3]
  "Good one, Captain!"  ->  not going in   [bad/OB/water 2, normal 2]

  as it goes in:         "HOLY!" / "Huh" / "Super!"

OB / water hazard (bad-shot bank):
  OB:                    "Holy smokes!" / "I don't wanna go in there" / "Why are you doing that"
  water hazard:          "No surrender!" / "Rubber Ducky!" / "That's real bad!"
  safe:                  "I woulda spanked you!" / "Too close for comfort!" / "You're lucky!"
  another ball please:   "It's not fair" / "MOMMY!" / "Wanna have a thumb war"
  unplayable:            "You're in trouble!"

==========================================================================
Kaz
==========================================================================
Tree: after the swing -> after the camera change -> lands on the green
  "That's the ticket!"   [cup-in 2, bad/OB/water 2, normal 2]
      "Destroy the flag!"   [cup-in 2, bad/OB/water 2, normal 2]
          "You rock!"  ->  IN   [cup-in 2]
          "Out of way!"  ->  not going in   [normal 2]
  "That's why you listen to me!"   [cup-in 1, bad/OB/water 1, normal 1]
      "GO BALL!"   [cup-in 1, normal 1]
          "You rock!"  ->  undecided   [cup-in 1, normal 1]
      "GABAL!"  ->  OB/water/bad shot   [bad/OB/water 1]
  "Why does he scream"   [cup-in 3, bad/OB/water 3, normal 3]
      "GET SHOT!"   [cup-in 3, normal 3]
          "Out of the way!"  ->  IN   [cup-in 3]
          "Out of way!"  ->  not going in   [normal 3]
      "Great shot!"  ->  OB/water/bad shot   [bad/OB/water 3]

Sometimes the line after the swing is one of these instead (the rest goes the same way):
  "I feel sorry for your parents"   [cup-in 3, bad/OB/water 2, bad/OB/water 3, normal 3]
      "GET SHOT!"   [cup-in 3, normal 3]
          "Out of the way!"  ->  IN   [cup-in 3]
          "Out of way!"  ->  not going in   [normal 3]
      "Destroy the flag!"  ->  OB/water/bad shot   [bad/OB/water 2]
      "Great shot!"  ->  OB/water/bad shot   [bad/OB/water 3]
  "Let's thumb wrestle!"   [cup-in 1, cup-in 2, bad/OB/water 1, normal 1, normal 2]
      "Destroy the flag!"   [cup-in 2, normal 2]
          "You rock!"  ->  IN   [cup-in 2]
          "Out of way!"  ->  not going in   [normal 2]
      "GO BALL!"   [cup-in 1, normal 1]
          "You rock!"  ->  undecided   [cup-in 1, normal 1]
      "GABAL!"  ->  OB/water/bad shot   [bad/OB/water 1]

Other moments that give the result away:
  swirl / big surprise:  "Bonzai!"  ->  guaranteed IN   [cup-in 1]
  swirl / big surprise:  "Holy Tofu!"  ->  guaranteed IN   [cup-in 2]
  swirl / big surprise:  "Let me shock!"  ->  going in OR OB/water/bad   [cup-in 3, bad/OB/water 3]   (also said by other banks as: hits the top of the flag*)
  hits the top of the flag*: "TEN-A-B-R-E-G-O-D!"  ->  guaranteed IN   [cup-in 3]   (also said by other banks as: nice on (on the green)*)
  "Go in!":              "GO BUNG GO!"  ->  guaranteed IN   [cup-in 1]
  "Go in!":              "KEEP ROLLING!"  ->  guaranteed IN   [cup-in 3]
  nice touch:            "So cross in yet!"  ->  going in OR OB/water/bad   [cup-in 1, bad/OB/water 1]
  as it goes in:         "Funkydance!" / "In the hole!" / "You owe that!"

OB / water hazard (bad-shot bank):
  OB:                    "Go home!" / "You don't deserve to be here!" / "You just lost another sponsor!"
  water hazard:          "I can't swim!" / "What are you a duck" / "You only have two balls left"
  safe:                  "Could have been bad!" / "Lucky again!" / "Not shooting!"
  another ball please:   "Hey! The course is over here!" / "Hey, don't mind me!" / "Hit again now!"
  unplayable:            "I don't have a microscope!" / "Is that necessary" / "You are done for!"

==========================================================================
Simon
==========================================================================
Tree: after the swing -> after the camera change -> lands on the green
  "Smashing good!"   [cup-in 3, bad/OB/water 3, normal 3]
      "That's a Knuckles!"   [cup-in 3, bad/OB/water 3, normal 3]
          "Cheerio!"  ->  undecided   [cup-in 3, normal 3]
  "This is a cause for celebration"   [cup-in 2, bad/OB/water 2, normal 2]
      "Bye George, I think he's got it"   [cup-in 2, bad/OB/water 2]
          "Cheerio!"  ->  IN   [cup-in 2]
      "Watch out!"  ->  not going in   [normal 2]
  "You are quite powerful"   [cup-in 1, bad/OB/water 1, normal 1]
      "Poor!"  ->  IN   [cup-in 1]
      "That ball has eyes"  ->  not going in   [bad/OB/water 1, normal 1]

Sometimes the line after the swing is one of these instead (the rest goes the same way):
  "You are a mcooth"  ->  IN   [cup-in 2, cup-in 3]
  "I break wind in your general direction"   [cup-in 1, bad/OB/water 1, normal 1]
      "Poor!"  ->  IN   [cup-in 1]
      "That ball has eyes"  ->  not going in   [bad/OB/water 1, normal 1]
  "You are uncouth"  ->  not going in   [bad/OB/water 2, bad/OB/water 3, normal 2, normal 3]

Other moments that give the result away:
  nice touch:            "The cup won't come to the ball"  ->  going in OR OB/water/bad   [cup-in 2, bad/OB/water 2]   (also said by other banks as: putt stops short)
  "Fore!":               "That ball has eyes"  ->  guaranteed IN   [cup-in 1]   (also said by other banks as: second line)
  "Fore!":               "Watch out!"  ->  going in OR OB/water/bad   [cup-in 2, bad/OB/water 2]   (also said by other banks as: second line)
  as it goes in:         "Good shot!" / "No putt needed!" / "Shibaru!"

OB / water hazard (bad-shot bank):
  OB:                    "I can't go back in that mess" / "I still have prickers in my ankles" / "Sure, don't mind me"
  water hazard:          "I didn't bring my flippers" / "I didn't bring my suit" / "I thought you'd never do it"
  safe:                  "Oh, thank you, sir" / "Should I be concerned" / "You're testing my patience"
  another ball please:   "Do you have any boots" / "My feet are already wet" / "Try that again"
  unplayable:            "I'll get the shovel" / "I'm afraid it's quite lost" / "You're in a heap of trouble"

==========================================================================
Sophie
==========================================================================
Tree: after the swing -> after the camera change -> lands on the green
  "There's nothing you can't do"   [cup-in 2, bad/OB/water 2]
      "I know where it's going!"   [cup-in 2, bad/OB/water 2]
          "Can I dust your nose"  ->  IN   [cup-in 2]
  "Good shot!"   [cup-in 3, bad/OB/water 3, normal 2]
      "I have a little surprise for you"   [cup-in 3, bad/OB/water 3]
          "I'm so proud!"  ->  IN   [cup-in 3]
      "I know where it's going!"  ->  not going in   [normal 2]
  "Stop staring and stop playing!"   [cup-in 1, normal 1]
      "The pin awaits"   [cup-in 1, normal 1]
          "I'll go shopping for you!"  ->  undecided   [cup-in 1, normal 1]
  "Oui oui!"  ->  not going in   [normal 3]
  "I am so proud of you!"  ->  OB/water/bad shot   [bad/OB/water 1]

Sometimes the line after the swing is one of these instead (the rest goes the same way):
  "I am so proud of you!"  ->  IN   [cup-in 1]
  "Eyes on the course!"   [cup-in 2, cup-in 3, bad/OB/water 2, bad/OB/water 3, normal 2, normal 3]
      "I have a little surprise for you"   [cup-in 3, bad/OB/water 3, normal 3]
          "I'm so proud!"  ->  undecided   [cup-in 3, normal 3]
      "I know where it's going!"   [cup-in 2, bad/OB/water 2, normal 2]
          "Can I dust your nose"  ->  undecided   [cup-in 2, normal 2]
  "There's nothing you can't do"  ->  not going in   [normal 1]
  "Stop staring and stop playing!"  ->  OB/water/bad shot   [bad/OB/water 1]

Other moments that give the result away:
  rolling toward the hole: "KICK IN THAT!"  ->  guaranteed IN   [cup-in 2]
  hits the top of the flag*: "Wow!"  ->  going in OR OB/water/bad   [cup-in 1, bad/OB/water 1]   (also said by other banks as: nice approach*, swirl / big surprise)
  "Whoa!/Oops!":         "BIAH!"  ->  guaranteed IN   [cup-in 1]   (also said by other banks as: light joy)
  as it goes in:         "It went in!" / "Nice ship!" / "Surprise!"

OB / water hazard (bad-shot bank):
  OB:                    "Do I have to get that" / "I am so sorry, my dear" / "My perfect face!"
  water hazard:          "I'm going to get all wet" / "Let me get my swimsuit" / "Splash it!"
  safe:                  "I say a little prayer for you" / "Oh, Krammy!" / "You are up to no good!"
  another ball please:   "Is your trigger finger hurting" / "Oh thank you!" / "another oopsie"
  unplayable:            "Forget that one!" / "I dread the next shot" / "I'll move it when they're not looking"
~~~~

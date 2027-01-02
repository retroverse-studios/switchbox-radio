# News items: the Life games, the labs, Sparrow 2600 and Last Lamp Down

Twenty-seven news items, three for each of nine games: Still Life, B3/S23, Agar, Hands-on AI Lab, Hands-on Security Lab, Hands-on Algorithms Lab, Hands-on CA Lab, Sparrow 2600 and Last Lamp Down. Written on 2027-01-02. Every fact a script uses was checked against the file named under it. The Life games and the labs have few named places, so their datelines are the well, the jar, a board, or a lab's island, region or room, as each game names them. The labs teach ideas that real people found, and no item names those people. Sparrow 2600 has no playable game yet, so its items say only what is built or worked out in its files.

---

## news-401 · A T on the floor of the well

- **Game:** Still Life
- **Kind:** news item, about 14 seconds
- **Show:** any hosted show
- **Voices:** NEWS
- **Facts:**
  - "A T boils for sixty-five and leaves a mess ten cells wide." (`still-life/MANUAL.md`, section 2, "The rule").
  - On the floor, a T "Boils for 65 generations, spreads ten cells wide and ten high" (`still-life/BRIEF.md`, the table of pieces before "How a game is lost and scored").
  - "Keep the T away from your garden, or drop it somewhere you want cleared." (`still-life/MANUAL.md`, section 16, "Things to try").

```
NEWS: The well. A T-shaped piece landed on the floor this morning and boiled for sixty-five generations, leaving a mess ten cells wide. Players with a garden are advised to keep the T well away from it, or drop it somewhere they want cleared.
```

## news-402 · Glider lands in the right-hand well

- **Game:** Still Life
- **Kind:** news item, about 14 seconds
- **Show:** any hosted show
- **Voices:** NEWS
- **Facts** (all from `still-life/MANUAL.md`, section 17, "Two players: the duel"):
  - Every four points fills a cell of the meter; all ten, forty points, sends an attack. The first two attacks of every three are gliders.
  - A glider lands in a top corner of the rival's well, the corner away from most of their cells, and heads diagonally down towards them. GLIDER! shows under the well it lands in, and the screen turns red.
  - When it hits their shapes it usually wrecks them.

```
NEWS: The duel. Forty points scored in the left-hand well have sent a glider across. It landed in a top corner of the right-hand well, the one away from most of its cells, and is heading diagonally down towards them. The screen has turned red.
```

## news-403 · Careless players top out in under a minute

- **Game:** Still Life
- **Kind:** news item, about 13 seconds
- **Show:** any hosted show
- **Voices:** NEWS
- **Facts** (all from `still-life/BRIEF.md`, "How a game is lost and scored"):
  - The rule was played in Python, in a well 12 wide and 18 high.
  - Careless, dropping pieces anywhere: the well fills in about 16 to 21 pieces. A beginner tops out in under a minute.
  - Careful, looking one piece ahead for the lowest result: never lost in 300 pieces.

```
NEWS: The well. Early trials of Still Life found that a careless player, dropping pieces anywhere, fills the well in sixteen to twenty-one pieces. A careful player, looking one piece ahead, had not lost after three hundred.
```

## news-404 · Diehard leaves nothing behind

- **Game:** B3/S23
- **Kind:** news item, about 12 seconds
- **Show:** any hosted show
- **Voices:** NEWS
- **Facts:**
  - The 96 by 80 game's patterns include DIEHARD: "Seven cells that last 130 generations, and then nothing is left" (`b3s23/games/04-b3s23-hires/MANUAL.md`, section 5, "Life on 96 by 80").
  - The top of the screen shows the pattern's name and the number of generations so far (the same section).

```
NEWS: The ninety-six by eighty grid. A pattern of seven cells called Diehard lasted one hundred and thirty generations this afternoon, and then nothing at all was left. The count at the top of the screen kept going.
```

## news-405 · Four colours, and nobody playing

- **Game:** B3/S23
- **Kind:** news item, about 14 seconds
- **Show:** any hosted show
- **Voices:** NEWS
- **Facts** (all from `b3s23/games/04-b3s23-hires/MANUAL.md`):
  - QUAD: red, blue, green and yellow, a corner each. A colour with no cells is the console's. "Place nothing and the console plays all four colours." (section 8, "Four colours").
  - 240 generations take a minute and a half (section 8).
  - "In QUAD, place nothing and press RESET. Four consoles play each other, and you can pick a colour to cheer for." (section 13, "Things to try").

```
NEWS: The four-colour board. Nobody placed a cell this evening, so the console took all four corners, red, blue, green and yellow, and played itself. A match runs two hundred and forty generations, about a minute and a half. Pick a colour to cheer for.
```

## news-406 · Cells change sides on the duel board

- **Game:** B3/S23
- **Kind:** news item, about 14 seconds
- **Show:** any hosted show
- **Voices:** NEWS
- **Facts** (all from `b3s23/games/04-b3s23-hires/MANUAL.md`, section 7, "Red v Blue"):
  - Two colours share a board of 16 by 20 cells. "When a cell is born, it takes the colour that most of its three parents have. So your cells can give birth to more of yours, or be turned to the other side's use."
  - "Every 32 generations, a player who still has cells earns another drop, up to 9."

```
NEWS: The duel board. On B three S twenty-three's two-colour board, a newborn cell takes the colour most of its three parents have, so a player's cells can be turned to the other side's use. Every thirty-two generations, a colour still alive earns another drop.
```

## news-407 · A spore leaves the jar

- **Game:** Agar
- **Kind:** news item, about 14 seconds
- **Show:** any hosted show
- **Voices:** NEWS
- **Facts:**
  - A glider that climbs through the neck and out of the mouth leaves as a spore. One that leaves while the moss is content scores; one that leaves while it is asleep or boiling is lost (`agar/BRIEF.md`, "How it could work", "Spores").
  - Built on the cartridge: spores, mood and the lid (`agar/docs/01-spec.md`, milestone M1, "Built and checked"). The spore is counted if the moss was content (the same file, the engine's jobs).
  - The lid closes the mouth. "Nothing leaves" (`agar/BRIEF.md`, "How it could work").

```
NEWS: The jar. A spore climbed through the neck and out of the mouth while the moss was content, so it counts. Keepers are reminded that a spore lost while the moss is asleep or boiling does not, and that with the lid on, nothing leaves.
```

## news-408 · Mites found in the second bottle

- **Game:** Agar
- **Kind:** news item, about 13 seconds
- **Show:** any hosted show
- **Voices:** NEWS
- **Facts:**
  - The cartridge starts on a shelf of two cultures: a moss that follows Life's rule and sends out spores, and moss with mites that eat it. Choose a bottle and it is poured into a jar (`agar/README.md`, status).
  - Moss and mites runs at about 1.3 generations a second left alone, against Life's 4 (`agar/docs/01-spec.md`, milestone M4).
  - The tools are water, trimming, the light, warmth and the lid (`agar/README.md`, status).

```
NEWS: The shelf. The second bottle holds moss with mites that eat it. Poured into a jar, it runs at a little over one generation a second, where plain moss manages four. Keepers have water, trimming, the light, warmth and the lid.
```

## news-409 · Moss left alone mostly sleeps

- **Game:** Agar
- **Kind:** news item, about 14 seconds
- **Show:** any hosted show
- **Voices:** NEWS
- **Facts** (all from `agar/BRIEF.md`, "What the Python version found"):
  - `sims/keeper.py` runs each kind from a random 6 by 6 spore: 30 runs of 1,500 generations, about six minutes of play each.
  - "Left alone, a moss sleeps and seldom dies. Life is asleep 66% of the time with nobody, and 86% of jars are still alive at the end."

```
NEWS: The jar. A keeper's trial for Agar found that moss left alone sleeps, and seldom dies. Over thirty runs, Life moss with nobody tending it was asleep two thirds of the time, and eighty-six jars in every hundred were still alive at the end.
```

## news-410 · Mouse finds the cheese in sixteen

- **Game:** Hands-on AI Lab
- **Kind:** news item, about 14 seconds
- **Show:** any hosted show
- **Voices:** NEWS
- **Facts** (all from `hands-on-ai-lab/MANUAL.md`):
  - Learning by trying is an island of the map, and Mouse in a maze is one of its rooms ("The islands").
  - Mouse in a maze: "Learning from reward alone. *Try:* the first run takes 620 steps. Watch the glow spread back from the cheese, run after run, until it goes straight there in 16." ("The rooms", "Learning by trying").

```
NEWS: Learning by trying. The mouse in the maze took six hundred and twenty steps to find the cheese on its first run. Run after run, a glow spread back from the cheese, and today it went straight there in sixteen, on reward alone.
```

## news-411 · Iced or hot settled at last

- **Game:** Hands-on AI Lab
- **Kind:** news item, about 14 seconds
- **Show:** any hosted show
- **Voices:** NEWS
- **Facts** (all from `hands-on-ai-lab/MANUAL.md`):
  - Iced or hot is a room on the island How a machine learns ("The islands").
  - "You like an iced drink on a hot day and a hot drink on a cold one. No single straight line can learn that. *Try:* run it with HIDDEN 0 and it stops at 3 of 4 right. Set HIDDEN to 2: in about 200 rounds it says SURE." ("The rooms", "How a machine learns").

```
NEWS: How a machine learns. A network learning that people want an iced drink on a hot day and a hot one on a cold day stuck at three right out of four. With its hidden knob at two, it said sure in about two hundred rounds.
```

## news-412 · Twelve small steps, one big error

- **Game:** Hands-on AI Lab
- **Kind:** news item, about 15 seconds
- **Show:** any hosted show
- **Voices:** NEWS
- **Facts:**
  - Twelve steps is a room on the island Words (`hands-on-ai-lab/MANUAL.md`, "The islands").
  - "Small errors compound, and a wrong answer does not look wrong. *Try:* twelve steps each 95% right: only 54 of 100 runs come out right, and the 46 wrong ones finish as tidily as the rest. One review at the end catches ten more; four spread through catch them all." (`hands-on-ai-lab/MANUAL.md`, "The rooms", "Words").

```
NEWS: Words. The Hands-on AI Lab ran a job of twelve steps, each right ninety-five times in a hundred. Only fifty-four runs in a hundred came out right, and the wrong ones looked as tidy as the rest. Four checks along the way caught them all.
```

## news-413 · Three attacks, thousands of alarms

- **Game:** Hands-on Security Lab
- **Kind:** news item, about 15 seconds
- **Show:** any hosted show
- **Voices:** NEWS
- **Facts** (all from `hands-on-security-lab/MANUAL.md`):
  - The Watchtower is the region about spotting them ("Getting started", "The map"). Detection Dial is its room (`hands-on-security-lab/docs/decisions.md`, the regions).
  - "Ten thousand events crossed the network today. Three were an attack." To catch all three, "The good detector raises 3,659 alerts to do it: one real one in every 1,220, and 30.5 analysts to read them." A queue one analyst can read lets two of the three attacks walk past (room 4, "Detection Dial").

```
NEWS: The Watchtower. Ten thousand events crossed the network today, and three were attacks. Catching all three raised three thousand six hundred and fifty-nine alerts, enough for thirty and a half people to read. A queue one person can read let two attacks walk past.
```

## news-414 · Same password, slower thief

- **Game:** Hands-on Security Lab
- **Kind:** news item, about 13 seconds
- **Show:** any hosted show
- **Voices:** NEWS
- **Facts:**
  - The Bureau is the region about keeping secrets (`hands-on-security-lab/MANUAL.md`, "Getting started"). Crack Time is its room (`hands-on-security-lab/docs/decisions.md`, the regions).
  - "Search for CAT kept as HASH: found in 8 seconds. Change KEPT AS to SLOW and search again. Same word, same console, and the speed falls from 230 guesses a second to 9." (`hands-on-security-lab/MANUAL.md`, room 2, "Crack Time").

```
NEWS: The Bureau. The password cat, kept as a plain hash, fell to the attacker in eight seconds this morning. Kept as a slow hash, the same word on the same console held the attacker to nine guesses a second, down from two hundred and thirty.
```

## news-415 · A rule nobody ever reached

- **Game:** Hands-on Security Lab
- **Kind:** news item, about 15 seconds
- **Show:** any hosted show
- **Voices:** NEWS
- **Facts:**
  - The Castle is the region about keeping them out (`hands-on-security-lab/MANUAL.md`, "Getting started"). Rule Order is one of its rooms (`hands-on-security-lab/docs/decisions.md`, the regions).
  - Six rules, five kinds of traffic. At the start three rules are never reached, "because a leftover rule that accepts ANYTHING sits above them. Nothing warned anybody." "Of the 720 orders these six rules can be in, 60 get all five right." (`hands-on-security-lab/MANUAL.md`, room 3, "Rule Order").

```
NEWS: The Castle. A firewall in the Hands-on Security Lab has a leftover rule that accepts anything, above three rules no traffic ever reached. Nothing warned anybody. Of the seven hundred and twenty orders its six rules can take, sixty get everything right.
```

## news-416 · One line beats four

- **Game:** Hands-on Algorithms Lab
- **Kind:** news item, about 15 seconds
- **Show:** any hosted show
- **Voices:** NEWS
- **Facts** (all from `hands-on-algorithms-lab/MANUAL.md`):
  - One queue or many is a room in the market ("The regions").
  - "The same shoppers come to two shops of four tills: one with a single line, one with a line at each till. ... The single line waits less, every day, though the shoppers in the other shop chose the shortest line. Then push up from 80% busy to 95%: everyone waits about three times as long." ("The rooms", "The market").

```
NEWS: The market. Two shops with four tills each served the same shoppers today. The shop with a single line waited less, though shoppers next door chose the shortest line. On a busier day, ninety-five in a hundred instead of eighty, everyone waited about three times as long.
```

## news-417 · Clash at the cloakroom

- **Game:** Hands-on Algorithms Lab
- **Kind:** news item, about 13 seconds
- **Show:** any hosted show
- **Voices:** NEWS
- **Facts** (all from `hands-on-algorithms-lab/MANUAL.md`):
  - Cloakroom is a room in the town ("The regions").
  - Each coat's peg is worked out from its owner's name. "With 365 pegs, how many coats before two names want the same peg? Most people say a hundred or more. The console's runs average about 24. Push down to 50 pegs: about 10." ("The rooms", "The town").

```
NEWS: The town. The cloakroom, with three hundred and sixty-five pegs, reports that two names want the same peg after only about twenty-four coats. Most people guessed a hundred or more. With fifty pegs, the clash comes at about ten.
```

## news-418 · Twelve days for twenty discs

- **Game:** Hands-on Algorithms Lab
- **Kind:** news item, about 15 seconds
- **Show:** any hosted show
- **Voices:** NEWS
- **Facts** (all from `hands-on-algorithms-lab/MANUAL.md`):
  - Tower of discs is a room in the mountains ("The regions").
  - "Move the tower to the right peg a disc at a time, never a big disc on a small one. ... set ten discs at full speed: about 10 seconds. Push up to eleven: 20. ... twenty discs would take twelve days." at a move a second ("The rooms", "The mountains").

```
NEWS: The mountains. In the Hands-on Algorithms Lab, a tower of ten discs moved to the right peg in about ten seconds, never a big disc on a small one. Eleven took twenty. At a move a second, twenty discs would take twelve days.
```

## news-419 · The ant builds a road

- **Game:** Hands-on CA Lab
- **Kind:** news item, about 15 seconds
- **Show:** any hosted show
- **Voices:** NEWS
- **Facts:**
  - The Beach is the region where one small change goes a long way (`hands-on-ca-lab/MANUAL.md`, "Getting started"). The Ant is one of its rooms (`hands-on-ca-lab/docs/decisions.md`, 34).
  - "For about ten thousand steps the ant makes a tangle with no order in it. Then, at step 9,895 on this field, it begins to build a straight diagonal road, 104 steps to each stretch, and does nothing else from then on." (`hands-on-ca-lab/MANUAL.md`, room 3, "The Ant").

```
NEWS: The Beach. After nearly ten thousand steps of tangle with no order in it, the ant began building a straight diagonal road at step nine thousand eight hundred and ninety-five, a hundred and four steps to each stretch. It has done nothing else since.
```

## news-420 · One strike, or the whole wood

- **Game:** Hands-on CA Lab
- **Kind:** news item, about 14 seconds
- **Show:** any hosted show
- **Voices:** NEWS
- **Facts:**
  - The Wood is the region where things grow (`hands-on-ca-lab/MANUAL.md`, "Getting started"). Forest fire is one of its rooms (`hands-on-ca-lab/docs/decisions.md`, 34).
  - "You are the lightning." "In the rule book a strike burnt 82 trees with 850 standing, and 821 with 900. Somewhere between, with a little under six cells in ten full, the trees join into one piece that reaches everywhere." New trees keep growing in empty cells (`hands-on-ca-lab/MANUAL.md`, room 7, "Forest fire").

```
NEWS: The Wood. One lightning strike among eight hundred and fifty trees burnt eighty-two of them. Among nine hundred, a strike burnt eight hundred and twenty-one. Somewhere between, the trees join up into one piece. New trees are already growing back.
```

## news-421 · The music box plays Life

- **Game:** Hands-on CA Lab
- **Kind:** news item, about 13 seconds
- **Show:** any hosted show
- **Voices:** NEWS
- **Facts:**
  - The Workshop is the region where things signal (`hands-on-ca-lab/MANUAL.md`, "Getting started"). Music box is one of its rooms (`hands-on-ca-lab/docs/decisions.md`, 34).
  - Music box: Life on a small board, 16 cells by 8. "The glider: three notes that come a little later and a little lower every bar. The three blinkers: a tune exactly two bars long." (`hands-on-ca-lab/MANUAL.md`, room 8, "Music box").

```
NEWS: The Workshop. The music box in the Hands-on CA Lab plays a board of sixteen cells by eight. Three blinkers make a tune exactly two bars long. A glider plays three notes that come a little later, and a little lower, every bar.
```

## news-422 · Tile quiz wants players

- **Game:** Sparrow 2600
- **Kind:** news item, about 15 seconds
- **Show:** any hosted show
- **Voices:** NEWS
- **Facts:**
  - "Status, 1 January 2027: in development. There is no game to play yet." Three test cartridges; the third is a quiz, to find out whether people can tell the tiles apart (`sparrow-2600/README.md`).
  - The quiz: all 42 tiles come up in a shuffled order. The person says the name out loud, presses fire to see it, and pushes right if they had it. "38 or more is a pass." The results table is still empty (`sparrow-2600/HARDWARE.md`, "Milestone 2: the tile test").

```
NEWS: The tile quiz. A test cartridge for Sparrow twenty-six hundred, the mahjong game still being built, shows all forty-two tiles in a shuffled order. Say each name out loud, then check. Thirty-eight is a pass, and the quiz awaits people new to the tiles.
```

## news-423 · Hard seat wins two in five

- **Game:** Sparrow 2600
- **Kind:** news item, about 14 seconds
- **Show:** any hosted show
- **Voices:** NEWS
- **Facts:**
  - Computer players are "Simulated in Python, 2,500 rounds per line-up" (`sparrow-2600/SPEC.md`, the table of what is tested).
  - Results, 2,500 rounds each: one HARD against three NORMAL, HARD 40%, others about 20% (`sparrow-2600/SPEC.md`, section 7, "Results in HONG K").
  - There is no game to play yet (`sparrow-2600/README.md`, status).

```
NEWS: The table. In two thousand five hundred simulated rounds of mahjong, one hard computer player sat down against three normal ones and won about forty rounds in every hundred. The other three won about twenty each. The cartridge itself is not ready to play yet.
```

## news-424 · Random moves rarely clear the board

- **Game:** Sparrow 2600
- **Kind:** news item, about 15 seconds
- **Show:** any hosted show
- **Voices:** NEWS
- **Facts** (all from `sparrow-2600/SPEC.md`, section 6.3, "Dealing on the 6507", unless named):
  - The solitaire board is 144 tiles (`sparrow-2600/README.md`, "The plan"). Solitaire deals are generated and solved in Python (the table of what is tested).
  - The deal is built so that "The result can always be cleared."
  - "Random play" is the share of boards cleared by random legal moves, over 2,500 boards each: EASY 45%, NORMAL 31%, HARD 18%.

```
NEWS: The solitaire board. In trial deals of a hundred and forty-four tiles, every one built so it can be cleared, random moves cleared forty-five boards in a hundred dealt easy, thirty-one dealt normal, and only eighteen dealt hard.
```

## news-425 · Roots block another passage

- **Game:** Last Lamp Down
- **Kind:** news item, about 13 seconds
- **Show:** any hosted show
- **Voices:** NEWS
- **Facts:**
  - The Root Galleries are the second part of the shaft, green. "Thick roots block some of the ways. They burn. They cannot be chopped." (`lamp-down/MANUAL.md`, "The shaft").
  - "They fill a passage overnight." (`lamp-down/FOLKLORE.md`, "The five fires").
  - The Dart is a burning bolt along your row that burns roots. A flare costs 5 cinders each time (`lamp-down/MANUAL.md`, "The flares").

```
NEWS: The Root Galleries. Roots have filled another passage overnight, two parts down the shaft. Lamplighters are reminded that the roots cannot be chopped. They do burn, and a Dart flare will do it, at five cinders a time.
```

## news-426 · The last bun, and a candle in the window

- **Game:** Last Lamp Down
- **Kind:** news item, about 14 seconds
- **Show:** any hosted show
- **Voices:** NEWS
- **Facts** (all from `lamp-down/FOLKLORE.md`, "Things people do"):
  - "The baker keeps one back for whoever comes up the lift. In a hundred years it has never gone to waste."
  - "Each street keeps one lit all night, so there is always something to light the others from."

```
NEWS: Overhang. The baker is keeping one bun back again tonight, for whoever comes up the lift. In a hundred years, the town says, it has never gone to waste. Every street is keeping one candle lit all night, to light the others from.
```

## news-427 · Two hundred and fifty cinders wanted

- **Game:** Last Lamp Down
- **Kind:** news item, about 13 seconds
- **Show:** any hosted show
- **Voices:** NEWS
- **Facts** (all from `lamp-down/MANUAL.md`):
  - The furnaces need 30, 40, 50, 60 and 70 cinders, Coal Cellars to Cold Hearth ("Lighting a furnace").
  - The Cold Hearth has "the fire that went out first" ("The shaft").
  - "You set out with 20, and the first furnace needs 30." ("Lighting a furnace"). You are Wren Tallow, the last lamplighter (opening).

```
NEWS: Overhang, the town in Last Lamp Down. The furnaces below want two hundred and fifty cinders between them: thirty for the Coal Cellars, and seventy for the Cold Hearth, the fire that went out first. Wren Tallow set out with twenty.
```

---

## Before these are voiced

- **Saying the names.** The scripts write B3/S23 as "B three S twenty-three" and Sparrow 2600 as "Sparrow twenty-six hundred", so the speech engine reads no symbols or digits. Change either if the game is said another way.
- **The regions are a first go.** The labs' maps name the Castle, the Watchtower and the Bureau (Security), and the Cottage, the Wood, the Beach and the Workshop (CA). Both decision logs say these are a first go for Michael to change. The manuals use them already. If the regions change, news-413 to news-415 and news-419 to news-421 change their datelines.
- **news-403 is from an early trial**, in Python, in a well 12 wide and 18 high, before the cartridge was built. The script says "early trials" for that reason.
- **news-409 is from the Python version's keeper trial**, 30 runs, rerun on 2026-11-30. The brief calls the numbers provisional ("None of the numbers settles the balance").
- **news-423 and news-424 are Python results for a game not yet built.** Each says so, and neither promises a feature: news-423 ends on "not ready to play yet", and news-424 calls them trial deals. The table results are for the Hong Kong rules (`HONG K` on screen); the script leaves the place name out.
- **news-420 is a forest fire**, but of cells in a rule, with no one hurt, and it ends on the trees growing back. Drop it if fire sounds wrong in a bulletin.
- **Left out on purpose.**
  - Every named person in the labs' histories and in the Life games' credits. That includes the rooms and patterns named after people (the ant's and the set's discoverers, the glider gun's finder, the famous therapist program), and the real-world story the Tower of discs is sold with.
  - The real games and places in the manuals: the first Life cartridge of 1981, the two-colour rule's old name, the capital-city question in Next word, and the board game Matchboxes learns.
  - Last Lamp Down's fifth fire, the Kind Hand, the verse-stones' ending and everything in *Eight Descents*, which "gives things away". Its simulated games (248 of them, `lamp-down/book/descents.json`) would make a good figure item once Michael says what is safe to tell.
  - Moss as the lichen engineer of the Selvage, from Collateral, which Agar does not need.

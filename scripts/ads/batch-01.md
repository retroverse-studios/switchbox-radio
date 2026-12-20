# Ads and station spots: batch 1

Twenty-two scripts from [`docs/ads.md`](../../docs/ads.md): fifteen ads and seven station spots (sponsor tags, public notices, classifieds, a traffic report and a weather report). Written on 2026-12-20. Michael said yes to the list's ideas and its new names on the same day.

Every fact a script uses was checked against the file named under it. Nothing here names a real company, product, person or game.

## How a script is laid out

Each script starts with its id, the game, the kind, a target length, the voices, and the facts it uses with their source. The lines below that are what is voiced:

- `VOICE:` a speaker, one line each. One call to the voice server per line; the clips are joined in order.
- `JINGLE:` a short sung line, made with Canturía.
- `SFX:` a sound, from the station's own small library.
- `SMALL PRINT:` read very fast, at the end.

The voices are roles, cast once the station's voices are chosen:

| Role | Sound |
| --- | --- |
| ANNOUNCER | The big, warm ad voice of 1980s FM |
| SMALL PRINT | Fast, flat, one breath |
| HOST | Whichever show's host is on air |
| HARLAN | Marshal Harlan of Last Spur: slow, dry, older |
| HALE | Sergeant Hale of Keywick: patient, counting |
| PRONTO | The rival courier's man: smug |
| TRAFFIC | A cheerful reporter |
| TOWNSWOMAN | A Bluestem shopkeeper, practical |

---

## ad-001 · Iron Line rail tickets

- **Game:** Last Spur
- **Kind:** ad, about 25 seconds
- **Voices:** ANNOUNCER, HARLAN
- **Facts:** a rail ticket costs $15 between the four railhead towns, Redwater, East Spur, Ironbridge and Cinder Flat (`last-spur/MANUAL.md` §5). Harlan's line is his own (`last-spur/COMPANION-BOOK.md`, Marshal Harlan).

```
SFX: a steam whistle, far off
ANNOUNCER: Tired of the saddle? The Iron Line takes you there for fifteen dollars.
ANNOUNCER: Redwater. East Spur. Ironbridge. Cinder Flat. Four railheads, one fare.
ANNOUNCER: Sit down. Look out of the window. Let the horse have a day off.
HARLAN: Just remember, friend. The wire beats the train.
HARLAN: A wire keeps a crooked man honest two towns ahead of his horse.
JINGLE: Iron Line, Iron Line, fifteen dollars and you're fine.
SMALL PRINT: Tickets at any Telegraph Depot. Fare is one way. Horse not carried. Your past may arrive before you do.
```

## ad-002 · Redwater Livery & Store

- **Game:** Last Spur
- **Kind:** ad, about 25 seconds
- **Voices:** ANNOUNCER, SMALL PRINT
- **Facts:** horses at $60, $140 and $260; the $140 horse can outrun trail ambushes; the $260 horse needs Rank 2, Gun. Canteens at $35, $85 and $160 (`last-spur/MANUAL.md` §5, Livery & Store).

```
SFX: hooves on hard ground
ANNOUNCER: The Redwater Livery & Store has a horse for every rider.
ANNOUNCER: Sixty dollars: a fair trail pony, honest as the day.
ANNOUNCER: A hundred and forty: fast enough to outrun an ambush.
ANNOUNCER: Two hundred and sixty: for riders of rank. You know who you are. So does the Marshal.
ANNOUNCER: And canteens, three sizes. The big one is for people who have crossed the Salt Reach before.
SMALL PRINT: Top horse sold to Rank 2 and above only. Outruns ambushes, not consequences. Canteen not filled. No refunds on horses that have seen what you did.
```

## ad-003 · Dot & Dash Couriers

- **Game:** Dot & Dash
- **Kind:** ad, about 25 seconds
- **Voices:** ANNOUNCER, PRONTO
- **Facts:** the firm's van is yellow; the rival is Pronto; the scooter costs 100 and is half as fast again as the van (`dot-and-dash/open-world/README.md`). The firm began as a telegraph office in 1891 (`dot-and-dash/docs/02-lore-and-quests.md`).

```
SFX: a van horn, two short toots
ANNOUNCER: Since 1891, Keywick has trusted Dot & Dash.
ANNOUNCER: The yellow van. Every parcel, every address, every shift.
ANNOUNCER: In a hurry? Ask about the scooter: half as fast again.
PRONTO: Or you could use Pronto. Red van. Very fast. Faster than yellow. Ask anyone.
ANNOUNCER: Who let him in?
JINGLE: Dot and Dash, we mind the dots, so you don't have to.
SMALL PRINT: Dot & Dash is not responsible for parcels handed to red vans. Scooter carries one parcel. Sergeant Hale is watching both firms.
```

## ad-004 · A notice from Sergeant Hale

- **Game:** Dot & Dash
- **Kind:** public notice, about 20 seconds
- **Voices:** HALE
- **Facts:** Sergeant Hale wants a quiet town and counts your bumps and the people you crowd; the line on screen reads HALE WATCHES (`dot-and-dash/docs/02-lore-and-quests.md`).

```
HALE: Good evening. Sergeant Hale, Keywick police.
HALE: Keywick is a quiet town. I would like it to stay that way.
HALE: To the drivers of this town, yellow and red alike: I am counting.
HALE: Every bump. Every crowd you push through. One, two, three.
HALE: I have a very good memory, and a very long notebook.
HALE: Drive gently. Thank you. That's all.
```

## ad-005 · The Black Hole Drive-Thru

- **Game:** Many Worlds (Pizza Rocket)
- **Kind:** ad, about 20 seconds
- **Voices:** ANNOUNCER, SMALL PRINT
- **Facts:** "A BLACK HOLE DRIVE-THRU. FREE FUEL, IT SAYS. TIME MAY VARY." (`many-worlds/decks/50-pizza-rocket/deck.toml`)

```
SFX: a deep hum that bends down in pitch
ANNOUNCER: Running low out past the rings? Pull in at the Black Hole Drive-Thru.
ANNOUNCER: Free fuel. No queue. No waiting.
ANNOUNCER: Well. No waiting that you'll notice.
JINGLE: Free fuel, free fuel, time may vary.
SMALL PRINT: Time may vary. Customers may arrive before they left. Your pizza may be colder or, rarely, younger. Exit not guaranteed.
```

## ad-006 · DOOM INC is hiring

- **Game:** Many Worlds (Doom Inc Intern)
- **Kind:** ad, about 25 seconds
- **Voices:** ANNOUNCER, SMALL PRINT
- **Facts:** the lair is a volcano; parking is extra; the coffee is free; the goons want a union and dental; the uniforms are all pink, all size small; the win is "A BADGE, DENTAL AND YOUR OWN SMALL VOLCANO" (`many-worlds/decks/40-doom-inc/deck.toml`).

```
SFX: a lift door opens, faint lava bubbling
ANNOUNCER: Are you ambitious? Organised? Fine with heat?
ANNOUNCER: DOOM INC is hiring interns.
ANNOUNCER: Work in a real volcano. The coffee is free!
ANNOUNCER: Do well, and there's a badge, dental, and your very own small volcano.
ANNOUNCER: DOOM INC. A career with a view. Of lava.
SMALL PRINT: Parking is extra. Uniform supplied, pink, size small. The big red button is not for interns. The boss's mother thinks he sells insurance; please don't tell her.
```

## ad-007 · Steel fencing at the Paddock

- **Game:** Keepers: Paddock
- **Kind:** ad, about 25 seconds
- **Voices:** ANNOUNCER, SMALL PRINT
- **Facts:** steel fencing costs $1,500; the wardens cost $400 and have every animal back in about a week and a half; no visitor in the game is ever eaten; a Tyrannosaur costs $12,000 (`keepers/games/03-paddock/MANUAL.md`).

```
SFX: something very large breathing
ANNOUNCER: You paid twelve thousand dollars for that Tyrannosaur.
ANNOUNCER: Are you really keeping it behind wire?
ANNOUNCER: Steel fencing. Fifteen hundred dollars, installed. Because some animals lean.
ANNOUNCER: And if anything does get out, call the wardens. Every animal back in about a week and a half.
ANNOUNCER: Remember: no visitor at this park has ever been eaten.
SMALL PRINT: Fencing wears. Hungry animals wear it faster. Feed them. Wardens four hundred dollars a call. "About a week and a half" is not a promise.
```

## ad-008 · The Diner, next to the Motel

- **Game:** Keepers: Roadside
- **Kind:** ad, about 20 seconds
- **Voices:** ANNOUNCER
- **Facts:** a diner beside a motel earns more, because about half the cars want one thing more and look next door (`keepers/games/04-roadside/MANUAL.md`, "The second stop").

```
SFX: a car pulls off gravel, a bell over a door
ANNOUNCER: Hungry? Stop at the Diner.
ANNOUNCER: Tired? Stop at the Motel.
ANNOUNCER: Both? Good news. The Diner is next to the Motel.
ANNOUNCER: Which is next to the Diner.
JINGLE: Eat at the diner, sleep at the motel, eat at the diner again as well.
SMALL PRINT: If the building is blinking, it has sold out. Please tell no one. You'll tell everyone.
```

## ad-009 · The Brick Works

- **Game:** County Seat
- **Kind:** ad, about 20 seconds
- **Voices:** TOWNSWOMAN, ANNOUNCER
- **Facts:** a works costs $8; it gives strength in attack, holds nobody and earns nothing (`county-seat/MANUAL.md`). The brick works is "all chimney and smoke" (`county-seat/COMIC.md`).

```
SFX: wind on the prairie, a crow
TOWNSWOMAN: My husband says, what does the brick works do?
TOWNSWOMAN: Houses nobody. Earns nothing. All chimney and smoke.
ANNOUNCER: That's right. And for eight dollars, it's yours.
ANNOUNCER: Because a street with the works at its end is a street that stays yours.
TOWNSWOMAN: ...I'll take two.
SMALL PRINT: Works do not pay. Works do not house. Works do not explain themselves.
```

## ad-010 · A notice from the counter

- **Game:** County Seat
- **Kind:** public notice, about 15 seconds
- **Voices:** ANNOUNCER
- **Facts:** the count was held on the first of June; the counter went from door to door; each house was worth as many people as he found in it (`county-seat/COMIC.md`).

```
ANNOUNCER: A notice to the people of Yarrow and Bluestem.
ANNOUNCER: The count is held on the first of June.
ANNOUNCER: The counter will go from door to door, and every house is worth as many people as he finds in it.
ANNOUNCER: So be home. Bring your cousins. Every person counts. That is rather the point.
```

## ad-011 · Levees

- **Game:** Lot & Block
- **Kind:** ad, about 20 seconds
- **Voices:** ANNOUNCER, SMALL PRINT
- **Facts:** a levee costs $30 and is "a bank against floods"; the news line WATER RISING means a flood is a month away; PLAINS have no water, so no floods (`lot-and-block/site/manual.html`).

```
SFX: a slow trickle of water
ANNOUNCER: The news says WATER RISING.
ANNOUNCER: That means a flood is a month away. A whole month!
ANNOUNCER: Plenty of time to build a levee. Thirty dollars.
ANNOUNCER: Or plenty of time to wish you had.
JINGLE: Build a bank before the flood.
SMALL PRINT: Levees not needed on the PLAINS. On the plains there is no water. On the plains there is also no view.
```

## ad-012 · Barrow & Sons, memorial masons

- **Game:** Phosphor Deep
- **Kind:** ad, about 20 seconds
- **Voices:** ANNOUNCER
- **Facts:** at 0 hit points you die; a tombstone shows how deep you got, how much gold you died with, and what killed you (`phosphor-deep/MANUAL.md`). Barrow & Sons is new for this ad.

```
SFX: chisel on stone, slow
ANNOUNCER: Barrow & Sons. Memorial masons to adventurers since the first one.
ANNOUNCER: Your stone, in three honest lines.
ANNOUNCER: How deep you got. How much gold you had. And what killed you.
ANNOUNCER: We don't make it sound better. We can't. It's carved.
ANNOUNCER: Barrow & Sons. You'll be seeing us.
```

## ad-013 · Spare wicks

- **Game:** The Deep Six (Rail Ghost)
- **Kind:** ad, about 20 seconds
- **Voices:** ANNOUNCER (quiet)
- **Facts:** a mine cart that will not stop, a lantern that is running down, and a pale cart behind you that closes in as your light fails (`deep-six/games/05-rail-ghost/SPEC.md`). Spare wicks are Rail Ghost's relic (`deep-six/docs/02-series-bible.md`).

```
SFX: a cart on a rail, steady, far below
ANNOUNCER: The cart will not stop. You knew that when you got in.
ANNOUNCER: The lantern is running down. You knew that too.
ANNOUNCER: But something pale is closing in behind you, and it likes the dark.
ANNOUNCER: Spare wicks. For the long way out.
JINGLE: Keep it lit.
```

## ad-014 · Spare tanks

- **Game:** Wake Diver
- **Kind:** ad, about 20 seconds, gentle
- **Voices:** ANNOUNCER (quiet)
- **Facts:** someone left a spare tank on the Wick's main deck; the advice is to leave it for the way home (`wake-diver/MANUAL.md`). The trade's three rules are from the dockside book (`wake-diver/docs/books/01-dockside.md`).

```
SFX: water lapping on a hull
ANNOUNCER: The old salvage hands have three rules.
ANNOUNCER: Go in quietly. Take only what you were sent for. Leave before you're asked to.
ANNOUNCER: They have a fourth, too, and they don't say it out loud.
ANNOUNCER: Leave a spare tank for the way home.
ANNOUNCER: Spare tanks. For the way home.
```

## ad-015 · The Merrow

- **Game:** Please Go On (One Passenger Short)
- **Kind:** ad, about 20 seconds
- **Voices:** ANNOUNCER
- **Facts:** the liner Merrow, out of Kell, six days to Port Ashby; "WE SAIL AGAIN ON FRIDAY" (`please-go-on/books/one-passenger-short/book.toml`). The ad uses the book's opening only.

```
SFX: a ship's horn, a gull
ANNOUNCER: The liner Merrow. Kell to Port Ashby, in six days.
ANNOUNCER: First-class cabins. Fine dinners. A purser who knows every name aboard.
ANNOUNCER: Every passenger counted on, and counted off.
ANNOUNCER: The Merrow. We sail again on Friday.
```

## ad-016 · Vault builders

- **Game:** Hands-on Security Lab
- **Kind:** ad, about 15 seconds
- **Voices:** ANNOUNCER
- **Facts:** Defence in Depth's tagline, "You stopped nobody. You made them slow." (`hands-on-security-lab/MANUAL.md`)

```
SFX: a heavy door, three bolts
ANNOUNCER: Other vault builders promise to stop them.
ANNOUNCER: We don't. Nobody can.
ANNOUNCER: We make them slow. Slow enough for someone to notice.
JINGLE: We make them slow.
```

## ad-017 · Beehive Estates

- **Game:** Still Life
- **Kind:** ad, about 20 seconds
- **Voices:** ANNOUNCER
- **Facts:** the beehive is one of the still shapes; a garden of squares and beehives pays on every landing (`still-life/MANUAL.md`). Under the Life rule a cell lives on with two or three neighbours (the rule B3/S23, as the manual uses it). Beehive Estates is new for this ad.

```
SFX: a soft wind chime
ANNOUNCER: Tired of the noise? Pieces falling? Neighbours boiling over?
ANNOUNCER: Come home to Beehive Estates.
ANNOUNCER: Every home has two or three neighbours. Never four. Never one.
ANNOUNCER: Nothing moves. Nothing changes. It pays on every landing.
ANNOUNCER: Beehive Estates. Hold still.
SMALL PRINT: Keep the T away from your garden.
```

## spot-001 · Time check, sponsored

- **Game:** Last Spur
- **Kind:** sponsor tag, 5 seconds; the time is the host's own time check
- **Voices:** ANNOUNCER
- **Facts:** the Redwater Livery & Store is the town's horse and supply shop (`last-spur/MANUAL.md` §5).

```
ANNOUNCER: This time check comes to you from the Redwater Livery & Store. Horses for every rank.
```

## spot-002 · Time check, sponsored

- **Game:** Many Worlds (Pizza Rocket)
- **Kind:** sponsor tag, 5 seconds
- **Voices:** ANNOUNCER
- **Facts:** as ad-005.

```
ANNOUNCER: The time, brought to you by the Black Hole Drive-Thru. Your time may vary.
```

## spot-003 · Keywick traffic

- **Game:** Dot & Dash
- **Kind:** traffic report, about 25 seconds
- **Voices:** TRAFFIC
- **Facts:** Keywick's districts are Old Town, the Docks, the Works and the Heights; addresses include the Bakery, Quayside, the Fishery, the Mill and the Tea Room (`dot-and-dash/open-world/addresses.txt`). Pronto's van is red; Sergeant Hale counts bumps (`dot-and-dash/open-world/README.md`, `docs/02-lore-and-quests.md`).

```
SFX: a short traffic sting
TRAFFIC: Keywick traffic, on the hour.
TRAFFIC: Old Town is busy around the Bakery. The bread's out, so's everyone.
TRAFFIC: Down at the Docks, a red van is on Quayside going much too fast. You know whose.
TRAFFIC: The Works is slow past the Mill, as ever, and the Heights are clear all the way to the Tea Room.
TRAFFIC: And a reminder: Sergeant Hale is out, and he's counting.
TRAFFIC: That's traffic. Mind the dots.
```

## spot-004 · Island weather

- **Game:** Keepers: Island
- **Kind:** weather report, about 20 seconds
- **Voices:** HOST
- **Facts:** clouds cross from one shore to the other; a blue cloud is rain, a grey one that flickers is a storm; a sea wall stops a storm; what a storm breaks stays broken until you walk there (`keepers/games/05-island/MANUAL.md`).

```
HOST: Now the weather for the island colony.
HOST: Clouds crossing from shore to shore this afternoon.
HOST: If they're blue, that's rain, and the farms will thank you.
HOST: If they're grey, and they flicker, that's a storm. Check your sea wall.
HOST: And whatever it breaks, it stays broken until somebody walks over and mends it.
HOST: That somebody is you, Governor. Sorry.
```

## spot-005 · Classifieds

- **Games:** Wake Diver, The Deep Six (Downclimb), Dot & Dash
- **Kind:** classifieds, about 25 seconds
- **Voices:** HOST
- **Facts:** the Wick was carrying a new lens for a lighthouse that never got it (`wake-diver/MANUAL.md`); a shovel lies at the foot of the shaft, the one the diggers dropped (`deep-six/games/02-downclimb/MANUAL.md`); the factory owners' payroll of 1899 went missing (`dot-and-dash/docs/02-lore-and-quests.md`). None of the three gives away an ending.

```
HOST: Time for the classifieds.
HOST: For sale: a lighthouse lens. Never fitted. Slightly damp. One careful owner, at the bottom of the sea.
HOST: Free to a good home: one shovel, lightly used. The last owners gave up. You might not.
HOST: And lost, in the Works, in Keywick: one payroll. Last seen in 1899. Reward, presumably.
HOST: To place a classified, don't. None of this is real.
```

---

## Before these are voiced

- The voices for each role are chosen once the station's hosts are settled.
- Each script is checked once more against its source just before it is voiced.
- Michael hears every clip on the listening page before it airs.

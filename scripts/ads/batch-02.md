# Ads and station spots: batch 2

Started on 2026-12-21 with the first two town reports from Lot & Block. More scripts join this batch later. The layout is the same as [batch 1](batch-01.md).

Every fact a script uses was checked against the file named under it. Nothing here names a real company, product, person or game.

## The town report

Lot & Block gives the station its news. Keywick in Dot & Dash keeps the traffic. Every report is about a town made up for the report, in one of the game's five named lands. It is never someone's game in progress. The news lines in capitals are the game's own, as the manual gives them, and every rule a report mentions is a rule of the game.

A new role joins the cast:

| Role | Sound |
| --- | --- |
| CLERK | The town clerk: dry, exact, proud of the paperwork |

---

## town-001 · The year's report card, River Bend

- **Game:** Lot & Block
- **Kind:** town report, about 35 seconds
- **Voices:** HOST, CLERK
- **Facts** (all from `lot-and-block/site/manual.html`):
  - RIVER BEND has "a river down the west, one large lake, some woods".
  - The report card counts PEOPLE, SHOPS and WORKS, each with UP, DOWN or SAME against a year ago.
  - It grades safety, health, learning and leisure (SAF HLT LRN FUN) from A to F, by how many people live where the service does not reach.
  - TOWN FAIR: nobody leaves over tax that year; it comes "some years when leisure is graded A or B".
  - STATE GRANT: $500, "some years after a year graded A".
  - The goal is a city of 200 people by year 25.

```
SFX: a short rising four-note sting
HOST: And now the town report, from River Bend. River down the west side, one big lake, and some woods nobody has cleared yet.
CLERK: Thank you. Year's end. The report card is in.
CLERK: People, up. Shops, up. Works, the same. The Works asks me to say that the same is not down.
CLERK: Safety, B. Health, C. Learning, C. Leisure, B.
CLERK: Leisure at B means a Town Fair is possible. In a fair year, nobody leaves over tax. The council is already looking at the tax.
CLERK: A reminder that after a year graded A, the state sometimes sends five hundred dollars. Sometimes. The clerk does not make the rules.
CLERK: The goal remains two hundred people by year twenty-five. Year twenty-five will not move. The clerk has asked.
HOST: Thanks, Clerk. River Bend is made up, by the way. So is the clerk. So am I. The grades are real, though. As real as the town.
```

## town-002 · Water rising, Crossing

- **Game:** Lot & Block
- **Kind:** town report, a public notice, about 35 seconds
- **Voices:** CLERK
- **Facts** (all from `lot-and-block/site/manual.html`):
  - CROSSING has "two wide rivers, one down the east and one across the north".
  - WATER RISING means a flood is a month away.
  - FLOOD! puts every building on a lot that touches water under water. One flood in four, BIG FLOOD!, also reaches buildings two lots from water in a straight line.
  - A building under water has no people and pays no tax. Four months later the water goes by itself, and the building is one size smaller.
  - Roads, parks and bare lots are not harmed.
  - A building with a levee on one of its four sides is never flooded. A LEVEE costs $30.
  - PLAINS has no water, so no floods.

```
SFX: two low notes
CLERK: A notice from the town office of Crossing.
CLERK: Crossing has two wide rivers. One down the east, one across the north. You can see where this is going.
CLERK: The news says WATER RISING. A flood is one month away.
CLERK: Every building on a lot that touches the water will be under it. Under water, a building has no people and pays no tax.
CLERK: One flood in four is a big one, and reaches two lots back from the water.
CLERK: After four months the water goes by itself. Your building comes back one size smaller. It will not say sorry.
CLERK: Roads, parks and bare lots will be fine. The roads would like that noted.
CLERK: A building with a levee on any one of its four sides is never flooded. Levees are thirty dollars. The clerk has one.
CLERK: Residents of the Plains may ignore this notice. They have no water. They have nothing to look at, either.
```

## Before these are voiced

- Michael reads both and marks them keep, change or drop.
- The CLERK is cast with the other ad voices.
- Each clip gets its label for the page: kind "town report", game Lot & Block, the screenshot, and a link to https://lot-and-block.retroverse.studio/.

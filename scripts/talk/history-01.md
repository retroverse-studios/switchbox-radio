# Atari 2600 history: batch 1

Six short features about how the Atari 2600 works, for the slot in each hour kept for 2600 history or a fact. Written on 2026-12-25. One is a longer, slower piece for Late Night and one is for the Afternoon host; the rest suit any hosted show.

Every fact a script uses was checked against the file named under it. Generative AI models get 2600 details wrong, so these scripts use only what the `atari-2600` skill's reference library states. The paths under **Facts:** are relative to that library, `~/.claude/skills/atari-2600/references/`, except where a path starts with `switchbox-radio/`, which is relative to the retroverse folder. Nothing here names a game, a company, a product or a person.

---

## history-001 · A hundred and twenty-eight

- **Kind:** history, about 45 seconds
- **Show:** any hosted show
- **Voices:** HOST
- **Facts:**
  - The console has 128 bytes of RAM (`hardware/stella_programmers_guide.txt`, The PIA, 3.0 RAM; `talks/ultimate_atari_2600_talk.txt`, Hardware block diagram).
  - The stack is normally kept from the top of that RAM down and the variables from the bottom up, "hoping the two never meet" (`hardware/stella_programmers_guide.txt`, The PIA, 3.0 RAM). Paraphrased on air, not quoted.
  - The console was designed in 1975, when RAM was very expensive; a picture kept in memory would need about 30k of 7-bit words, so the video chip is programmed while the picture is drawn (`talks/ultimate_atari_2600_talk.txt`, No Framebuffer).
  - The picture is drawn one line at a time (`hardware/stella_programmers_guide.txt`, Television Protocol).
  - The game logic works out positions and the score and checks the inputs (`hardware/stella_programmers_guide.txt`, Television Protocol).

```
HOST: Here's a number to hold on to. One hundred and twenty-eight.
HOST: That's how much memory the Atari 2600 has. One hundred and twenty-eight bytes.
HOST: Picture a post office wall with that many pigeonholes, and one small number in each.
HOST: The score goes in there, and where everything on the screen is standing. All on that one wall.
HOST: The processor keeps its own notes on the same wall. The programmer's guide says they fill from the top down, the game's numbers fill from the bottom up, and you hope the two never meet.
HOST: Keeping a picture of the whole screen would take about thirty thousand pigeonholes. When the console was designed, in nineteen seventy-five, memory cost far too much for that.
HOST: So the 2600 never keeps the picture. It draws it fresh, a line at a time.
HOST: Every RetroVerse game you hear about on this station runs on that same console, with the same wall of pigeonholes.
```

## history-002 · Racing the beam

- **Kind:** history, about 60 seconds, slow
- **Show:** Late Night
- **Voices:** LATE
- **Facts:**
  - A frame is 262 lines, drawn line by line from the top down, 60 times a second (`hardware/stella_programmers_guide.txt`, Television Protocol).
  - At the end of a line the beam goes back to the left side and draws the next line below (`hardware/stella_programmers_guide.txt`, Television Protocol and 3.1 Horizontal Timing).
  - The picture chip can only hold the data for the line being drawn, so the processor must be one step ahead of the beam (`hardware/stella_programmers_guide.txt`, Television Protocol).
  - The processor has 76 machine cycles per line (`hardware/stella_programmers_guide.txt`, 3.2 Microprocessor Synchronization).
  - If nothing is changed, the next line is drawn like the one before; this is called racing the beam (`talks/ultimate_atari_2600_talk.txt`, "Racing the beam" (1)).
  - The 70 lines outside the picture (3 vertical sync and 37 vertical blank before it, 30 overscan after it) are where the game works out positions, updates the score and checks the inputs (`hardware/stella_programmers_guide.txt`, Television Protocol).

```
LATE: It's late, so here's a slow one. Think of an old television, in a dark room.
LATE: Inside it, a beam draws the picture. One line, left to right. Then back to the left edge, and down one.
LATE: Two hundred and sixty-two lines, top to bottom. Sixty times a second.
LATE: The Atari 2600 has nowhere to keep a picture. Its picture chip only knows about one line. The one being drawn right now.
LATE: So the processor has to stay one step ahead of the beam. It sets up each line just before the beam gets there.
LATE: It gets seventy-six beats of its clock for every line. Then the beam moves on, and it starts again.
LATE: Picture someone laying railway track in the dark, one length at a time, just in front of a train that never stops.
LATE: If the processor changes nothing, the next line comes out the same as the last.
LATE: The game itself, the moving and the score and the joystick, has to wait for the lines above and below the picture, where the beam is off. About seventy of them.
LATE: Programmers call this racing the beam. The RetroVerse games race it too, the same way, every time the picture is drawn.
```

## history-003 · Two voices

- **Kind:** history, about 45 seconds
- **Show:** any hosted show
- **Voices:** HOST
- **Facts:**
  - The same chip makes the picture and the sound, with two voices (`talks/ultimate_atari_2600_talk.txt`, Hardware block diagram; `hardware/stella_programmers_guide.txt`, The TIA, 1.0 General Description).
  - The two audio circuits are identical but completely independent, can play at the same time, and sound through the TV speaker (`hardware/stella_programmers_guide.txt`, 11.0 Sound).
  - Each has three controls: the kind of sound, the pitch and the volume. Some kinds are pure tones like a flute, others have noise like a rocket motor or an explosion (`hardware/stella_programmers_guide.txt`, 11.1 Tone).
  - Pitch is a 5-bit value, 0 to 31; volume 0 is off and goes up to 15 (`gotchas.md`, Sound and music; `hardware/stella_programmers_guide.txt`, 11.2 Frequency and 11.3 Volume).
  - Most of the settings are not used for music but for sound effects like motor noise and shots (`talks/ultimate_atari_2600_talk.txt`, Audio (1)).
  - Only some notes exist and most are slightly off (`gotchas.md`, Sound and music).
  - The Two Voices cartridges play their tunes on the console's own sound chip (`switchbox-radio/BRIEF.md`, Where things come from).

```
HOST: The Atari 2600 sings in two voices. Just the two.
HOST: The same chip that draws the picture makes the sound, and it has two sound circuits side by side. They're identical, they don't depend on each other, and they can both play at once, out through the television's own speaker.
HOST: Each voice gets three controls. One picks the kind of sound. Some are clean, like a flute. Some are noise, like a rocket motor or an explosion.
HOST: One picks the pitch, from thirty-two steps. One sets the volume, from silence up to fifteen.
HOST: Two singers, three knobs each. That's the whole choir.
HOST: Most of those sounds suit effects better than music, engines and shots and the like. And only some notes exist at all. Most of them are a shade out of tune.
HOST: The Two Voices cartridges on this station play their tunes on that very chip.
```

## history-004 · One book at a time

- **Kind:** history, about 45 seconds
- **Show:** any hosted show
- **Voices:** HOST
- **Facts:**
  - At the start, in 1977, there were only 2K and 4K cartridges; the first 8K cartridges came in 1981 (`talks/ultimate_atari_2600_talk.txt`, Working around the barriers (1)).
  - The console can address 4K of cartridge at a time (`talks/ultimate_atari_2600_talk.txt`, Hardware block diagram and Working around the barriers (1); `hardware/bankswitching.txt`, 8K, F8: "you can only access one 4K at a time").
  - Reading a certain location switches banks; it is like swapping one chip for another while the program runs (`hardware/bankswitching.txt`, How Bankswitching Works).
  - 8K is two 4K banks, 16K four, 32K eight (`hardware/bankswitching.txt`, 8K F8, 16K F6, 32K F4).
  - The cartridge slot has no read/write line, so extra RAM on a cartridge uses one address range for writing and another for reading (`talks/ultimate_atari_2600_talk.txt`, Memory map (5): ROM and Working around the barriers (2); `hardware/bankswitching.txt`, Extra RAM in Carts).

```
HOST: The first Atari 2600 cartridges held two kilobytes, or four. By nineteen eighty-one there were cartridges with eight.
HOST: There's a catch. The console can only look at four kilobytes of cartridge at a time.
HOST: Think of a reading desk with room for one book. That's your four kilobytes.
HOST: So the bigger cartridges swap books. The game reads from one particular spot, and the cartridge quietly changes which four kilobytes the console sees. Same desk, different book.
HOST: Two books make eight. Four make sixteen. Eight make thirty-two.
HOST: Some cartridges brought a bit of extra memory as well. That needed another trick, because the slot was only ever wired for reading. So the cartridge takes the writing at one address and gives it back at a different one.
HOST: The RetroVerse games plug into that same slot, and they look through the same four-kilobyte window.
```

## history-005 · Notes on the kitchen table

- **Kind:** history, about 40 seconds
- **Show:** any hosted show
- **Voices:** HOST
- **Facts:**
  - The first model, in a wood design, had six switches (1977); a later wood model had four (1980) (`talks/ultimate_atari_2600_talk.txt`, Revision Overview (1) and (2)).
  - One port reads the five console switches (`talks/ultimate_atari_2600_talk.txt`, 6532: RAM, I/O and Timer).
  - The switches are two difficulty switches, one per player, with A for pro and B for amateur; colour or black and white; game select; and game reset (`hardware/stella_programmers_guide.txt`, The PIA, 4.1 Port B - Console Switches).
  - The port is read by the program to find the status of the switches (`hardware/stella_programmers_guide.txt`, The PIA, 4.1 Port B - Console Switches).

```
HOST: The first Atari 2600, the one in the wood finish, had six switches. A later model got by with four.
HOST: The game can read five of them.
HOST: Two are difficulty switches, one for each player. Position A is for the pros. Position B is for amateurs, which is where I live.
HOST: One says colour or black and white. Then there's game select, and game reset.
HOST: Here's the part I like. The game reads those switches the way you'd read notes left on the kitchen table. They say what you've set. What the game does about it is up to the game.
HOST: Every RetroVerse game can read those same five notes. Whether it listens is another matter.
```

## history-006 · The paddle and the bucket

- **Kind:** history, about 50 seconds
- **Show:** Afternoon
- **Voices:** AFTERNOON
- **Facts:**
  - A joystick is read as four direction switches; a 0 means the stick has been moved to close that switch (`hardware/stella_programmers_guide.txt`, The PIA, 5.3 Joystick Controllers).
  - One port reads both joysticks, directions only (`talks/ultimate_atari_2600_talk.txt`, 6532: RAM, I/O and Timer). The trigger buttons connect to separate input ports on the picture chip (`hardware/stella_programmers_guide.txt`, 12.2 Latched Input Ports).
  - Up to four paddles can be read. Each paddle has a knob on an adjustable pot that charges a capacitor in the console; the processor empties the capacitor and measures how long it takes to charge, and uses that to place objects on the screen to match the knob (`hardware/stella_programmers_guide.txt`, 12.1 Dumped Input Ports).
  - The keyboard controller has 12 buttons in 4 rows and 3 columns (`hardware/stella_programmers_guide.txt`, The PIA, 5.5 Keyboard controllers).

```
AFTERNOON: Two controllers came with very different ideas inside them.
AFTERNOON: The joystick is the plain one. It's four switches, one for each direction. Push up, and the up switch closes. The console checks which switches are closed, and that's your direction. The button is wired in separately.
AFTERNOON: One port on the console reads both players' sticks together.
AFTERNOON: The paddle is the clever one. It's a knob, and the knob decides how quickly a little store of electricity inside the console fills up.
AFTERNOON: Picture a bucket under a tap. The knob is the tap. The console tips the bucket out, then counts until it's full again.
AFTERNOON: That count tells the game where your knob is turned, and the game moves something on the screen to match. It can do that for four paddles at once.
AFTERNOON: There was a keypad too, twelve buttons in four rows of three.
AFTERNOON: The RetroVerse games still read the joystick the old way, one switch at a time.
```

## Before these are voiced

- Michael reads all six and marks them keep, change or drop.
- history-002 is written for the Late Night host, slower than the rest; history-006 for the Afternoon host.
- Each clip gets its label for the page: kind "history", no game.
- The reference files named above stay where they are; if this batch is ever moved, the facts lists go with it.

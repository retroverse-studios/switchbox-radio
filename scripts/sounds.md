# Telling the sounds apart

Lines for the hosts, so a listener knows which of the station's three sounds is playing. First drafts, written on 2026-12-22 and not voiced. `tools/make_clips.py` does not read this file yet.

Every song's label says how it sounds, in `sound`:

| `sound` | What plays | On air, call it |
| --- | --- | --- |
| `original` | A Third Voice song, as it was made | nothing: it is the usual sound |
| `atari` | The same song as an Atari 2600 can play a recording: 16 levels of volume, about 7,850 a second | "Through the Atari" |
| `chip` | A Two Voices tune, played in notes on the sound chip's two channels | "on the console's own two voices" |

Rules for the talk:

- A Through the Atari song is made with a computer model of the sound chip. Say what the console *can* play. Never say it was recorded from a console, or that the song is on a cartridge.
- Two Voices tunes are on cartridges anyone can download, and their recordings come from those cartridges running in an emulator.
- `[TITLE]` and `[GAME]` come from the song's label. For a song from the Cartridge Classics album, leave the game out: some are riddles.

**Facts:** the 16 levels, the rate and the size are from Song to Atari's `docs/spec.md`; the two channels and the emulator are from Two Voices' `SPECIFICATION.md`.

---

## atari-001 · Before the song

```
HOST: Next, [TITLE], Through the Atari. Same song, same singer, squeezed into sixteen levels of volume. That's all the console has.
```

## atari-002 · Before the song, shorter

```
HOST: Through the Atari, this is [TITLE].
```

## atari-003 · After the song

```
HOST: [TITLE], Through the Atari. If you thought your radio was broken, it wasn't. The clean one is on the station page.
```

## atari-004 · How it's done

```
HOST: A 2600 was built to beep. But turn its volume up and down nearly eight thousand times a second, and it can talk. It can even sing. Here's [TITLE].
```

## atari-005 · Why it isn't on a cartridge

```
HOST: You won't find this one on a cartridge. At eight K a second, one song would need well over a megabyte. Plenty of the old cartridges held four K. That's half a second.
```

## atari-006 · Late night

```
NIGHT: This is [TITLE], Through the Atari. The hiss is part of it. Think of it as rain.
```

## chip-001 · Before a Two Voices tune

```
HOST: Now the console on its own. Two voices, no tricks: one for the tune, one for the bass. [TITLE].
```

## chip-002 · Both in one break

```
HOST: Two ways to get a song out of an Atari. You can play it the notes, or you can play it the recording. That was the recording. Here come the notes.
```

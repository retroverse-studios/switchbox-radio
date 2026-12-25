# How AI is used to make Switchbox Radio

The station is being planned and its first tools are written. This file grows as the work does.

## What generative AI models did

- **Brief and documents:** wrote `BRIEF.md`, this file, the README and the journal, from conversations with Michael Borck.
- **Code:** wrote the tools in `tools/`: a client for the Voicebox speech server, a script that voices test lines in several voices, one that fetches the Third Voice songs, their Through the Atari versions and the Two Voices songs, and one that turns the written scripts into clips. Also the station in `station/`: the Liquidsoap script that picks and mixes what plays, and the Docker set-up for it and Icecast.
- **Scripts:** wrote the list of parody ads (`docs/ads.md`) and every script in `scripts/`: the station IDs, the ads, the town reports, the weather and the Keywick traffic, the hosts' talk (game spotlights, chats between hosts, made-up callers, short asides, how the songs are made), and short pieces on how the 2600 works. Each fact a script uses is checked against the file it came from, which is named under it: the games' own manuals and lore, and for the 2600's history a library of reference documents about the console, its chips and its programming. Also first drafts of the hosts' lines about the three sounds (`scripts/sounds.md`), which are not voiced yet.
- **Landing page:** designed and wrote the page in `site/`, including the drawn switch box, from Michael's brief. Its facts about the switch box are checked against the sources in `docs/sources/switchbox.md`.
- **Voices:** the hosts will be spoken by a generative AI text-to-speech model, run on Michael's own Voicebox server. So far only test lines have been voiced there, for choosing the hosts. Until they are chosen, the clips are voiced with the Mac's own built-in voices as stand-ins.
- **Listening page:** wrote `tools/listen.py`, the page where each clip is heard beside its script and its facts, and marked.

Planned, and to be described here as each starts: the jingles. The songs are made by Third Voice, whose [statement](https://third-voice.retroverse.studio/ai-use.html) says how, and the chip tunes by the Two Voices cartridges, whose [statement](https://two-voices.retroverse.studio/ai-use.html) says how.

## What Michael did

Had the idea and chose the name. Settled the brief's open questions: the addresses, the shows, the format, the overnight show, the parody ads, and that the hosts say on air what they are. Chooses the hosts' voices by ear.

## What AI did not make

Liquidsoap and Icecast, which will run the station, are free software by other people. The Atari 2600 and its history belong to the people who made them; the station talks about them and does not speak for them.

## How the work is checked

Songs are on air. They come from Third Voice and Two Voices, which say how theirs are checked. No talk is on air yet. Every clip waits on the listening page until Michael hears it and passes it; only passed clips are copied to the station, and a clip whose words or voices change has to be heard again. Before that, every fact in a script is checked against the file named under it, and the 2600 history only against the reference documents, since generative AI models get 2600 details wrong.

Mistakes may remain. If you find one, please open an issue or send a pull request: https://github.com/retroverse-studios/switchbox-radio/issues

## History

Commits made with an AI model's help carry a `Co-Authored-By` line. A commit without one is not marked either way.

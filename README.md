# Switchbox Radio

An internet radio station for RetroVerse Studios' Atari 2600 games. It plays the [Third Voice](https://third-voice.retroverse.studio/) songs, one for each game, with hosts talking between them about the games, the songs and the 2600's history. Named after the switch box on the back of the TV that chose between the aerial and the Atari.

**Status, 2026-12-21:** a brief, the voice tools, a list of parody ads with the first scripts, and a landing page, live at https://switchbox-radio.retroverse.studio/. Nothing is on air yet. Start with [`BRIEF.md`](BRIEF.md); [`JOURNAL.md`](JOURNAL.md) has the notes as it is made.

## Run the station on this Mac

You need Docker and ffmpeg.

```sh
python3 tools/sync_songs.py          # fetch the released Third Voice songs into media/
python3 tools/make_clips.py          # voice the station IDs and ads into media/ (stand-in voices for now)
cp station/.env.example station/.env # then set two passwords in it
cd station && docker compose up -d --build
```

Listen at http://localhost:8000/live, in a browser or VLC. What is on now, and the last ten before it, is at http://localhost:8000/np/now-playing.json. Run either tool again to add new songs or clips; the station picks them up without a restart. `docker compose down` stops it.

## Who made this, and how

I have followed the Atari 2600 scene for years, mostly from the edges, and I am not an expert; the people who built the scene are. This station is being made with the help of generative AI models. [`AI-USE.md`](AI-USE.md) says which parts and how the work is checked.

More: [RetroVerse 2600](https://2600.retroverse.studio/) · [Cartridge Worlds](https://worlds.retroverse.studio/) · the book [*Design the Game, Direct the AI*](https://michael-borck.github.io/design-the-game-direct-ai/)

## License

Code under the MIT License ([`LICENSE`](LICENSE)). Documents, scripts, recorded talk and jingles under CC BY-NC-SA 4.0 ([`LICENSE-DOCS`](LICENSE-DOCS)). The songs belong to Third Voice, under the same license.

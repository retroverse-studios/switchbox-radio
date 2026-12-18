# Journal

Notes as the station is made, for a later making-of. The day's conversations are copied to `journal-raw/`, which stays out of git.

## 2026-12-18

**The idea.** While the Third Voice songs were being sung, Michael asked whether the 35 songs could become an internet radio station: hosts talking between songs, voiced on his Voicebox server, with Atari 2600 history, his games and the songs, made-up callers, and different shows at different times of day. Pre-recorded, but chosen as it goes, so it feels live and is never the same loop.

**How it would work.** Liquidsoap runs the station and Icecast sends it to listeners, both on his VPS. A stream costs about 43 to 58 MB an hour per listener, so bandwidth is small. A cheaper idea was set aside: a web page that works out what is on from the clock and plays files from GitHub Pages. It needs no server, but it plays only on that page, not in radio apps.

**The name.** Switchbox Radio, after the switch box on the back of the TV that chose between the aerial and the Atari. He wants listeners to learn that, on air and on the landing page. Icecast's own status page is not a landing page, so the station gets one on GitHub Pages like the other sites.

**The folder.** Made with `BRIEF.md`, this journal, `README.md`, `AI-USE.md` and the licences. Work continues in a new session in this folder.

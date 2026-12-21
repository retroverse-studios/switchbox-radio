"""Fetch the released Third Voice songs and write the station's song playlists.

The song list comes from the Third Voice repo (songs.json) and the files from
the Third Voice site, so a new song or a new version reaches the station on the
next sync. Nothing is copied by hand.

    python3 tools/sync_songs.py            # fetch what is new or changed
    python3 tools/sync_songs.py --dry-run  # say what would change

Files go to media/songs/ (not in git). Playlists go to media/playlists/, one
per album, each line carrying the song's label for the page:

    annotate:kind="song",title="Pole Ten",game="Last Spur",...:/media/songs/last-spur/pole-ten.mp3

The paths in the playlists are the paths inside the Liquidsoap container,
where media/ is mounted at /media.
"""

import argparse
import json
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MEDIA = ROOT / "media"
SONGS_JSON = "https://raw.githubusercontent.com/retroverse-studios/third-voice/main/songs.json"
SITE = "https://third-voice.retroverse.studio"
IN_CONTAINER = "/media"

# What the page shows as the "game" for albums that are not about one of our games.
# Classic songs are about other people's cartridges: the page names the show, not
# the cartridge, and the riddle songs keep their secret.
ALBUM_LINKS = {
    "classics": ("Cartridge Classics", f"{SITE}/classics.html"),
    "machine": ("The Machine", f"{SITE}/machine.html"),
    "seasons": ("Christmas", f"{SITE}/seasons.html"),
}


def slugify(title):
    return re.sub(r"[^a-z0-9]+", "-", title.lower().replace("'", "")).strip("-")


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "switchbox-radio-sync"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()


def head_size(url):
    req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "switchbox-radio-sync"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return int(r.headers.get("Content-Length", "0"))


def quote(value):
    return '"' + str(value).replace("\\", "\\\\").replace('"', '\\"') + '"'


def label(song, image):
    album = song["album"]
    game, link = ALBUM_LINKS.get(album, (song.get("game") or "", song.get("page") or ""))
    lab = {
        "kind": "song",
        "title": song["title"],
        "game": game,
        # Radio apps show "artist - title", so the game goes in artist.
        "artist": game,
        "album": album,
        "link": link,
        "lyrics": f"{SITE}/lyrics-{song['slug']}.html",
        "image": image,
        "genre": song.get("genre") or "",
        # A classic song's "about" can name its cartridge, so it is left out.
        "about": "" if album == "classics" else (song.get("about") or ""),
    }
    return lab


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    songs = json.loads(fetch(SONGS_JSON))
    released = [s for s in songs if s.get("stage") in ("on game page", "in album")]
    print(f"{len(released)} released songs in the Third Voice list")

    state_file = MEDIA / "songs" / "versions.json"
    state = json.loads(state_file.read_text()) if state_file.exists() else {}
    playlists = {}
    fetched = 0

    for s in released:
        name = slugify(s["title"]) + ".mp3"
        url = f"{SITE}/songs/{s['slug']}/{name}"
        dest = MEDIA / "songs" / s["slug"] / name
        version = s.get("version", 1)
        if not dest.exists() or state.get(s["slug"]) != version:
            print(f"  fetch {s['slug']}/{name} (version {version})")
            if not args.dry_run:
                data = fetch(url)
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_bytes(data)
                state[s["slug"]] = version
                fetched += 1
        image = ""
        for ext in (".png", ".jpg"):
            try:
                if head_size(f"{SITE}/img/{s['slug']}{ext}"):
                    image = f"{SITE}/img/{s['slug']}{ext}"
                    break
            except Exception:
                pass
        lab = label(s, image)
        line = "annotate:" + ",".join(f"{k}={quote(v)}" for k, v in lab.items()) + f":{IN_CONTAINER}/songs/{s['slug']}/{name}"
        playlists.setdefault(s["album"], []).append(line)

    if args.dry_run:
        return
    state_file.parent.mkdir(parents=True, exist_ok=True)
    state_file.write_text(json.dumps(state, indent=1, sort_keys=True))
    out = MEDIA / "playlists"
    out.mkdir(parents=True, exist_ok=True)
    for album, lines in playlists.items():
        (out / f"songs-{album}.m3u").write_text("\n".join(lines) + "\n")
        print(f"  media/playlists/songs-{album}.m3u: {len(lines)} songs")
    print(f"fetched {fetched} file(s)")


if __name__ == "__main__":
    sys.exit(main())

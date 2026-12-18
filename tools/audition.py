"""Voice the same two radio links in several Kokoro voices, to choose the hosts.

Writes WAVs and a listening page to clips/auditions/ (not in git).
Makes one Voicebox profile per voice, "Radio — Audition <voice>". Delete them
once the hosts are chosen: `python3 tools/audition.py --clean`.

    python3 tools/audition.py              # the twelve suggested voices
    python3 tools/audition.py bf_emma ...  # only these
"""

import html
import pathlib
import sys

import voicebox

VOICES = {
    "af_heart": "US female", "af_bella": "US female", "af_nova": "US female",
    "am_adam": "US male", "am_echo": "US male", "am_liam": "US male",
    "bf_emma": "UK female", "bf_isabella": "UK female",
    "bm_george": "UK male", "bm_daniel": "UK male", "bm_lewis": "UK male", "bm_fable": "UK male",
}

LINES = {
    "breakfast": (
        "Good morning, it's twenty past seven, and you're listening to Switchbox Radio. "
        "That was Pole Ten, the song for Last Spur. Next up, Count Them Up, for County Seat. "
        "And no, I haven't had my coffee. I don't drink coffee. I was recorded last Tuesday."
    ),
    "late": (
        "It's a quarter to midnight on Switchbox Radio. If you're still up, so am I. "
        "Well, sort of. Here's a slow one for the deep water: "
        "Going Down at First Light, the song for Wake Diver."
    ),
}

OUT = voicebox.ROOT / "clips" / "auditions"


def page(done):
    rows = []
    for voice, accent in done:
        players = "".join(
            f'<div><span>{key}</span><audio controls preload="none" src="{voice}-{key}.wav"></audio></div>'
            for key in LINES
        )
        rows.append(f"<section><h2>{voice}</h2><p>{accent}</p>{players}</section>")
    lines = "".join(f"<li><b>{k}:</b> {html.escape(v)}</li>" for k, v in LINES.items())
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Switchbox Radio: voice auditions</title>
<style>
body {{ font: 16px/1.5 system-ui, sans-serif; max-width: 760px; margin: 2rem auto; padding: 0 1rem; }}
section {{ border-top: 1px solid #ccc; padding: .6rem 0; }}
h2 {{ margin: 0; font-size: 1.1rem; }} p {{ margin: 0 0 .3rem; color: #666; }}
div {{ display: flex; align-items: center; gap: .8rem; }} span {{ width: 6rem; }}
</style></head><body>
<h1>Voice auditions</h1><p>Every voice reads the same two lines:</p><ul>{lines}</ul>
{''.join(rows)}
</body></html>
"""


def main():
    if sys.argv[1:] == ["--clean"]:
        for p in voicebox.profiles():
            if p.get("name", "").startswith(voicebox.PROFILE_PREFIX + "Audition"):
                with voicebox._request("DELETE", f"/profiles/{p['id']}"):
                    print("deleted", p["name"])
        return
    wanted = sys.argv[1:] or list(VOICES)
    done = []
    for voice in wanted:
        profile_id = voicebox.ensure_profile(f"Audition {voice}", voice)
        for key, text in LINES.items():
            out = OUT / f"{voice}-{key}.wav"
            print(f"{voice} {key} …", flush=True)
            voicebox.speak(profile_id, text, out)
        done.append((voice, VOICES.get(voice, "")))
    (OUT / "index.html").write_text(page(done))
    print(f"Open {OUT / 'index.html'}")


if __name__ == "__main__":
    main()

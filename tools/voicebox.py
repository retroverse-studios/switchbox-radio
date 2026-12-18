"""Small client for Michael's Voicebox text-to-speech server.

The server address is read from VOICEBOX_URL, in the environment or in the
repo's .env file (not committed). Off the LAN, set VOICE_TOKEN as well; it is
sent as a bearer token. Neither value belongs in git.

Requests go one at a time: the server's GPU is shared.
"""

import json
import os
import pathlib
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
PROFILE_PREFIX = "Radio — "


def _load_env():
    env = ROOT / ".env"
    if env.exists():
        for line in env.read_text().splitlines():
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                key, value = line.split("=", 1)
                os.environ.setdefault(key.strip(), value.strip())


_load_env()


def base_url():
    url = os.environ.get("VOICEBOX_URL")
    if not url:
        raise SystemExit("Set VOICEBOX_URL in .env or the environment.")
    return url.rstrip("/")


def _request(method, path, body=None, timeout=300):
    headers = {"Accept": "application/json"}
    token = os.environ.get("VOICE_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    data = None
    if body is not None:
        data = json.dumps(body).encode()
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(base_url() + path, data=data, headers=headers, method=method)
    return urllib.request.urlopen(req, timeout=timeout)


def get_json(path):
    with _request("GET", path) as r:
        return json.load(r)


def send_json(method, path, body):
    with _request(method, path, body) as r:
        return json.load(r)


def profiles():
    data = get_json("/profiles")
    return data if isinstance(data, list) else data.get("profiles", [])


def ensure_profile(name, voice_id):
    """Find the station's profile by name, or make it. Only touches 'Radio — ' profiles."""
    full = PROFILE_PREFIX + name
    for p in profiles():
        if p.get("name") == full:
            # The server keeps a profile's voice when it is updated, so a
            # profile whose voice differs cannot be reused.
            if p.get("preset_voice_id") != voice_id:
                raise SystemExit(
                    f"Profile {full!r} has voice {p.get('preset_voice_id')}, not {voice_id}. "
                    "Use another name, or delete that profile in Voicebox first."
                )
            return p["id"]
    made = send_json("POST", "/profiles", {
        "name": full, "voice_type": "preset", "language": "en",
        "preset_engine": "kokoro", "preset_voice_id": voice_id,
    })
    return made["id"]


def _wait(generation_id):
    """Read the status stream (server-sent events) until the clip is done."""
    with _request("GET", f"/generate/{generation_id}/status", timeout=600) as r:
        for raw in r:
            line = raw.decode().strip()
            if not line.startswith("data:"):
                continue
            event = json.loads(line[5:].strip())
            status = event.get("status")
            if status == "completed":
                return
            if status in ("failed", "error", "cancelled"):
                raise RuntimeError(f"Generation {generation_id} {status}: {event.get('error')}")
    raise RuntimeError(f"Status stream for {generation_id} ended without a result")


def speak(profile_id, text, out_path):
    """Voice one line and save it as a WAV file."""
    job = send_json("POST", "/generate", {
        "profile_id": profile_id, "text": text, "language": "en",
        "engine": "kokoro", "normalize": True,
    })
    if job.get("status") == "failed":
        raise RuntimeError(job.get("error"))
    if job.get("status") != "completed":
        _wait(job["id"])
    out_path = pathlib.Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with _request("GET", f"/audio/{job['id']}") as r:
        out_path.write_bytes(r.read())
    return out_path

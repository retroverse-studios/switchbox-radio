#!/bin/sh
# Copy the station and its songs to the server, where the station picks up the
# new playlists by itself (no restart).
#
#   SWITCHBOX_DEPLOY=host:path tools/deploy.sh            # station files and songs
#   SWITCHBOX_DEPLOY=host:path tools/deploy.sh --clips    # and the approved clips
#
# The target is set outside the repo, so the server's name and paths stay private.
# A change to radio.liq or the compose files needs a restart on the server:
#   docker compose -f docker-compose.yml -f docker-compose.vps.yml up -d --build
set -eu
: "${SWITCHBOX_DEPLOY:?set SWITCHBOX_DEPLOY to host:path}"
cd "$(dirname "$0")/.."
NO_JUNK="--exclude=._* --exclude=.DS_Store"
# Files on the Mac's external drive are owner-only; the station's containers run as
# their own users, so the copies must be readable by everyone.
PERMS="--chmod=Du=rwx,Dgo=rx,Fu=rw,Fgo=r"
rsync -a $PERMS $NO_JUNK --exclude=.env station/ "$SWITCHBOX_DEPLOY/station/"
rsync -a $PERMS --delete $NO_JUNK media/songs/ "$SWITCHBOX_DEPLOY/media/songs/"
rsync -a $PERMS $NO_JUNK media/playlists/songs-*.m3u "$SWITCHBOX_DEPLOY/media/playlists/"
if [ "${1:-}" = "--clips" ]; then
  rsync -a $PERMS --delete $NO_JUNK media/clips/ "$SWITCHBOX_DEPLOY/media/clips/"
  rsync -a $PERMS $NO_JUNK media/playlists/clips-*.m3u "$SWITCHBOX_DEPLOY/media/playlists/"
fi
echo "copied to the server"

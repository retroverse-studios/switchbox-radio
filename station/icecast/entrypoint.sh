#!/bin/sh
set -e
: "${ICECAST_SOURCE_PASSWORD:?set it in station/.env}"
: "${ICECAST_ADMIN_PASSWORD:?set it in station/.env}"
: "${ICECAST_RELAY_PASSWORD:=$ICECAST_ADMIN_PASSWORD}"
: "${ICECAST_HOSTNAME:=localhost}"
export ICECAST_SOURCE_PASSWORD ICECAST_ADMIN_PASSWORD ICECAST_RELAY_PASSWORD ICECAST_HOSTNAME
envsubst < /etc/icecast.xml.in > /etc/icecast.xml
exec icecast -c /etc/icecast.xml

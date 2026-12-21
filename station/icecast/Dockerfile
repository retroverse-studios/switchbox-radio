# Icecast 2.4 on Alpine. The config is written at start from icecast.xml.in,
# with the passwords taken from the environment (station/.env, not in git).
FROM alpine:3.21
RUN apk add --no-cache icecast gettext mailcap \
 && mkdir -p /var/log/icecast /usr/share/icecast/web/np \
 && chown -R icecast:icecast /var/log/icecast /usr/share/icecast/web/np
COPY icecast.xml.in /etc/icecast.xml.in
COPY entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh
EXPOSE 8000
ENTRYPOINT ["/entrypoint.sh"]

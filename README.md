# parse-dmarc for TOS 7 (TerraMaster App Center package)

A TOS 7 Docker application package for parse-dmarc 1.7.3,
packaged unmodified from the official upstream Docker image.
Official site: https://github.com/dmarcguardhq/parse-dmarc
Help / documentation: https://github.com/dmarcguardhq/parse-dmarc
Source repository: https://github.com/fe2131-art/tos-parse-dmarc
Publisher: fe2131-art

## Package contents

The submitted package (`parse-dmarc-fe2131art.tar.gz`, attached to this
repository's Releases) contains exactly four files at the root:
`config.ini`, `parse-dmarc-fe2131art.lang`, `parse-dmarc-fe2131art.svg` and
`docker-compose.yml`, per Chapter 9 of the TOS 7 Application
Development Guide. This repository holds the package sources
(`src/`), the build script (`build_packages.py`) and the upstream
licence text (`upstream-LICENSE.txt`).

## Privacy policy

Privacy policy: this package stores all application data only in its TOS data folder on this NAS. The packager collects no personal data. Retention period: data is retained only until the user deletes it in the application or uninstalls with data deletion; nothing is retained by the packager. User rights: users can access, correct and delete all of their data at any time through the application and the NAS file manager. Deletion channel: delete the data in the application, remove the app data folder in the NAS file manager, or uninstall with data deletion. Third-party sharing: no data is shared with third parties except as stated in the third-party API disclosure below, and the data actually sent at runtime is limited to what that disclosure states. Security measures: keep the NAS and this application updated, protect the NAS account with a strong password, and use the application on a trusted network as described above. Privacy policy URL: https://github.com/fe2131-art/tos-parse-dmarc#privacy-policy Licence: packaged unmodified from the official upstream Docker image under the Apache-2.0 licence; the full licence text and attribution are in the public source repository https://github.com/fe2131-art/tos-parse-dmarc (upstream-LICENSE.txt) and all trademarks belong to their owners. Third-party API disclosure: this package sends no telemetry and performs no update checks. In its shipped --serve-only mode it makes no outbound connection at all: the dashboard, the _dmarc record generator and /metrics are served locally and the SQLite database stays on this NAS. When you enable fetching by setting IMAP_HOST, IMAP_PORT, IMAP_USERNAME and IMAP_PASSWORD in the container environment and restarting without --serve-only, the server connects only to that mail server over IMAP/TLS (port 993 by default) and sends only your IMAP credentials and fetch queries; the reports it downloads stay in the SQLite database on this NAS. Gmail needs an App Password, not the account password. The MCP server is not started by this package (it needs the --mcp flag, which is not set). No analytics service is contacted. There is no login: anyone who can reach port 19217 can read your DMARC reports, so keep port 19217 on a trusted LAN only and never expose it directly to the internet. The connection is plain HTTP. This package is not affiliated with or endorsed by the Parse DMARC project (DMARCguard). Healthcheck exemption: the distroless image ships no shell or probe tool and the binary has no probe mode; service start is verified by the live boot check instead (GET / 200, /metrics 200, /api/version 1.7.3, SQLite database created in /data and surviving a restart). The README-advertised /healthz and /readyz both answer 404 in v1.7.3, so there is no endpoint to probe even from outside the container.

## Licence

Upstream licence: Apache-2.0
(full text in `upstream-LICENSE.txt`). This packaging is not
affiliated with or endorsed by the upstream project; all
trademarks belong to their owners.

## Third-party API disclosure

Third-party API disclosure: this package sends no telemetry and performs no update checks. In its shipped --serve-only mode it makes no outbound connection at all: the dashboard, the _dmarc record generator and /metrics are served locally and the SQLite database stays on this NAS. When you enable fetching by setting IMAP_HOST, IMAP_PORT, IMAP_USERNAME and IMAP_PASSWORD in the container environment and restarting without --serve-only, the server connects only to that mail server over IMAP/TLS (port 993 by default) and sends only your IMAP credentials and fetch queries; the reports it downloads stay in the SQLite database on this NAS. Gmail needs an App Password, not the account password. The MCP server is not started by this package (it needs the --mcp flag, which is not set). No analytics service is contacted. There is no login: anyone who can reach port 19217 can read your DMARC reports, so keep port 19217 on a trusted LAN only and never expose it directly to the internet. The connection is plain HTTP. This package is not affiliated with or endorsed by the Parse DMARC project (DMARCguard).

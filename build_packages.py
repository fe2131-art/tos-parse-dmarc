#!/usr/bin/env python3
"""Rebuild the parse-dmarc TOS packages deterministically into dist/."""
import gzip, hashlib, io, json, re, tarfile
from pathlib import Path
ROOT = Path(__file__).resolve().parent
KEY = 'parse-dmarc'; APP_ID = 'parse-dmarc-fe2131art'; VERSION = '1.7.3'
HOST_PORT = 19217; PUBLISHER = 'fe2131-art'
HELP_URL = 'https://github.com/dmarcguardhq/parse-dmarc'; OFFICIAL_URL = 'https://github.com/dmarcguardhq/parse-dmarc'
CATEGORY = 'Utilities'
PLATFORMS = ("x86_64", "aarch64")
DISCLOSURE = ' Privacy policy: this package stores all application data only in its TOS data folder on this NAS. The packager collects no personal data. Retention period: data is retained only until the user deletes it in the application or uninstalls with data deletion; nothing is retained by the packager. User rights: users can access, correct and delete all of their data at any time through the application and the NAS file manager. Deletion channel: delete the data in the application, remove the app data folder in the NAS file manager, or uninstall with data deletion. Third-party sharing: no data is shared with third parties except as stated in the third-party API disclosure below, and the data actually sent at runtime is limited to what that disclosure states. Security measures: keep the NAS and this application updated, protect the NAS account with a strong password, and use the application on a trusted network as described above. Privacy policy URL: https://github.com/fe2131-art/tos-parse-dmarc#privacy-policy Licence: packaged unmodified from the official upstream Docker image under the Apache-2.0 licence; the full licence text and attribution are in the public source repository https://github.com/fe2131-art/tos-parse-dmarc (upstream-LICENSE.txt) and all trademarks belong to their owners. Third-party API disclosure: this package sends no telemetry and performs no update checks. In its shipped --serve-only mode it makes no outbound connection at all: the dashboard, the _dmarc record generator and /metrics are served locally and the SQLite database stays on this NAS. When you enable fetching by setting IMAP_HOST, IMAP_PORT, IMAP_USERNAME and IMAP_PASSWORD in the container environment and restarting without --serve-only, the server connects only to that mail server over IMAP/TLS (port 993 by default) and sends only your IMAP credentials and fetch queries; the reports it downloads stay in the SQLite database on this NAS. Gmail needs an App Password, not the account password. The MCP server is not started by this package (it needs the --mcp flag, which is not set). No analytics service is contacted. There is no login: anyone who can reach port 19217 can read your DMARC reports, so keep port 19217 on a trusted LAN only and never expose it directly to the internet. The connection is plain HTTP. This package is not affiliated with or endorsed by the Parse DMARC project (DMARCguard). Healthcheck exemption: the distroless image ships no shell or probe tool and the binary has no probe mode; service start is verified by the live boot check instead (GET / 200, /metrics 200, /api/version 1.7.3, SQLite database created in /data and surviving a restart). The README-advertised /healthz and /readyz both answer 404 in v1.7.3, so there is no endpoint to probe even from outside the container.'
def config_ini(platform):
    cfg = {"id": APP_ID, "icon": f"/images/icons/{APP_ID}.svg",
        "publisher": PUBLISHER, "path": "http://${ip}:%d" % HOST_PORT,
        "exec": True, "open_path": True, "resize": True, "maxmin": True,
        "width": 0, "height": 0, "help": HELP_URL, "version": VERSION,
        "beta": False, "low_version": "TOS7.0", "category": [CATEGORY],
        "depend": ["DockerEngine"], "relation": ["docker", "DockerEngine"],
        "platform": platform, "official": OFFICIAL_URL,
        "application_type": "docker", "system_id": "", "package": "",
        "compose_project": APP_ID, "user": APP_ID,
        "allow_open_in_mobile": False}
    return json.dumps(cfg, indent=2, ensure_ascii=False) + "\n"
def inject(lang):
    block = DISCLOSURE.replace('"', "'")
    out = []
    for line in lang.splitlines():
        m = re.match(r'^(\s*descript\s*=\s*")(.*)("\s*)$', line)
        if m and "Privacy policy:" not in m.group(2):
            line = m.group(1) + m.group(2) + block + m.group(3)
        else:
            m2 = re.match(r"^(\s*descript\s*=\s*)(\S.*)$", line)
            if m2 and "Privacy policy:" not in m2.group(2):
                line = m2.group(1) + m2.group(2) + block
        out.append(line)
    return "\n".join(out) + ("\n" if lang.endswith("\n") else "")
def render_files(platform):
    src = ROOT / "src" / KEY
    lang = (src / f"{KEY}.lang").read_text(encoding="utf-8")
    assert "__PUBLISHER__" in lang
    lang = inject(lang).replace("__PUBLISHER__", PUBLISHER)
    compose = (src / "docker-compose.yml").read_text(encoding="utf-8")
    assert "__APP_ID__" in compose
    compose = compose.replace("__APP_ID__", APP_ID)
    icon = (src / f"{KEY}.svg").read_bytes()
    return {"config.ini": config_ini(platform), f"{APP_ID}.lang": lang,
            f"{APP_ID}.svg": icon, "docker-compose.yml": compose}
def write_tar(tar_path, files):
    with open(tar_path, "wb") as raw:
        with gzip.GzipFile(filename="", mode="wb", fileobj=raw, mtime=0) as gz:
            with tarfile.open(fileobj=gz, mode="w") as tar:
                for name in sorted(files):
                    data = files[name]
                    if isinstance(data, str):
                        data = data.encode("utf-8")
                    info = tarfile.TarInfo(name)
                    info.size = len(data); info.mtime = 0
                    info.uid = info.gid = 0
                    info.uname = info.gname = ""; info.mode = 0o644
                    tar.addfile(info, io.BytesIO(data))
def main():
    for platform in PLATFORMS:
        out = ROOT / "dist" / platform
        out.mkdir(parents=True, exist_ok=True)
        tar_path = out / f"{KEY}_{platform}.tar.gz"
        write_tar(tar_path, render_files(platform))
        print(tar_path, hashlib.sha256(tar_path.read_bytes()).hexdigest())
if __name__ == "__main__":
    main()

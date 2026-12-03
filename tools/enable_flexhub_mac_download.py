#!/usr/bin/env python3
"""Activate the FlexHub product-page link after real installation acceptance.
Run on macOS with the exact notarized CI DMG: python3 tools/enable_flexhub_mac_download.py /path/to/DMG
Checks local Apple signature and ticket, then public R2 SHA-256 and sidecar.
Review the HTML diff and commit/push the site after it succeeds.
"""
import hashlib
import html
import pathlib
import re
import subprocess
import sys
import urllib.request

BASE = "https://pub-31faf223c9e441d2941bfc7d9da9e2bd.r2.dev/visualbuild-firmware/"
ROOT = pathlib.Path(__file__).resolve().parents[1]

def main():
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    dmg = pathlib.Path(sys.argv[1]).resolve(strict=True)
    if not re.fullmatch(r"FlexHub_Pen_Helper-[0-9]+[.][0-9]+[.][0-9]+-macos[.]dmg", dmg.name):
        raise SystemExit("Unexpected DMG filename")
    for command in (["codesign", "--verify", "--strict", "-R", 'anchor apple generic and certificate leaf[subject.OU] = "B5LL95U2TX"', str(dmg)],
                    ["xcrun", "stapler", "validate", str(dmg)],
                    ["spctl", "--assess", "--type", "open", "--context", "context:primary-signature", str(dmg)]):
        subprocess.run(command, check=True)
    digest = hashlib.sha256(dmg.read_bytes()).hexdigest()
    url = BASE + dmg.name
    with urllib.request.urlopen(url, timeout=30) as response:
        public = hashlib.sha256(response.read()).hexdigest()
    with urllib.request.urlopen(url + ".sha256", timeout=30) as response:
        sidecar = response.read(4096).decode().split()[0]
    if public != digest or sidecar != digest:
        raise SystemExit("R2 checksum mismatch; site unchanged")
    page = ROOT / "flexhub.html"
    source = page.read_text(encoding="utf-8")
    anchor = '<a class="btn btn-primary btn-sm" href="' + html.escape(url, quote=True) + '" data-i18n="mac.download">Download Mac Helper (DMG)</a>'
    anchor += ' <a class="btn btn-ghost btn-sm" href="' + html.escape(url + ".sha256", quote=True) + '">SHA-256</a>'
    result, count = re.subn(r"(<!-- FLEXHUB_MAC_DOWNLOAD_START -->).*?(<!-- FLEXHUB_MAC_DOWNLOAD_END -->)", lambda m: m.group(1) + "\n          " + anchor + "\n          " + m.group(2), source, flags=re.S)
    if count != 1:
        raise SystemExit("Missing or duplicate download marker; site unchanged")
    page.write_text(result, encoding="utf-8")
    print("Verified public URL:", url, "SHA-256:", digest)

if __name__ == "__main__":
    main()

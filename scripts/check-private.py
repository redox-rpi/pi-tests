#!/usr/bin/env python3
"""Refuse private network data in what is about to be committed or pushed.

Usage:
    scripts/check-private.py --staged           # pre-commit: staged changes
    scripts/check-private.py --range A..B       # pre-push and CI: commits A..B
    scripts/check-private.py --all              # every tracked file

Looks only at added lines (in --all mode, at every line) of text files and
fails on:
  - private IPv4 addresses: 10/8, 172.16/12, 192.168/16, 169.254/16;
  - global IPv6 addresses (2000::/3) and unique local ones (fc00::/7);
  - IPv6 interface IDs made from a MAC address (EUI-64, ff:fe in the
    middle), also in link-local fe80:: addresses and written on their own;
  - MAC addresses and Wi-Fi BSSIDs (six hex pairs with ':' or '-') that
    name real hardware: universally administered unicast addresses;
  - local names from a list kept outside the repository: one name per line,
    '#' starts a comment, matched case-insensitively as a whole word. The
    list is the file in $PRIVATE_NAMES_FILE (default
    ~/.config/redox-rpi/private-names.txt) plus the lines of the
    environment variable $PRIVATE_NAMES (for CI, from a secret).

Allowed: QEMU's user network 10.0.2.0/24 and the testnetd fake network
10.0.9.0/24 (redox-rpi base patch 0044); the IPv6 documentation prefix
2001:db8::/32; link-local fe80:: addresses without an EUI-64 part; locally administered and multicast
MACs (made up by software, such as 02:..., 33:33:...); QEMU's default MAC
52:54:00:12:34:56; and the placeholders 00:00:00:00:00:00 and
ff:ff:ff:ff:ff:ff. Write
placeholders such as <build host>, <router>, <Pi 3B+> instead of real values.

Hits are printed as file, line and kind only, never the value itself, so
the output can go to a public CI log. Exit 1 on a hit, 2 on a usage error.
"""

import argparse
import ipaddress
import os
import re
import subprocess
import sys

IPV4 = re.compile(r"(?<![\d.])(\d{1,3}(?:\.\d{1,3}){3})(?![\d.])")
MAC = re.compile(r"(?<![0-9A-Fa-f:-])((?:[0-9A-Fa-f]{2}[:-]){5}[0-9A-Fa-f]{2})(?![0-9A-Fa-f:-])")
IPV6 = re.compile(r"(?<![0-9A-Fa-f:.])([0-9A-Fa-f]{0,4}(?::[0-9A-Fa-f]{0,4}){2,7})(?![0-9A-Fa-f:])")
EUI64_IID = re.compile(r"(?<![0-9A-Fa-f])[0-9A-Fa-f]{1,4}:[0-9A-Fa-f]{0,2}ff:fe[0-9A-Fa-f]{0,2}:[0-9A-Fa-f]{1,4}(?![0-9A-Fa-f])",
                       re.IGNORECASE)
V6_DOC = ipaddress.ip_network("2001:db8::/32")
V6_GLOBAL = ipaddress.ip_network("2000::/3")
V6_ULA = ipaddress.ip_network("fc00::/7")
PRIVATE_NETS = [ipaddress.ip_network(n) for n in
                ("10.0.0.0/8", "172.16.0.0/12", "192.168.0.0/16", "169.254.0.0/16")]
ALLOWED_NETS = [ipaddress.ip_network(n) for n in ("10.0.2.0/24", "10.0.9.0/24")]
SELF = "scripts/check-private.py"
ALLOWED_MACS = {"52:54:00:12:34:56", "00:00:00:00:00:00", "ff:ff:ff:ff:ff:ff"}


def git(*args):
    return subprocess.run(["git", *args], capture_output=True, text=True,
                          errors="replace", check=True).stdout


def load_names():
    path = os.environ.get("PRIVATE_NAMES_FILE",
                          os.path.expanduser("~/.config/redox-rpi/private-names.txt"))
    lines = []
    if os.path.isfile(path):
        with open(path, encoding="utf-8") as f:
            lines += f.read().splitlines()
    lines += os.environ.get("PRIVATE_NAMES", "").splitlines()
    names = [l.split("#", 1)[0].strip() for l in lines]
    names = [n for n in names if n]
    if not names:
        print("check-private: no list of local names found, checking addresses only",
              file=sys.stderr)
        return None
    return re.compile(r"(?<!\w)(?:" + "|".join(re.escape(n) for n in names) + r")(?!\w)",
                      re.IGNORECASE)


def private_ip(text):
    try:
        ip = ipaddress.ip_address(text)
    except ValueError:
        return False
    return (any(ip in n for n in PRIVATE_NETS)
            and not any(ip in n for n in ALLOWED_NETS))


def hardware_mac(text):
    mac = text.lower().replace("-", ":")
    if mac in ALLOWED_MACS:
        return False
    first = int(mac[:2], 16)
    return not first & 0x03          # universally administered unicast


def ipv6_kinds(line):
    kinds = set()
    rest = line
    for text in IPV6.findall(line):
        try:
            ip = ipaddress.IPv6Address(text)
        except ValueError:
            continue
        rest = rest.replace(text, " ")
        if ip in V6_DOC:
            continue
        if ip in V6_GLOBAL:
            kinds.add("global IPv6 address")
        elif ip in V6_ULA:
            kinds.add("unique local IPv6 address")
        if (int(ip) >> 24) & 0xFFFF == 0xFFFE:
            kinds.add("EUI-64 interface ID")
    if EUI64_IID.search(rest):
        kinds.add("EUI-64 interface ID")
    return sorted(kinds)


def check_line(line, names):
    kinds = []
    if any(private_ip(m) for m in IPV4.findall(line)):
        kinds.append("private IPv4 address")
    if any(hardware_mac(m) for m in MAC.findall(line)):
        kinds.append("MAC address or BSSID")
    kinds += ipv6_kinds(line)
    if names and names.search(line):
        kinds.append("local name from the private list")
    return kinds


def added_lines(diff):
    """(file, line number, text) for every added line of a unified diff."""
    path, num = None, 0
    for raw in diff.splitlines():
        if raw.startswith("+++ "):
            path = raw[6:] if raw.startswith("+++ b/") else None
        elif raw.startswith("@@"):
            m = re.match(r"@@ -\S+ \+(\d+)", raw)
            num = int(m.group(1)) if m else 0
        elif path and raw.startswith("+"):
            yield path, num, raw[1:]
            num += 1
        elif path and not raw.startswith("-"):
            num += 1


def all_lines():
    for path in git("ls-files", "-z").split("\0"):
        if not path or not os.path.isfile(path):
            continue
        with open(path, "rb") as f:
            data = f.read()
        if b"\0" in data[:8192]:
            continue
        for num, line in enumerate(data.decode("utf-8", "replace").splitlines(), 1):
            yield path, num, line


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument("--staged", action="store_true")
    mode.add_argument("--range")
    mode.add_argument("--all", action="store_true")
    args = ap.parse_args()
    names = load_names()
    if args.all:
        lines = all_lines()
    else:
        # A..B as A...B: only what B adds since it left A, also when A moved on.
        rng = args.range if args.staged or "..." in (args.range or "") \
            else (args.range or "").replace("..", "...", 1)
        cmd = ["diff", "--cached"] if args.staged else ["diff", rng]
        lines = added_lines(git(*cmd, "--no-color", "--no-ext-diff", "-U0", "--text"))
    hits = 0
    for path, num, line in lines:
        if path == SELF:                 # its own address ranges
            continue
        for kind in check_line(line, names):
            print(f"{path}:{num}: {kind}")
            hits += 1
    if hits:
        print(f"check-private: {hits} hit(s). Replace the values with placeholders "
              "(<build host>, <router>, <Pi 3B+>) before you commit or push.",
              file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

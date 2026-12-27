#!/usr/bin/env python3
"""pi1075log.py LOG [--answer ROWS COLS] [--login CMD] [--timeout S]
Version of pi1075.py (#1075, relibc & SSH) for the lab 3B+: it does NOT open the serial device
for reading. It follows ~/redox-rpi/logs/serial.log (written by redox-serial.service, about 7 ms
behind the wire, measured 2026-12-27) from its current end, and only writes to the device:
the size answer, and for --login 'root', 'password' and CMD at 0.15 s per character (lab rule).
Same output as pi1075.py: kernel->login, query->login, queries."""
import os, re, sys, time
sys.path.insert(0, os.path.expanduser("~/pitest-tools")); import serdev
SER = os.path.expanduser("~/redox-rpi/logs/serial.log")
logf = sys.argv[1]; a = sys.argv[2:]
answer = f"\x1b[{a[a.index('--answer')+1]};{a[a.index('--answer')+2]}R".encode() if "--answer" in a else None
cmd = a[a.index("--login") + 1] if "--login" in a else None
timeout = float(a[a.index("--timeout") + 1]) if "--timeout" in a else 300
dev = open(serdev.DEV, "wb", buffering=0)
def typ(s):
    for c in s: dev.write(c.encode()); time.sleep(0.15)
    dev.write(b"\r")
src = open(SER, "rb"); src.seek(0, 2)
t0 = time.monotonic(); log = open(logf, "w"); tail = b""; line = b""
t_kernel = t_query = t_login = None; phase = "boot"; end = t0 + timeout; queries = 0
def now(): return time.monotonic() - t0
def stamp(b):
    txt = re.sub(r"\x1b\[[0-9;?]*[A-Za-z]|\x1b\][^\x07]*\x07", "", b.decode("utf-8", "replace")).strip()
    if txt: log.write(f"{now():8.3f}  {txt}\n"); log.flush()
    return txt
while now() < timeout and time.monotonic() < end:
    d = src.read(4096)
    if not d: time.sleep(0.001); continue
    nq = (tail + d).count(b"\x1b[6n"); tail = (tail + d)[-3:]
    if nq:
        queries += nq; t_query = now(); log.write(f"{now():8.3f}  [size query {queries}]\n")
        if answer: dev.write(answer); log.write(f"{now():8.3f}  [answered]\n")
    for c in d:
        if c in (10, 13):
            if b"Redox OS starting" in line and t_kernel is None: t_kernel = now()
            stamp(line); line = b""
        else: line += bytes([c])
    if phase == "boot" and b"redox login:" in line:
        t_login = now(); stamp(line + b" <LOGIN PROMPT>"); line = b""
        if not cmd: break
        phase = "user"; time.sleep(0.5); typ("root")
    elif phase == "user" and b"assword" in line:
        phase = "pass"; time.sleep(0.3); typ("password"); line = b""
    elif phase in ("user", "pass") and re.search(rb"[#$] ?$", re.sub(rb"\x1b\[[0-9;?]*[A-Za-z]|\x1b\][^\x07]*\x07", b"", line)) and b"login:" not in line:
        phase = "cmd"; time.sleep(0.5); typ(cmd); end = time.monotonic() + 15
stamp(line); log.close()
f = lambda x: f"{x:.3f}" if x is not None else "NONE"
print("kernel->login", f(t_login - t_kernel) if t_login and t_kernel else "NONE",
      "query->login", f(t_login - t_query) if t_login and t_query else "NONE", "queries", queries)

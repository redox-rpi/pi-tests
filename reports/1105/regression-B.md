## Regression set (15 pass, 1 fail, 7 skip in 196 s)

| Check | Result | Detail |
|---|---|---|
| basics | PASS | 7 of 7 pass in 7 s |
| signals-stop | PASS | inputd 10, logd 2; after STOP/CONT: {'logd': '2', 'inputd': '10'}; /scheme/log line on the serial console |
| waitpid | PASS | WAITPID-OK status=7 |
| fs-heap | PASS | 20000 opens and closes on /tmp: kernel heap in use 1597 -> 1597 KB (+0 KB, limit 256; #1121) |
| fs-wake | PASS | 40 opens while a second process writes every 0.3 s: mean 1 ms, worst 3 ms (limit 500 ms; #1123) |
| unix-socket | PASS | UNIX-OK |
| sig-pipe | SKIP | no /usr/share/sig-pipe/check.ion or no tcc (experiments sig-pipe, tcc) |
| scanf-pipe | SKIP | no /usr/share/scanf-pipe/check.ion or no tcc (experiments scanf-pipe, tcc) |
| kill-time | SKIP | no /usr/share/kill-time/check.ion or no tcc (experiments kill-time, tcc) |
| kill-heap | FAIL | 4 rounds of 300 children killed in pause(): kernel heap in use 1808 -> 2019 -> 2099 -> 2092 KB (+284 KB after the first round, limit 200; #1129) |
| tcc | PASS | 49.7 s; all 5 steps and TCC-TEST done; bench total 1360.1 ms; tcc.c built in 1046 ms |
| dns | PASS | name server 192.0.2.x; unknown names: nosuch-a6076e.invalid 0.09 s; nosuch-a6076e 0.35 s (limit 1 s) |
| dns-silent | PASS | silent name server 192.0.2.x (IPv6 name server from the router answers after it): fully qualified 6.5 s Name does not resolve (limit 10 s), short name 6.5 s Name does not resolve (limit 15 s); set back: resolves again |
| launcher-sopwith | SKIP | no /usr/share/ui/apps/70_sopwith (experiment orbital-apps) |
| detach-heap | PASS | 1000 threads detached after they ended: kernel heap in use 2149 -> 2149 KB (+0 KB, limit 24; #1131) |
| ifconfig-mac | PASS | ifconfig shows <ipv6>xx:xx:xx, as netstack has it |
| gamepad-console | SKIP | no gamepad-test (experiment gamepad-test) |
| bugreport | SKIP | no /usr/bin/bugreport (experiment bugreport) |
| oom | PASS | oomtest touch: SIGKILL after 624 MiB; oomtest -t 4: SIGKILL after 624 MiB; oomtest pipe: SIGKILL after 624 MiB; no oomtest context left; used memory +240 KB |
| oom-notice | SKIP | no /usr/bin/oomnotice (package oomnotice) |
| tcp | PASS | 4 MiB from the build host in 2.2 s, 1.8 MiB/s, SHA-256 matches |
| end | PASS | devsh answers; used 82844 KB at the start, 89900 KB now |
| serial | PASS | 0 bad lines; no pcid, no rtcd |

### kill-heap: raw output of the failed check (last 200 lines at most)

```text
KILL-HEAP waits=5000 lost=0 stuck=0 used=1808,2019,2099,2092,end
```


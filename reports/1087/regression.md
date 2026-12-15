## Regression set (17 pass, 0 fail, 7 skip in 173 s)

| Check | Result | Detail |
|---|---|---|
| basics | PASS | 7 of 7 pass in 7 s |
| signals-stop | PASS | inputd 10, logd 2; after STOP/CONT: {'logd': '2', 'inputd': '10'}; /scheme/log line on the serial console |
| waitpid | PASS | WAITPID-OK status=7 |
| fs-heap | PASS | 20000 opens and closes on /tmp: kernel heap in use 1575 -> 1575 KB (+0 KB, limit 256; #1121) |
| fs-wake | PASS | 40 opens while a second process writes every 0.3 s: mean 1 ms, worst 3 ms (limit 500 ms; #1123) |
| unix-socket | PASS | UNIX-OK |
| sig-pipe | SKIP | no /usr/share/sig-pipe/check.ion or no tcc (experiments sig-pipe, tcc) |
| scanf-pipe | SKIP | no /usr/share/scanf-pipe/check.ion or no tcc (experiments scanf-pipe, tcc) |
| kill-time | SKIP | no /usr/share/kill-time/check.ion or no tcc (experiments kill-time, tcc) |
| kill-heap | PASS | 300 children killed in pause(): kernel heap in use 1613 -> 1611 KB (+-2 KB, limit 64; #1129) |
| kill-sleep | PASS | 600 children killed 0-3 ms after fork, about when they block in pause(): 0 kills without effect, 0 refused (#1201) |
| tcc | PASS | 49.4 s; all 5 steps and TCC-TEST done; bench total 1358.5 ms; tcc.c built in 1028 ms |
| dns | PASS | name server 192.0.2.x; unknown names: nosuch-779ca8.invalid 0.09 s; nosuch-779ca8 0.11 s (limit 1 s) |
| dns-silent | PASS | silent name server 192.0.2.x: fully qualified 6.6 s Try again (limit 10 s), short name 6.3 s Try again (limit 15 s); set back: resolves again |
| launcher-sopwith | SKIP | no /usr/share/ui/apps/70_sopwith (experiment orbital-apps) |
| detach-heap | PASS | 1000 threads detached after they ended: kernel heap in use 1764 -> 1764 KB (+0 KB, limit 24; #1131) |
| ifconfig-mac | PASS | ifconfig shows b8:27:eb:xx:xx:xx, as netstack has it |
| gamepad-console | SKIP | no gamepad-test (experiment gamepad-test) |
| bugreport | SKIP | no /usr/bin/bugreport (experiment bugreport) |
| oom | PASS | oomtest touch: SIGKILL after 624 MiB; oomtest -t 4: SIGKILL after 624 MiB; oomtest pipe: SIGKILL after 624 MiB; no oomtest context left; used memory +264 KB |
| oom-notice | SKIP | no /usr/bin/oomnotice (package oomnotice) |
| tcp | PASS | 4 MiB from the build host in 2.2 s, 1.8 MiB/s, SHA-256 matches |
| end | PASS | devsh answers; used 82720 KB at the start, 88828 KB now |
| serial | PASS | 0 bad lines; no pcid, no rtcd |


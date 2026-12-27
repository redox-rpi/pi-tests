# QEMU check for #1755: the monitor app has its own launcher icon

QEMU raspi3b, network-boot image `v0.11.0-dev-381-gd859298b+x70bf+o6da5` (branch monitor-icon-1755; experiments vc4d with VC4D_FAKE=1280x720, pointer-bench, orbital, desktop).

| Shot | What |
|---|---|
| [bar.png](bar.png) | desktop up: start, terminal, monitor (new icon), viewer |
| [hover.png](hover.png) | pointer over the third slot: the name reads "Monitor" |

`/usr/share/ui/apps/40_monitor` points to `/usr/share/icons/redox-rpi/display-monitor.png` (1247 bytes, from the vc4d package). 0 panics.

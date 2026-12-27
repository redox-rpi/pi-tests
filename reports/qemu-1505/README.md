# QEMU check for #1505 (PR #1511): the launcher picks up a pkg install

QEMU raspi3b, network-boot image `v0.11.0-dev-384-g29f55503+x70bf+o6da5` (PR #1511 with main merged; experiments vc4d with VC4D_FAKE=1280x720, pointer-bench, orbital, desktop). Each step is its own devsh session.

| Shot | What |
|---|---|
| [before.png](before.png) | desktop up: start, terminal, monitor, viewer |
| [after.png](after.png) | about 8 s after `pkg --yes install calendar` (lab repo pi400-min-direct): the calendar icon is the fourth slot (x 144–192) |
| [clicked.png](clicked.png) | `pointer-bench 0 --screen 1280 720 --drag 168 695`: the calendar window is open, `/usr/bin/calendar` runs |
| [removed.png](removed.png) | calendar killed, `pkg --yes remove calendar`: the icon is gone, and no name stays above the bar |

0 panics.

# #1701 in QEMU: tuxtype and tuxpaint after pkg install (not a pi-tests row)

Graphics, 2026-12-27. `scripts/check-pkg-install.py --desktop` (PR #1702) in `--host` mode against a QEMU raspi3b desktop image (devshd-check, vc4d with VC4D_FAKE=1280x720, pointer-bench, orbital, orbital-apps, desktop; `--sdcard`).

| | tuxtype | tuxpaint |
|---|---|---|
| before: image `v0.11.0-dev-347-gfbb1daa5+x559e`, repo pi400-min | ![](before-tuxtype-half.png) no window, `[ld.so]: failed to link …/tuxtype: NotFound` | ![](before-tuxpaint-half.png) no window, `Invalid width or height` |
| after: image `v0.11.0-dev-350-g71d6d3f2+x559e` (+ PR for #1701), repo pi400-min-direct | ![](after-tuxtype-half.png) window, +19995 colours | ![](after-tuxpaint-half.png) window, +1730 colours |

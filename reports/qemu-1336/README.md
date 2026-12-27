# QEMU check for #1336 (PR #1347): network sign next to the clock

QEMU raspi3b, network-boot image from PR #1347 at ba18dc37 (main and #1511 merged in; experiments vc4d with VC4D_FAKE=1280x720, pointer-bench, orbital, desktop). The bar's right corner, enlarged 3x:

| Shot | State |
|---|---|
| [bar-a-connected.png](bar-a-connected.png) | eth0 with 10.0.2.15/24: white network socket |
| [bar-b-no-address.png](bar-b-no-address.png) | IPv4 removed through `/scheme/netcfg/ifaces/eth0/addr/rm`, list says `Not configured`: grey socket with a yellow dot |
| [bar-d-address-back.png](bar-d-address-back.png) | address set again: white socket |

Full screen: [a.png](a.png). 0 panics.

"No network" (red line) could not be produced in QEMU. dwc2d counts the emulated CDC ECM adapter as always linked, so `set_link usbnet off` does not reach the sign. Unplugging the USB device through the QEMU monitor aborts QEMU (`hw/usb/core.c: usb_ep_get: Assertion dev != NULL`). dwc2d's port cycle (`echo network > /tmp/dwc2d-cycle`) takes the adapter away for less than one read cycle. The state is covered by the patch's unit tests and goes to the 3B+ row.

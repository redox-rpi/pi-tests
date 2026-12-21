# Test 1182 rerun: display modes with 50 Hz (#824)

**Result: pass.** With the fixed script, all 7 changes ended in `PASS` and `console and desktop told`. The encoder counted 50 frames/s at 50 Hz and 60 at 60 Hz. `pixel_hz` was right for each size, `underruns` stayed at 1 (no new ones) and `dma_faults` at 0. Both impossible requests were refused with a reason, and the last mode is 1920x1080 at 60 Hz. 0 `check FAILED`, 0 panics. The first run stopped at an ion error in the script (see [1182.md](1182.md)).

**Setup**
- Lab Pi 3B+, network boot, serial console, HDMI to the NanoKVM.
- 2026-12-21, 21:00–21:03 UTC. Automated, one boot, no card write.
- Image `v0.11.0-dev-143-g31a35d3c+xe17c+o6da5` (`mt43-3bplus-netboot`, checksums OK).
- `ion /usr/share/modes.ion` took 67.8 s.

| Step | Mode | encoder frames/s (expected) | pixel_hz | vc4shot | underruns / dma_faults |
|---|---|---|---|---|---|
| 1 | 1920x1080 50 | 50 (50), PASS | 148500000 | 1920x1080 | 1 / 0 |
| 2 | 1280x720 50 | 50 (50), PASS | 74250000 | 1280x720 | 1 / 0 |
| 3 | 1280x720 60 | 60 (60), PASS | 74250000 | 1280x720 | 1 / 0 |
| 4 | 1920x1080 50 | 50 (50), PASS | 148500000 | 1920x1080 | 1 / 0 |
| 5 | 1920x1080 60 | 60 (60), PASS | 148500000 | 1920x1080 | 1 / 0 |
| 6 | 1280x720 50 | 50 (50), PASS | 74250000 | 1280x720 | 1 / 0 |
| 7 | 1920x1080 60 | 60 (60), PASS | 148500000 | 1920x1080 | 1 / 0 |

- Before the changes, the encoder counted 60 frames/s. `underruns 1` was already there before step 1.
- **Refused by the tool:**
  - `vc4mode: 1920x1080@24 cannot be set here; vc4mode lists what can`
  - `vc4mode: 1280x1024@60 cannot be set here; vc4mode lists what can`
- The last `vc4mode` list marks `* 1920x1080 60`.
- 7 `console and desktop told` lines.
- NanoKVM: nobody looked at it during this run.

**Afterwards:** stable `v0.10.0-dev-132-ga0355293` staged and booted with a power cycle (login after 28 s).

Files: [modes-rerun.txt](1182/modes-rerun.txt), [serial-rerun.txt](1182/serial-rerun.txt), [events-rerun.txt](1182/events-rerun.txt).

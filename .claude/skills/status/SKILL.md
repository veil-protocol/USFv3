---
name: status
description: Check USF engine health and available options. Use to verify the system is working correctly.
---

# USF Status Check

Check the shipped engine's health and show every available option. Stdlib only —
no server, no network, no external services.

## Steps

1. **Run the self-test gate** (validates every wired module + the framework invariants):
   ```bash
   python3 run_tests.py
   ```
   Green across the board = the planner, calibrator, verification, evolution, session,
   horizon, triage, and `drive` layers are all wired and passing.

2. **Show the control panel** (every knob the forge exposes):
   ```bash
   python3 engine/usf.py --show-interface
   ```

3. **(Optional) Portfolio health** — manifest ↔ disk drift, if a portfolio is configured:
   ```bash
   python3 engine/drive.py --audit
   ```

## Output

Report: self-test pass/fail count, the live specialist count from the control panel,
and any drift from the portfolio audit. Flag any failing check with its name.

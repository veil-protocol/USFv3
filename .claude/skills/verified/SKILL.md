---
name: verified
description: Execute with multi-chain verification. Use for high-stakes operations requiring consensus.
argument-hint: <operation>
---

# Verified Execution

Execute, then verify with consensus: **$ARGUMENTS**

A thin wrapper over the shipped forge: do the work, then subject the result to the
`verify` skill's hardened multi-chain consensus (`engine/verification.py`). Stdlib only.

## Steps

1. **Plan the operation** so execution inherits the forge's precision + panel:
   ```bash
   python3 engine/usf.py "$ARGUMENTS"
   ```

2. **Execute** the operation with your own tools, capturing the concrete output/result.

3. **Verify the result** — invoke the `verify` skill on the claim "the result of $ARGUMENTS is correct",
   running each calibrated chain independently and aggregating with
   `engine/verification.py` (see the `verify` skill for the exact command).

4. **Gate on the verdict**: ship only on `VERIFIED`; on `UNCERTAIN`/`REFUTED`, report the dissent
   and what additional evidence would resolve it. Do not overstate confidence beyond the PL cap.

## Output

The result, its verdict and confidence, and any discrepancies the chains surfaced.

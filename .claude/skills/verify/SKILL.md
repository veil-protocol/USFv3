---
name: verify
description: Multi-chain verification with consensus. Use when user wants to verify a claim, validate information, or get high-confidence answers.
argument-hint: <claim-to-verify>
---

# Multi-Chain Verification

Verify claim: **$ARGUMENTS**

Uses the shipped, stdlib verification engine (`engine/verification.py`): dependency-aware,
Sybil-hardened, blind-vote consensus over independent chains A–I. No external services.

## Steps

1. **Calibrate the verification depth** for this claim (how many chains, what confidence target):
   ```bash
   python3 engine/usf.py "$ARGUMENTS" --precision 4
   ```
   Read off the precision level and the `VERIFICATION CHAINS` line (e.g. PL3 → A,B,D; PL4 → A,B,C,D,E,F).

2. **Run each chain yourself**, independently — a genuinely separate line of reasoning per chain
   (A static/first-principles, B dynamic/empirical, C formal, D testing, E expert judgment, …).
   For each, decide `agrees` (does the evidence support the claim?), a `confidence` 0–1, and write a
   real justification (thin justifications are penalised by the Sybil guard).

3. **Aggregate into a verdict** with the shipped hardened consensus (substitute your real votes):
   ```bash
   python3 -c "import sys; sys.path.insert(0,'engine'); \
   from verification import verify, ChainVote; \
   r = verify([ChainVote('A', True, 0.9, '<your A justification>'), \
               ChainVote('B', True, 0.9, '<your B justification>'), \
               ChainVote('D', True, 0.88, '<your D justification>')], pl=3); \
   print(r.summary())"
   ```

## Output

Report each chain's verdict and confidence, then the aggregated verdict
(`VERIFIED | REFUTED | UNCERTAIN`), its capped confidence, and any dissent. Note the
byzantine line: a verdict at n<4 is reached-but-not-byzantine-safe (tolerates zero faults).

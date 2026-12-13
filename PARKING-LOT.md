# Parking lot

Side questions worth returning to. Add freely; nothing here is a commitment.

- Could noise, or some other per-key quantity, act as a usage meter? (Noise grows with the depth of a computation, not with how often a key is used, so this would need a different mechanism.)
- If answers are encrypted, what stops a paying Querier from extracting the model through many queries, beyond pricing, rate limits and noisy answers?
- What would it take to keep receipts or a chain of custody for encrypted queries on a blockchain?
- Can a Model Owner limit not just who may query but what kinds of Question may be asked?
- Should a Decision returned to the Querier carry its probability, or only the winning answer? NEXUS returns only the winner to limit leakage ([note](knowledge/notes/2025-zhang-nexus.md)); our glossary says a Decision has a probability.
- Have the CKKS libraries we might use been patched against the Li and Micciancio key-recovery attack, and what does the patch cost? ([note](knowledge/notes/2021-li-ckks-passive-security.md))
- Has anyone published a typed-Question Decision Model running under FHE? Not found in the Syllabus survey, but not searched for exhaustively.
- What does the open "OpenJev-RLCD" implementation named in Roitman's guide actually contain? ([note](knowledge/notes/2026-roitman-system1-guide.md))

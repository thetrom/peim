# On the Security of Homomorphic Encryption on Approximate Numbers

- **Authors, year, venue:** Baiyu Li, Daniele Micciancio. EUROCRYPT 2021.
- **Link:** https://eprint.iacr.org/2020/1533
- **Version and date read:** ePrint 2020/1533, last revised 2021-03-07. **Abstract page only.** Read 2026-12-13 through a web reader that returns extracted text, not by opening the PDF. Numbers and section references come from that extraction and should be checked against the PDF when the rung that depends on them is worked.
- **Relevant to:** Rung 1 (safety); the scheme-family decision; Phase 5.

## In one paragraph

CKKS answers are slightly inexact, and the inexactness is not random junk: it carries a trace of the secret key. This paper shows that someone who never breaks any rules, but gets to see decrypted results of computations, can recover the whole secret key. The usual security definition did not cover this, so the authors propose a stronger one.

## Claims

All from the abstract and the archive page's revision note.

- A passive attacker can fully recover the CKKS secret key, in expected polynomial time, with high probability. *Proved and measured.*
- The standard definition (IND-CPA) does not capture passive security for approximate schemes; a new notion, IND-CPA^D, in which the attacker sees decryption results, is needed. *Proved.*
- The attack was run against the libraries HEAAN, SEAL, HElib and PALISADE. *Measured.*
- Countermeasures by modifying CKKS are discussed. *Asserted (not read).*

## Key definitions and equations

Not transcribed. Full text not read.

## Depends on

[CKKS](2017-cheon-ckks.md).

## Leaves open

- What the libraries did in response, and whether the versions we would use are patched. Not researched. Must be answered before any decision record picks CKKS.

## What it means for us (ours, not the paper's)

In Phase 1 the Querier decrypts the Decision and keeps it, and the Host never sees a decrypted value, so the attack's precondition does not obviously arise. It would arise if a Querier passed decrypted Decisions to anyone else, including back to the Host. That is a design constraint to state in the scheme decision record, and a live question for the marketplace phase.

## Checked ourselves

Nothing yet.

## Glossary mapping

The paper's "passive adversary" is close to our **Honest-but-Curious Host**, with one difference: its adversary also sees decrypted results.

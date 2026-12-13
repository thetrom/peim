# Phase 1 plan: Encrypted Decision Inference on text

## Goal

A Querier encrypts a State and a yes/no Question on their own machine, an Honest-but-Curious Host computes on the ciphertext with a model whose weights are in the clear, and only the Querier can decrypt the Decision.

The model is our own small open model. It is inspired by Jev's interface (State and typed Questions in, typed Decisions out, one pass) and is not a copy of it.

## Rungs

| Rung | What it is | Done when |
| --- | --- | --- |
| 1 | Encryption itself. Encrypt numbers, add and multiply them while encrypted, watch noise grow until decryption fails. | You can explain why noise grows and what resets it. |
| 2 | The simplest encrypted Decision: a one-layer model answering one fixed Question (for example "is this message spam?"). | The success tests below pass for it. |
| 3 | **Capstone.** A tiny transformer that takes the Question as an encrypted input too. | The success tests below pass for it. Phase 1 is done. |

Meandering between rungs is expected. Side questions go to the [parking lot](../PARKING-LOT.md).

## How every rung is worked (Lego order)

1. **See it work.** Run a complete working example built on an established library. For Phase 1 as a whole, the first hands-on step is a full encrypted yes/no decision on the local PC, before understanding any of it.
2. **Take it apart.** Go through the working example piece by piece.
3. **Rebuild.** Write the important pieces ourselves, to prove the understanding is real.
4. **Checkpoint.** A one-page memo in `checkpoints/`: what was learned, what surprised us, what is still unclear, and an honest call on whether anything is worth a blog post.

## Success tests for Phase 1

1. The encrypted Decision agrees with the same model run in the clear at least 99% of the time.
2. A query completes in minutes, not hours, on the local PC.
3. Hector can draw the end-to-end diagram from memory and explain each box.

Speed is not a goal yet.

## Constraints

- **Data.** Public datasets or data we make up ourselves. Nothing private until the encryption has been checked against an established library.
- **Language.** Python. Each rung is a notebook that can be stepped through; reusable code moves into plain modules.
- **Hardware.** Local PC first (8 cores / 16 threads, 64 GB RAM, 8 GB VRAM). RunPod only when a requirement outgrows it.

## Not yet decided

These are technical choices that must be grounded in current published work. Each will be settled by a decision record in `docs/adr/` during or after the Syllabus.

- Which family of encryption scheme to use and rebuild.
- Which established library provides the "see it work" examples.
- The architecture of the Capstone model, and which parts of it run on the Querier's side.
- The dataset for Rungs 2 and 3.

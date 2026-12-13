# Roadmap

Worked backwards from the North Star in the [README](README.md). The order is a two-way door: it is reviewed after every phase and may change. Each phase gets its own grilling session before it starts.

## Before Phase 1: the Syllabus

A map of the whole territory at diagram level, written before any building.

- The families of privacy technology (fully homomorphic encryption, multi-party computation, zero-knowledge proofs, trusted hardware, differential privacy, federated learning): what each hides, from whom, and where they combine.
- The families of model (classifiers, decision models, transformers, generative models) and why some are friendlier to encryption than others.
- The published work on single-pass decision models, the inspiration for the Capstone.
- A first reading list, ordered to match the rungs.

It doubles as the first lesson in how to survey a field. The Capstone at its end is Rung 3 of Phase 1.

## Phases

| Phase | Name | What becomes private | Status |
| --- | --- | --- | --- |
| 1 | Encrypted Decision Inference on text | The Querier's State and Decision, from an Honest-but-Curious Host. The model is in the clear. | Next. See [plan](docs/phase-1-plan.md). |
| 2 | Image plus question | The same, with an image as part of the State ("is there a cat in this picture?"). | Later |
| 3 | Private Model | The weights, from the Host and from every Querier. Brings the two-key problem. | Later |
| 4 | Private Training | The training data, from whoever trains. | Later |
| 5 | Marketplace layer | Access, payment per query, and defences against Model Extraction. | Later |

Phases 1 to 4 together are the Full Private Lifecycle.

## Side branches

Open to exploration at any time. Neither blocks the trunk.

- **Verifiable computation.** Proving the Host computed honestly (zero-knowledge proofs). This drops the "honest" from Honest-but-Curious.
- **Encrypted text generation.** Open-ended output instead of a typed Decision.

## Parked, each awaiting its own grilling

- Marketplace mechanics: what "buying a key" means, and who can decrypt what.
- Key sharing between Model Owner and Querier (multi-key and threshold schemes).
- Usage metering and Model Extraction defences.
- Research tooling: automatic paper parsing, a knowledge graph, Lean formalisation of theorems. Revisit once about five papers have been read by hand and the pain is felt.
- Government cross-domain use. Deferred indefinitely.
- Hardening against future attacks on the encryption itself. For now, current and post-quantum schemes are assumed to hold.

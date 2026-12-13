# Knowledge base

The grounding for the Teacher and for every technical decision. Hand-built first; tooling comes later, once we know what hurts.

## Index

| Document | What it covers |
| --- | --- |
| [SYLLABUS.md](SYLLABUS.md) | The map of the territory, the reading list in rung order, and the Capstone. Written 2026-12-13. |
| [notes/_TEMPLATE.md](notes/_TEMPLATE.md) | The shape of a paper note. |

## Paper notes

Each paper read gets one file in `notes/`, named `year-firstauthor-shorttitle.md`, and one line here. "Depth" says how much of the paper the note rests on.

| Note | What it is | Rung | Depth |
| --- | --- | --- | --- |
| [2017-cheon-ckks](notes/2017-cheon-ckks.md) | CKKS, the approximate-number scheme | 1 | Abstract only |
| [2018-chillotti-tfhe](notes/2018-chillotti-tfhe.md) | TFHE, the small-exact-number scheme with fast bootstrapping | 1 | Abstract only |
| [2021-li-ckks-passive-security](notes/2021-li-ckks-passive-security.md) | Key recovery from CKKS when decrypted results are shared | 1 | Abstract only |
| [2016-giladbachrach-cryptonets](notes/2016-giladbachrach-cryptonets.md) | CryptoNets, the first encrypted neural network | 2 | Full text |
| [2021-benaissa-tenseal](notes/2021-benaissa-tenseal.md) | TenSEAL, a Python library for encrypted tensors | 1, 2 | Full text |
| [2023-stoian-tfhe-dnn](notes/2023-stoian-tfhe-dnn.md) | Neural networks under TFHE | 2 | Full text |
| [2017-vaswani-attention](notes/2017-vaswani-attention.md) | The transformer | 3 | Equations only |
| [2022-chen-thex](notes/2022-chen-thex.md) | THE-X, the first encrypted transformer (interactive) | 3 | Full text |
| [2024-rovida-fhe-bert-tiny](notes/2024-rovida-fhe-bert-tiny.md) | A two-layer encrypted transformer on a laptop. Nearest neighbour to the Capstone. | 3 | Full text |
| [2025-zhang-nexus](notes/2025-zhang-nexus.md) | NEXUS, non-interactive encrypted BERT-base | 3 | Full text |
| [2025-rho-encryption-friendly-llm](notes/2025-rho-encryption-friendly-llm.md) | A transformer redesigned for encryption | 3, Phase 4 | Partial |
| [2026-zhang-moai](notes/2026-zhang-moai.md) | MOAI, the current speed frontier | 3 | Most of the text |
| [2026-chen-sok-private-transformer-inference](notes/2026-chen-sok-private-transformer-inference.md) | The map of private transformer inference | 3 | Most of the text |
| [2025-stepanov-gliclass](notes/2025-stepanov-gliclass.md) | GLiClass, text plus labels in, scores out, one pass | 3 | Full text |
| [2026-roitman-system1-guide](notes/2026-roitman-system1-guide.md) | Survey of single-pass decision models | 3 | Partial |
| [2026-typesafe-jev](notes/2026-typesafe-jev.md) | The Jev announcement. Not a paper. | Inspiration | Blog post |

## Rules

- One note per paper, following the template.
- Equations are written in LaTeX and copied exactly, with the paper's own equation number.
- A note separates what the paper **claims** from what we have **checked ourselves**.
- Every note links to the paper and records the date it was read, since papers get revised.
- A note says how much of the paper it rests on. A note built from an abstract says so at the top.

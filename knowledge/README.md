# Knowledge base

The grounding for the Teacher and for every technical decision. Hand-built first; tooling comes later, once we know what hurts.

## Index

| Document | What it covers |
| --- | --- |
| [FIELD-MAP.md](FIELD-MAP.md) | The whole field in layers, from the 1978 question to late 2026: history, schemes, bootstrapping, security, software, hardware, standards, how homomorphic encryption combines with the other privacy technologies, private inference and private training. Ends with what it means for building a privacy-enhanced model. **Start here.** Written 2026-12-13. |
| [SYLLABUS.md](SYLLABUS.md) | The route through that field to the Capstone: the reading list in rung order. Written 2026-12-13, before the field map; to be revisited. |
| [INDEX.md](INDEX.md) | Every source in the knowledge base, by layer: surveys first, then landmarks, then recent work. Generated. |
| [CONCEPTS.md](CONCEPTS.md) | Every concept, in plain language, with the sources linked to it. Generated. |
| [graph/](graph/) | The knowledge graph the two generated files come from: `ontology.yaml`, `concepts.yaml`, `papers.yaml`. This is the source of truth. See [ADR 0001](../docs/adr/0001-knowledge-graph-and-ontology.md). |
| [notes/_TEMPLATE.md](notes/_TEMPLATE.md) | The shape of a paper note. |

## How well is it grounded

Every source has one of four grounding levels. 190 sources as of 2026-12-13: 26 with a note, 146 abstract only, 4 second-hand, 14 catalogue record only.

| Level | Meaning |
| --- | --- |
| note | Read beyond the abstract; the note says how much. |
| abstract | Only the source's own abstract page was read. |
| secondary | Known from a news article, blog or announcement. |
| record | Only a catalogue listing was checked. Nothing of the content was read. |

## Keeping it up to date

1. Read the source's own page. Add an entry to `graph/papers.yaml` with the grounding level that matches what was read.
2. If it was read beyond the abstract, write a note in `notes/` named with the entry's id, and set the level to `note`.
3. Run `python tools/build_knowledge.py` (needs PyYAML). It checks everything against the ontology and rewrites `INDEX.md` and `CONCEPTS.md`.
4. `python tools/build_knowledge.py about ckks` prints what the graph holds on one concept or paper.

## Paper notes

Each source read beyond its abstract gets one file in `notes/`, named `year-firstauthor-shorttitle.md`. The table below is the original sixteen from the Syllabus; the full list of 26 notes, with links, is in [INDEX.md](INDEX.md) (look for "note" in the last column). "Depth" says how much of the paper the note rests on. Three of these sixteen (CKKS, TFHE, Li and Micciancio) began as notes built from an abstract; they were rewritten from the PDFs on 2026-12-14. Downloaded PDFs and their extracted text live in the project files under `papers/`, not in this repository; [TO-DOWNLOAD.md](TO-DOWNLOAD.md) says which are on file.

| Note | What it is | Rung | Depth |
| --- | --- | --- | --- |
| [2017-cheon-ckks](notes/2017-cheon-ckks.md) | CKKS, the approximate-number scheme | 1 | Full text (PDF) |
| [2018-chillotti-tfhe](notes/2018-chillotti-tfhe.md) | TFHE, the small-exact-number scheme with fast bootstrapping | 1 | Part of the full text (PDF) |
| [2021-li-ckks-passive-security](notes/2021-li-ckks-passive-security.md) | Key recovery from CKKS when decrypted results are shared | 1 | Full text (PDF) |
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

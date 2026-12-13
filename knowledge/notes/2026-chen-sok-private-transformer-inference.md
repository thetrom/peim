# SoK: Private Transformer-Based Model Inference

- **Authors, year, venue:** Yuntian Chen, Tianpei Lu, Zhanyong Tang, Bingsheng Zhang, Zhiying Shi, Yuxiang Luan, Zhuzhu Wang. USENIX Security 2026.
- **Link:** https://www.usenix.org/system/files/usenixsecurity26-chen-yuntian.pdf (full version: ePrint 2026/491, last revised 2026-07-20)
- **Version and date read:** USENIX PDF, first 100,000 of about 105,000 characters. The results tables (Tables 8 to 11) were not extracted. Read 2026-12-13 through a web reader that returns extracted text, not by opening the PDF. Numbers and section references come from that extraction and should be checked against the PDF when the rung that depends on them is worked.
- **Relevant to:** The whole of Phase 1; the scheme-family decision.

## In one paragraph

A map of every published way to run a transformer privately, with the authors' own attempt to re-run the main systems under the same conditions. "SoK" means systematisation of knowledge. It is the best single entry point to the field as of late 2026, and should be read last in Rung 3, when the names in it mean something.

## Claims

- The field divides into three: **HE-only** (§4), **MPC** (§5), and **HE-MPC hybrid** (§6). *Classification, §3, Table 2.*
  - HE-only examples: THE-X, FHE-BERT-Tiny, NEXUS, THOR, Powerformer, MOAI.
  - MPC examples: MPCFormer, PUMA, SIGMA.
  - Hybrid examples: Iron, BOLT, BumbleBee.
- Recent HE-only work runs on a single server, with no interaction, and no assumption that parties do not collude; the client encrypts once and can go offline. *Stated, §4.2.*
- Bootstrapping can be 50 to 90% of running time. *Cited from another system, §4.1.*
- Several open-source systems could not be made to run; for those the paper falls back on the original authors' numbers. *Reported, §9 to §10.*
- Even the reported results fall short of real-time use. *Stated, §9 to §10.*
- Guidance (§10): fast, high-bandwidth network, use MPC; slow or low-bandwidth, use HE, especially with a GPU; variable, use a hybrid. "No single approach dominates."

## Key definitions and equations

None needed.

## Depends on

Everything else in this knowledge base from 2022 on.

## Leaves open

The paper's own list. The ones that touch us:

- Open Problem 1 (§4.2): managing multiplication depth and bootstrapping.
- Open Problem 2 (§4.2): whether splitting a model into a public part and a private add-on is secure.

## A second SoK, not yet read

Kei and Chow, "SoK: Private Transformer Inference Across Systems, Models, and Cryptography", ePrint 2026/2005, September 2026. Abstract only: it covers 58 frameworks from 2022 to 2026, finds security concerns affecting 5 of them, notes that 16 rely on mechanisms tuned to particular data and 21 need additional training, and lists 12 open problems. Worth a full note of its own.

## Checked ourselves

Nothing yet.

## Glossary mapping

"Client" = **Querier**. "Server" = **Host**. "Private inference" covers both our **Encrypted Decision Inference** and the stricter case where the weights are hidden too (**Private Model**).

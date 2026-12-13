# Secure Transformer Inference Made Non-interactive (NEXUS)

- **Authors, year, venue:** Jiawen Zhang, Xinpeng Yang, Lipeng He, Kejia Chen, Wen-jie Lu, Yinghao Wang, Xiaoyang Hou, Jian Liu, Kui Ren, Xiaohu Yang. NDSS 2025.
- **Link:** https://www.ndss-symposium.org/wp-content/uploads/2025-868-paper.pdf (also ePrint 2024/136)
- **Version and date read:** NDSS published PDF, full text. Read 2026-12-13 through a web reader that returns extracted text, not by opening the PDF. Numbers and section references come from that extraction and should be checked against the PDF when the rung that depends on them is worked.
- **Relevant to:** Rung 3; Phase 3 (it also argues the weights stay hidden).

## In one paragraph

The paper that made full-size encrypted transformer inference a single round trip: the Querier sends one encrypted input and gets one encrypted result, with no involvement in between. It keeps the standard model and replaces each awkward piece with an approximation built from additions, multiplications and an encrypted "sign" function.

## Claims

- First non-interactive protocol for secure transformer inference. *Asserted, abstract.* ([FHE-BERT-Tiny](2024-rovida-fhe-bert-tiny.md) is of similar date at small scale.)
- BERT-base, 128 tokens: 857 s on CPU (32 threads); 37.34 s on four A100 GPUs, amortised over a batch of 32. *Measured, Table IV, §VI.B.*
- 164 MB of communication. *Measured, §VI.D.*
- Bandwidth 372.5 times lower than BOLT (abstract) or 368.6 times (§VI.D). The paper disagrees with itself. The BOLT figures are taken from the BOLT paper, not re-run (§VI.B).
- Accuracy, plaintext to encrypted, BERT-base: RTE 70.04 to 69.88; SST-2 92.36 to 92.11; QNLI 90.30 to 89.90. *Measured, Table V.*
- Bootstrapping takes 62.3% of CPU time. *Measured, §VI.D.*
- Secure against a semi-honest party on either side; the Querier's input is hidden from the Host and the weights from the Querier. *Proved, §II.A, App. D.*

## Key definitions and equations

Not transcribed exactly. In words:

- **Softmax** (§IV.B, Alg. 4): exponential as $(1+x/2^r)^{2^r}$ with $r=8$; division by Goldschmidt iteration.
- **GELU** (§IV.B, Eq. 3): a piecewise polynomial, with the pieces chosen by an encrypted sign function.
- **Layer normalisation** (§IV.B, Eq. 5): inverse square root by Newton iteration.
- **Argmax** (§IV.A, Eq. 2, Alg. 2): the Host returns only which answer won, not the scores, to limit what the answer leaks.

## Depends on

[CKKS](2017-cheon-ckks.md) in its RNS form with bootstrapping; Microsoft SEAL; the Phantom GPU library (§VI.A). Parameters: polynomial degree $2^{16}$, 35 levels of which 14 are used by bootstrapping (§VI.A).

## Leaves open

- Semi-honest only. Nothing if the Host cheats.
- The large generative model was measured for one output word, not a full reply (Table IV caption).
- Preprocessing must be redone if the model changes (§III.C).
- The 2026 MOAI paper compares with NEXUS only on small pieces, saying the authors did not run it end to end.

## What it means for us (ours)

Returning only the winning answer conflicts with our glossary, where a **Decision** has a probability attached. Returning the probability leaks more per query. That trade belongs in the Capstone's decision record and again in Phase 5.

## Checked ourselves

Nothing yet.

## Glossary mapping

"Client" = **Querier**. "Server" = **Host**. "Semi-honest" = **Honest-but-Curious**. "Non-interactive" = one message each way.

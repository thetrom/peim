# MOAI: Module-Optimizing Architecture for Non-Interactive Secure Transformer Inference

- **Authors, year, venue:** Linru Zhang, Xiangning Wang, Jun Jie Sim, Zhicong Huang, Jiahao Zhong, Huaxiong Wang, Pu Duan, Kwok-Yan Lam (Nanyang Technological University, Ant International, Ant Group). The search listing for the PDF reads "Published as a conference paper at ICLR 2026". **Date and venue were not confirmed from the text read.** It is listed in the USENIX Security 2026 SoK, so it existed by mid-2026.
- **Link:** https://arxiv.org/abs/2611.13641
- **Version and date read:** arXiv PDF, first 100,000 of about 106,000 characters. Read 2026-12-13 through a web reader that returns extracted text, not by opening the PDF. Numbers and section references come from that extraction and should be checked against the PDF when the rung that depends on them is worked.
- **Relevant to:** Rung 3 (the frontier).

## In one paragraph

A faster way to do what [NEXUS](2025-zhang-nexus.md) does. The gains come from how numbers are packed into ciphertexts, so that the most expensive bookkeeping step ("rotation") is avoided in softmax and layer normalisation.

## Claims

- BERT-base, 128 tokens: 2.36 minutes per input on one H200 GPU, amortised over 256 inputs. *Measured, abstract.*
- 9.6 minutes on a 56-core CPU. *Measured.*
- Accuracy, encrypted against plaintext: SST-2 93.8 against 93.9; QNLI 90.5 against 90.7; RTE 65.5 against 65.7. *Measured.*
- 52.8% less time than THOR (CCS 2025) on one A100: 283.95 s against 602.26 s. *Measured.*
- 55.7% less than Powerformer (ACL 2025): 152.4 s against 344.52 s, applied to Powerformer's modified model. *Measured.*
- NEXUS compared only on small pieces, not end to end. *Stated.*

Table and section numbers were not captured; add them when this note is next opened.

## Key definitions and equations

Not transcribed.

## Depends on

[CKKS](2017-cheon-ckks.md) with bootstrapping; Microsoft SEAL and the Phantom GPU library, the same base as NEXUS.

## Leaves open

- Still minutes per query on data-centre hardware for a 12-layer model.
- A later preprint claims another 1.9 times: Xiao et al., "Bootstrapping is All You Need", ePrint 2026/1255 (abstract read): 662.3 s down to 349.5 s, communication 48.3 MB down to 16.1 MB against "the prior state of the art", which the abstract does not name.

## Checked ourselves

Nothing yet.

## Glossary mapping

"Non-interactive" = one message each way between **Querier** and **Host**.

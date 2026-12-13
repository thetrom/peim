# Scaling up FHE-based Privacy-Preserving ML: Higher Throughput, Longer Inputs for LLama-3-8B

- **Authors, year, venue:** Jaiyoung Park, Sejin Park, Jai Hyun Park, Jung Ho Ahn, Jung Hee Cheon, and others. arXiv preprint, 2026.
- **Link:** https://arxiv.org/abs/2601.18511
- **Version and date read:** the current abstract page, and v1 in HTML. **v1: first 100,000 of about 121,000 characters; the extraction stopped in §2.1.4**, so the evaluation (§5), accuracy against plaintext, and conclusion were not read. Read 2026-12-13 through a web reader that returns extracted text and answers questions about it, not by opening the PDF. The reader stops at 100,000 characters. Numbers and section references come from that extraction and should be checked against the PDF before anything is built on them.
- **Relevant to:** the side branch "Encrypted generation"; where the large-model frontier stands.

## In one paragraph

The largest model run under FHE that we have found: an 8-billion-parameter language model, non-interactive, on a rack of GPUs. It gets there partly by speed and partly by a change of rules: only the last part of the input is encrypted, on the assumption that the rest is not sensitive.

## Claims

- Non-interactive inference with CKKS (the conjugate-invariant variant) on 8 GPUs (§1, §2.1). *Measured.*
- **The numbers differ between versions.** The current abstract: 128 encrypted tokens in 20 seconds for summarisation and 18 seconds per generated token on 8 RTX PRO 6000 GPUs; with a 4096-token input of which only the last 128 are encrypted, 64 seconds and 22 seconds per token. v1 (§1.1): 85 seconds and 33 seconds per token on 8 RTX-4090s. Use the abstract page's figures and say which version.
- Comparison points the paper cites (v1 §1.1): Jayashankar et al., 295 seconds for 128 tokens of Llama-3-8B on 8 H100s; Moon et al. (THOR), 602 seconds for BERT-base on one A100.
- Techniques (§1.2): splitting the pass into a public and a private stage; taming outlier values without retraining; a one-level plaintext-ciphertext matrix multiplication; a shallow softmax.

## Key definitions and equations

Not transcribed.

## Depends on

[CKKS](2017-cheon-ckks.md) and its bootstrapping; [THOR](../graph/papers.yaml); GPU libraries.

## Leaves open

- Only a suffix of the input is protected. That is a weaker privacy claim than Encrypted Decision Inference, where the whole State and Question are hidden.
- Whether the weights are in the clear was not stated in the text read.
- Generation still pays per output token, which is the project's reason for preferring a single-pass Decision Model.

## Checked ourselves

Nothing yet.

## Glossary mapping

None needed.

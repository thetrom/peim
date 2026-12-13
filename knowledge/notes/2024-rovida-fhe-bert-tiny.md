# Transformer-based Language Models and Homomorphic Encryption: An Intersection with BERT-tiny

- **Authors, year, venue:** Lorenzo Rovida, Alberto Leporati (University of Milano-Bicocca). IWSPA '24, the 10th ACM International Workshop on Security and Privacy Analytics, June 2024. doi:10.1145/3643651.3659893
- **Link:** https://boa.unimib.it/retrieve/2fd7b446-18fd-4385-911e-8f759feb17cb/Rovida-2024-IWSPA%202024-VoR.pdf
- **Code:** https://github.com/narger-ef/FHE-BERT-Tiny
- **Version and date read:** Published version, full text. Read 2026-12-13 through a web reader that returns extracted text, not by opening the PDF. Numbers and section references come from that extraction and should be checked against the PDF when the rung that depends on them is worked.
- **Relevant to:** Rung 3. **The nearest published neighbour to the Capstone.**

## In one paragraph

A complete, working, public example of what Phase 1 is aiming at, for one fixed question. A two-layer transformer decides whether an encrypted sentence is positive or negative. The Querier turns words into numbers and encrypts; an Honest-but-Curious Host runs both layers on ciphertext; one encrypted answer comes back. No retraining of the model, no help from the Querier along the way, and it runs on a laptop.

## Claims

- Accuracy on SST-2 (validation set): 0.837 plaintext; 0.815 with pre-computed normalisation; 0.790 fully encrypted. *Measured, Table 2, §3.2 to §3.3.*
- The abstract describes this as no significant loss. A drop of 0.047 is what the table shows.
- Most of the error comes from the approximated division in the second layer's attention. *Asserted with evidence, §3.3.*
- Running time rises in a straight line with the number of tokens; roughly 200 to 600 s for 10 to 40 tokens. *Measured, Figure 16; read off the axis, no exact figures in the text.* Apple M1 Pro, about 18 GB of memory.
- 128-bit security at ring dimension $2^{16}$. *Asserted, §3.1.* The repository's default mode is faster and weaker; `--secure` selects 128-bit.
- "First BERT circuit based on HE" (§1.2). *Asserted.* [THE-X](2022-chen-thex.md) is earlier but needed the Querier's help.

## Key definitions and equations

Not transcribed exactly. In words:

- **Softmax** (§2.2.1, Eqs. 1 to 2): the exponential is computed as a short series raised to a power; the division uses a Chebyshev polynomial.
- **Layer normalisation** (§2.2.2, Eq. 4): the mean and the one-over-square-root are worked out in advance from the training set and stored as constants. This removes four inverse square roots.
- **GELU** (§2.3, Eq. 5) and **tanh** (§2.3.2): Chebyshev polynomials.

Polynomial sizes (Table 1): degree 119 for division in layer 1, degree 200 in layer 2 (over the range 3 to 130,000), degree 300 for tanh. These ranges were found by experiment.

## The split between Querier and Host

- Querier: tokenise, look up embeddings in a table of about 16 MB, encrypt (§1.3, §2.2). Decrypt one ciphertext and compare two numbers (§3.3).
- Host: both encoder layers, pooler, two-output head, all encrypted.
- Threat model: honest-but-curious server (§3.3).

## Depends on

[CKKS](2017-cheon-ckks.md) in its RNS form, with bootstrapping, through the OpenFHE library (§1.4, §3). Circuit depth 24 (§3.1). [The transformer](2017-vaswani-attention.md).

## Leaves open

- At most 128 tokens (§3.1).
- The polynomial ranges were tuned by hand on this data and "may not generalise" (§2.2.1, §3.1).
- Pre-computed normalisation statistics tie the encrypted model to its training data.
- Agreement between encrypted and plaintext answers is not reported; only accuracy of each.
- The fixed question is built into the model. It is not an input.

## What it means for us (ours)

- Our first success test asks for 99% agreement. This paper lost 4.7 points of accuracy. The gap is the main technical risk the Syllabus found.
- Because we train our own model, we can avoid the piece that caused most of the loss (see [Rho et al.](2025-rho-encryption-friendly-llm.md), attention with no division).
- The repository is C++. Phase 1 is Python. Running it is "see it work"; rebuilding is ours to do.

## Checked ourselves

Nothing yet. Running the repository is step 0.1 of the reading list.

## Glossary mapping

"Client" = **Querier**. "Server" = **Host**. "Honest-but-curious server" = **Honest-but-Curious Host**.

# TenSEAL: A Library for Encrypted Tensor Operations Using Homomorphic Encryption

- **Authors, year, venue:** Ayoub Benaissa, Bilal Retiat, Bogdan Cebere, Alaa Eddine Belfedhal. arXiv preprint, 2021. No conference or journal listed.
- **Link:** https://arxiv.org/abs/2104.03152
- **Version and date read:** v2 (2021-04-28), full text via ar5iv. Read 2026-12-13 through a web reader that returns extracted text, not by opening the PDF. Numbers and section references come from that extraction and should be checked against the PDF when the rung that depends on them is worked.
- **Relevant to:** Rungs 1 and 2; the library decision.

## In one paragraph

A Python and C++ library that wraps Microsoft SEAL so that encrypted vectors and tensors can be used much like ordinary ones. The paper shows a small image network running on an encrypted digit in about a second.

## Claims

- Encrypted evaluation of a small convolutional network on MNIST: 1,456 ms on 8 virtual CPUs, 887 ms on 16. *Measured, §5, Table 2.* The abstract's "less than a second" holds only on 16.
- Accuracy 97.7% in the clear, 97.4% encrypted. *Measured, §5.*
- 427 KB of communication. *Measured, Table 2.*
- 128-bit security at the parameters used (polynomial degree 8192, six multiplications). *Asserted, §5.*

## Key definitions and equations

None transcribed. The objects that matter (§2): a *context* holding keys and settings; `CKKSVector`, one ciphertext holding a list of real numbers; `CKKSTensor`, an N-dimensional version.

## Depends on

[CKKS](2017-cheon-ckks.md), via Microsoft SEAL 3.6. The square activation from [CryptoNets](2016-giladbachrach-cryptonets.md).

## Leaves open

- CKKS here is levelled: the parameters fix how many multiplications are possible, which caps model depth (§6). Bootstrapping is not mentioned anywhere in the paper.
- "Stacking two convolutions is not possible" (§3.2).
- The paper is inconsistent about integer (BFV) types: §2.3 lists none, a figure caption mentions one. The current repository README lists both BFV and CKKS types.

## Current state of the library (not from the paper)

From the repository README as read 2026-12-13: requires Python 3.11 or newer; tutorials are "Getting Started", "Training and Evaluation of Logistic Regression on Encrypted Data", "Working with Approximate Numbers", "Benchmarks" and "Encrypted Convolution on MNIST"; the README itself flags its Docker images and one of its two build systems as unmaintained. Release dates were not visible.

## Checked ourselves

Nothing yet. Not yet installed on the local PC.

## Glossary mapping

None needed.

# CryptoNets: Applying Neural Networks to Encrypted Data with High Throughput and Accuracy

- **Authors, year, venue:** Ran Gilad-Bachrach, Nathan Dowlin, Kim Laine, Kristin Lauter, Michael Naehrig, John Wernsing. ICML 2016, PMLR 48:201-210.
- **Link:** https://proceedings.mlr.press/v48/gilad-bachrach16.html
- **Version and date read:** Published PDF, full text. Read 2026-12-13 through a web reader that returns extracted text, not by opening the PDF. Numbers and section references come from that extraction and should be checked against the PDF when the rung that depends on them is worked.
- **Relevant to:** Rung 2.

## In one paragraph

The first well-known demonstration that a trained neural network can be run on encrypted inputs. A data owner encrypts images of handwritten digits, a cloud service runs the network without the key, and only the owner can read the predictions. To make that possible the network is reshaped: every operation that is not addition or multiplication is replaced by one that is.

## Claims

- 99% accuracy on MNIST (105 errors in 10,000). *Measured, §4.* The paper does not clearly say this was measured on the encrypted pipeline and not just the plaintext network.
- 250 s to apply the network to a batch of up to 4,096 images; about 59,000 predictions per hour on one PC. *Measured, §4.1, Table 2.* The time is the same for 1 image or 4,096.
- Encryption 44.5 s, decryption 3 s per batch. *Measured, Table 2.*
- 367.5 MB sent to the cloud per batch, 4.7 MB back. *Measured, §4.3, Table 3.*
- The cloud learns only that a prediction was made. *Asserted, §1 and §5.* No formal adversary model is given.

## Key definitions and equations

No numbered equations for the activation. Inline in §2:

$$\mathrm{sqr}(z) := z^2$$

The network's "bend" is replaced by squaring, "the lowest-degree non-linear polynomial function" (§2).

Other reshaping (§2, §4.2):

- Max pooling becomes a scaled average.
- The final sigmoid is dropped at prediction time, because the largest output is the same with or without it.
- Consecutive linear layers are merged into one.

## Depends on

A levelled scheme called YASHE' and the SEAL library (§1, §3). Batching many values into one ciphertext (§3.2.4).

## Leaves open

- Deeper networks: "for even deeper nets (10 to 20 layers) something else will be needed" (§5).
- Training on encrypted data (§5).
- The scheme is levelled: the depth must be known in advance (§1). Bootstrapping is not used.
- Squaring has an unbounded slope, which makes training unstable (§2).

## Checked ourselves

Nothing yet.

## Glossary mapping

"Data owner" = **Querier**. "Cloud" = **Host**. The setting is **Encrypted Decision Inference** with weights in the clear.

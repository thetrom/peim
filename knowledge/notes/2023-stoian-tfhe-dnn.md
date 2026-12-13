# Deep Neural Networks for Encrypted Inference with TFHE

- **Authors, year, venue:** Andrei Stoian, Jordan Frery, Roman Bredehoft, Luis Montero, Celia Kherfallah, Benoit Chevallier-Mames (Zama). arXiv preprint, 2023.
- **Link:** https://arxiv.org/abs/2302.10906
- **Version and date read:** v1 (2023-02-13), full text via ar5iv. Read 2026-12-13 through a web reader that returns extracted text, not by opening the PDF. Numbers and section references come from that extraction and should be checked against the PDF when the rung that depends on them is worked.
- **Relevant to:** Rung 2 (contrast); the scheme-family decision.

## In one paragraph

How to build neural networks that fit the other style of FHE, [TFHE](2018-chillotti-tfhe.md). TFHE computes exactly, on small whole numbers, and can apply any lookup table when it resets noise. So the network is trained from the start to use very few bits per number, and every non-linear step becomes a table lookup. The results match the unencrypted network, but each lookup is slow.

## Claims

- Networks can be trained with weights and activations under 4 bits using quantisation-aware training. *Measured, §3.*
- Encrypted results match clear results, up to a chosen error rate such as one in a million per inference. *Asserted, §4 and §6.*
- MNIST, small fully connected network: 92.2% in 31 s; 97.1% in 300 s. Six-layer convolutional network: 98.7% in 5,072 s. *Measured, §5, on an 8-core laptop CPU with 16 threads.*
- A nine-layer network on CIFAR-10: 87.5%, about 1.8 million seconds. *Estimated, not measured (§5).*

## Key definitions and equations

Equations 1 to 3 (§4) split each layer into an integer sum over encrypted inputs with clear weights, followed by a one-input function done as a table lookup. Not transcribed.

## Depends on

[TFHE](2018-chillotti-tfhe.md); programmable bootstrapping (Chillotti, Joye, Paillier, ePrint 2021/091, abstract read); the Concrete and Concrete ML libraries.

## Leaves open

- Speed. Hours for a modest image network.
- Only up to nine layers and two image tasks. No text models.
- Lookup cost grows with the number of bits (§3).

## Checked ourselves

Nothing yet.

## What it means for us (ours)

The hardware in §5 is almost exactly Hector's PC (8 cores, 16 threads), which makes these the most directly transferable timings in the knowledge base.

## Glossary mapping

None needed.

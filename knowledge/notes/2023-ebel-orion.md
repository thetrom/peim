# Orion: A Fully Homomorphic Encryption Framework for Deep Learning

- **Authors, year, venue:** Austin Ebel, Karthik Garimella, Brandon Reagen (NYU). arXiv 2023, v3. The page read lists no venue.
- **Link:** https://arxiv.org/abs/2311.03470 . Code: https://github.com/baahl-nyu/orion
- **Version and date read:** v3, via ar5iv. **First 100,000 of about 120,000 characters; the extraction stopped in §4.1**, so the evaluation, hardware, accuracy and limitations were not read. Read 2026-12-13 through a web reader that returns extracted text and answers questions about it, not by opening the PDF. The reader stops at 100,000 characters. Numbers and section references come from that extraction and should be checked against the PDF before anything is built on them.
- **Relevant to:** the library decision record; Rung 2 and Rung 3 as a possible "see it work" tool.

## In one paragraph

A framework that takes a neural network written in PyTorch and produces a CKKS program for it, deciding by itself how to pack the data, where to bootstrap, and how to keep the scales consistent. It is the clearest example of the "compiler does the hard choices" direction for deep learning.

## Claims

- "Orion accepts deep neural networks written in PyTorch and translates them into efficient FHE programs"; it works with existing training scripts and can load standard pre-trained weights (§1). *Asserted.*
- Bootstrap placement is fully automatic, done as a shortest-path search, with no user input (§1). 1.94 seconds for ResNet-20 and 11.0 seconds for ResNet-110. *Measured.*
- 2.38x faster than Fhelipe on ResNet-20 (abstract). 37 bootstraps for ResNet-20 against Fhelipe's 58; 351 for ResNet-50 on ImageNet against HeLayers' 8,480 (§1). *Measured.*
- Demonstrated on ResNet-50 on ImageNet and on a 139-million-parameter object detector (abstract). *Measured; runtimes not read.*
- Threat model: weights in the clear, inputs encrypted (§3). This is the Phase 1 setting.

## Key definitions and equations

Not transcribed.

## Depends on

[CKKS](2017-cheon-ckks.md) with bootstrapping; earlier compilers (CHET, EVA, HeLayers, Fhelipe).

## Leaves open

- **The text read does not mention transformers.** Whether Orion can compile attention is unknown to us; check the repository before proposing it for Rung 3.
- The backend library was not named in the text read.

## Checked ourselves

Nothing yet.

## Glossary mapping

None needed.

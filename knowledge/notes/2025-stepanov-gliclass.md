# GLiClass: Generalist Lightweight Model for Sequence Classification Tasks

- **Authors, year, venue:** Ihor Stepanov, Mykhailo Shtopko, Dmytro Vodianytskyi, Oleksandr Lukashov, Alexander Yavorskyi, Mykyta Yaroshenko. arXiv preprint, 2025.
- **Link:** https://arxiv.org/abs/2508.07662
- **Code:** https://github.com/Knowledgator/GLiClass
- **Version and date read:** v1 (2025-08-11), full PDF text. Read 2026-12-13 through a web reader that returns extracted text, not by opening the PDF. Numbers and section references come from that extraction and should be checked against the PDF when the rung that depends on them is worked.
- **Relevant to:** Rung 3: how to make the Question an input.

## In one paragraph

An open model with nearly the interface we want. Give it a piece of text and a list of candidate labels written in plain words; it runs once and returns a score for every label. The labels are not baked into the model: they are part of the input. That is what lets one model answer questions it was never specifically trained on, and it is the published pattern closest to "State plus Question in, Decision out".

## Claims

- All labels are scored in one forward pass. *By design, §2.1.*
- Average F1 across benchmarks: 0.7193 for the largest model, 0.4900 for the smallest ("edge", 32.7 million parameters). *Measured, Tables 2 and 3.*
- Beats the strongest cross-encoder (0.6821) at the large size. *Measured, Table 4.*
- With 128 labels, the edge model still handles 82.64 examples per second; a cross-encoder falls to 0.47. *Measured, Table 6.*

## Key definitions and equations

Not transcribed. In words (§2.1):

1. Each candidate label gets a special marker token and is joined to the text (§2.1.2).
2. One bidirectional encoder reads text and labels together (§2.1.3).
3. A summary is pooled for the text and one for each label (§2.1.4).
4. Each label's score is a dot product between its summary and the text's, divided by a temperature (Eq. 1). An alternative uses a small network (Eq. 2).

## Depends on

GLiNER (Zaratiana et al. 2023, abstract read); BERT-style encoders (DeBERTa, ModernBERT); [the transformer](2017-vaswani-attention.md).

## Leaves open

- **Calibration varies across datasets** (§4 to §5). The scores are not yet honest probabilities.
- Very large label sets hit the input length limit (§4).
- Nothing about encryption.

## What it means for us (ours)

- Steps 1 to 3 are an ordinary encoder, so everything in [FHE-BERT-Tiny](2024-rovida-fhe-bert-tiny.md) applies. Step 4, a dot product of two encrypted summaries, is one encrypted-times-encrypted multiplication per label: allowed, and only once at the end.
- If the Querier encrypts the joined input, the Question is hidden along with the State.
- The smallest GLiClass is far larger than the two-layer model shown to run on a laptop. The Capstone would borrow the pattern, not the model.

All three are untested reasoning.

## Checked ourselves

Nothing yet.

## Glossary mapping

"Text" = **State**. "Label" = close to a **Question**, but a label is a bare category name where our Question is typed. "Score" = the probability part of a **Decision**, once calibrated.

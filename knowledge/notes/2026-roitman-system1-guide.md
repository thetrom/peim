# The Hitchhiker's Guide to System 1 Models: Fast Decision-Making Beyond LLMs

- **Authors, year, venue:** Haggai Roitman. arXiv preprint, 2026. Single author, no affiliation given, not peer reviewed.
- **Link:** https://arxiv.org/abs/2610.33775
- **Version and date read:** v2 (2026-10-29), "Version 1.1". **First 100,000 characters only; the text read stops in §6.1.3.** Sections 6.2 onward were seen only as table-of-contents headings. Read 2026-12-13 through a web reader that returns extracted text, not by opening the PDF. Numbers and section references come from that extraction and should be checked against the PDF when the rung that depends on them is worked.
- **Relevant to:** The Capstone's model design.

## In one paragraph

A book-length survey that takes the "System One" label from the Jev announcement and uses it to gather a much older family of models: anything that maps an input to a bounded, structured decision without generating words one at a time. It is the only document found that places Jev among published, open work.

## Claims

- **Definition** (§2.4): a System 1 model has (a) an interface that returns a bounded, structured decision, and (b) non-autoregressive or few-pass computation. Speed, cost and calibration are things to measure, not part of the definition.
- **Five families** (§3, Fig. 3): I encoder classifiers (BERT and descendants); II reward models; III non-autoregressive engines (Jev and others); IV contrastive models; V extraction models (GLiNER and descendants). *Classification.*
- **Jev's architecture** (§6.1.1 to §6.1.2): a shared bidirectional encoder, a head selector, and three heads for Choice, Score and Noul. *Asserted. The source for this is not clear from the text read, and [TypeSafe's own post](2026-typesafe-jev.md) discloses no architecture.* Treat as unconfirmed.
- **Calibration** (§2.3): defined; measured by Brier score, log-loss and expected calibration error; fixed after the fact by temperature scaling and similar methods.
- A training loss built from proper scoring rules does not by itself guarantee a calibrated model in use (§6.1.3). *Stated.*
- Indicative response times of 5 to 50 ms for encoder classifiers (Table 3). *The author says these depend on hardware.*

## Key definitions and equations

Not transcribed.

## Depends on

BERT; calibration work including Guo et al. 2017; GLiNER.

## Leaves open

From the table of contents (§16), not read: calibration under changing data; standard decision interfaces; images; **privacy**; theory.

Not read, and worth reading next: §6.2 and §10.3 on how RLCD training works; §6.6 "OpenJev-RLCD", described in the contents as the first open implementation of that training; the open-source model list in Appendix A.

## What it means for us (ours)

"Privacy" appears in this survey only as an open problem heading. That is weak support, from a table of contents, for the idea that Decision Models under encryption are not yet well explored.

## Checked ourselves

Nothing yet.

## Glossary mapping

"System 1 model" is broader than our **Decision Model**: it includes models with no Question input at all. Its "Noul" primitive = a yes/no **Question**.

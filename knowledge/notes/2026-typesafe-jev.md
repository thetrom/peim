# Introducing System One Models & Jev

**This is a company announcement, not a paper.** It is in the knowledge base because the project's Decision Model borrows its interface. Nothing in it has been independently verified.

- **Authors, year, venue:** Diogo Almeida, founder of TypeSafe AI. Company blog, 2026-09-15.
- **Link:** https://typesafe.ai/blog/introducing-system-one-models-and-jev
- **Version and date read:** Read 2026-12-13 through a web reader. Also read: commentary at [DataCamp](https://www.datacamp.com/blog/system-one-models-jev) and [DigitalOcean](https://www.digitalocean.com/resources/articles/what-is-jev).
- **Relevant to:** The Capstone's interface. Inspiration only.

## In one paragraph

Jev is a hosted model that does not write text. It is given some unstructured State and a set of typed Questions, and returns typed answers with probabilities, all in one pass. The maker calls this class "System One models", after Kahneman's fast and slow thinking, and describes a call as "a frontier-intelligence function call: unstructured state in, typed probabilistic decisions out."

## Claims

All by the maker unless marked.

- The possible outputs and their structure are fixed before the call; no free text is generated. *Asserted.*
- All outputs come from a single query, not word by word ("parallel sampler"). *Asserted.*
- TypeSafe built "a new model architecture, parallel sampler for maximum efficiency, and training method". *Asserted. No further detail.*
- Trained with "Reinforcement Learning for Calibrated Decisions (RLCD)", aiming at "answers with epistemically honest probabilities". *Asserted. No algorithm given.*
- 70 to 500 ms per response. *Measured by the maker, from a laptop.*
- Matches large language models on these tasks. *Measured by the maker, on its own four-workflow evaluation, with reference answers taken from other AI models. The post acknowledges this may bias the result.*
- Commentary reports 67.8% accuracy for Jev against 67.9 to 74.1% for the compared models on that evaluation. *Secondary (DataCamp).*
- Zero malformed outputs. *Asserted from the fixed output format, not measured. This is about format, not about being right.*
- Text only; the Doom demonstration fed it text, not images. *Stated.*

## Not disclosed

Whether it is a transformer; encoder or decoder; size; training data; how RLCD works; any independent evaluation. There is no paper. Commentary says observers suspect a transformer built on an open-weight language model and that TypeSafe has not confirmed it (DigitalOcean, secondary).

One preprint describes an architecture for it: see [Roitman's guide](2026-roitman-system1-guide.md). Unconfirmed by TypeSafe.

## Key definitions and equations

None published.

## Depends on

Nothing cited. The post references Kahneman's *Thinking, Fast and Slow* for the name of the class and the economist Jevons for the name of the model.

## Leaves open

Everything about how it works.

## Checked ourselves

Nothing. Access is by waitlist.

## Glossary mapping

Its "state" = our **State**. Its "typed questions" = our **Questions**. Its typed answers with probabilities = our **Decisions**. Commentary names its question types Choice, Score and "Noul" (yes/no); the post itself gives no formal list. "System One model" is close to our **Decision Model**; we keep our term.

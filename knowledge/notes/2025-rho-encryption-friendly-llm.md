# Encryption-Friendly LLM Architecture

- **Authors, year, venue:** Donghwan Rho, Taeseong Kim, Minje Park, Jung Woo Kim, Hyunsik Chae, Ernest K. Ryu, Jung Hee Cheon. ICLR 2025 (venue from the ICLR proceedings listing).
- **Link:** https://arxiv.org/abs/2410.02486
- **Version and date read:** v2 (2025-02-21), HTML version, **first 100,000 of about 120,000 characters**. §5.3, §6 and the accuracy tables were not read. Read 2026-12-13 through a web reader that returns extracted text, not by opening the PDF. Numbers and section references come from that extraction and should be checked against the PDF when the rung that depends on them is worked.
- **Relevant to:** Rung 3 (model design); Phase 4 (it fine-tunes on encrypted data).

## In one paragraph

Instead of forcing a standard transformer through encryption, redesign the transformer so encryption suits it. Two changes: fine-tune only a small add-on to the weights (LoRA), so most multiplications are by clear numbers; and replace softmax attention with a "Gaussian kernel" that needs an exponential but no division. One of the authors is a co-inventor of CKKS.

## Claims

- 6.94 times faster fine-tuning and 2.3 times faster inference. *Measured, abstract and §1.2.* The baseline for the ratios was not in the text read.
- Multiplying by a clear matrix is about 4.58 times faster than by an encrypted one (0.275 s against 1.259 s). *Measured, Table 1a.*
- Gaussian-kernel attention is 6.24 times faster than softmax (1.44 s against 8.99 s). *Measured, Table 1b.*
- "Performance comparable to plaintext models." *Asserted in the abstract; the tables were not read.*

## Key definitions and equations

Not transcribed exactly: the reader restated them. In words:

- **LoRA** (§3): a weight matrix $W$ in the clear plus a small learned correction $AB$. Computing $XW + (XA)B$ keeps the large multiplication cheap.
- **Gaussian-kernel attention** (§4, Eq. 2): the weight between two words is the exponential of minus their squared distance, with no step that makes the weights sum to one. No division.
- The exponential is approximated as $(1+x/2^k)^{2^k}$ (§4).

## Depends on

[CKKS](2017-cheon-ckks.md) through the HEaaN library; eight RTX 4090 GPUs (§5.1). [The transformer](2017-vaswani-attention.md).

## Leaves open

- Protecting the weights is explicitly not addressed (§2.1).
- Semi-honest threat model only (§2.1).
- Evaluated on a two-layer model, though with full-size layers (width 768), not a tiny one (§5.1).
- Anything in §5.3 and §6. Not read.

## What it means for us (ours)

This is the published basis for designing the Capstone's model for encryption from the start. The division it removes is the same operation [FHE-BERT-Tiny](2024-rovida-fhe-bert-tiny.md) blames for most of its accuracy loss. Whether that helps a small model reach 99% agreement is untested.

## Checked ourselves

Nothing yet.

## Glossary mapping

"Client" = **Querier**. "Server" = **Host**. Encrypted fine-tuning data is a step towards **Private Training**.

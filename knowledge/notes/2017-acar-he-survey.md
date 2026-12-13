# A Survey on Homomorphic Encryption Schemes: Theory and Implementation

- **Authors, year, venue:** Abbas Acar, Hidayet Aksu, A. Selcuk Uluagac, Mauro Conti. arXiv preprint, 2017. The page read lists no venue.
- **Link:** https://arxiv.org/abs/1704.03578
- **Version and date read:** v2, via ar5iv. **First 100,000 of about 120,000 characters, and the extraction stopped inside §3.1.4**, so the sections on somewhat and fully homomorphic schemes, on implementations (§4) and on research directions (§5) were not read. Read 2026-12-13 through a web reader that returns extracted text and answers questions about it, not by opening the PDF. The reader stops at 100,000 characters. Numbers and section references come from that extraction and should be checked against the PDF before anything is built on them.
- **Relevant to:** the history layer of the [field map](../FIELD-MAP.md); Rung 1.

## In one paragraph

A survey that tells the story of homomorphic encryption in three stages: schemes that support one kind of operation, schemes that support two kinds but only a limited number of times, and schemes that support everything. It is the cleanest source for the vocabulary of the thirty years before Gentry.

## Claims

- Three classes, defined in §1. *Asserted (definitions).*
  - Partially homomorphic: "allows only one type of operation with an unlimited number of times".
  - Somewhat homomorphic: "allows some types of operations with a limited number of times".
  - Fully homomorphic: "allows an unlimited number of operations with unlimited number of times".
- Early partial schemes and what each can do (§3.1.1 to §3.1.4): RSA (1978), multiplication only; Goldwasser-Micali (1982), XOR, that is addition on single bits; ElGamal (1985), multiplication, "does not support addition operation over ciphertexts"; Benaloh (1994), addition. *Asserted, citing the original papers.*
- Gentry's 2009 scheme was the first plausible fully homomorphic one, but "conceptually and practically not a realistic scheme", with a bootstrapping step "too costly in terms of computation" (§1). *Asserted.*
- In early somewhat homomorphic schemes the ciphertext "grows with each homomorphic operation", which limits how many operations can be done (§1). *Asserted.*

## Key definitions and equations

None transcribed.

## Depends on

The original scheme papers. In the graph: [Rivest, Adleman, Dertouzos 1978](../graph/papers.yaml), Paillier 1999, Gentry 2009.

## Leaves open

- Written in 2017, so it predates CKKS bootstrapping, TFHE's maturity, and everything in private transformer inference.
- We did not read its treatment of Paillier, BGN, or the FHE families. For those use [Marcolla et al. 2022](../graph/papers.yaml) (abstract only so far).

## Checked ourselves

Nothing yet.

## Glossary mapping

"PHE", "SWHE", "FHE" are the paper's terms. The graph calls them `additive-he`, `levelled-he`, `fhe`.

# SoK: Fully Homomorphic Encryption Compilers

- **Authors, year, venue:** Alexander Viand, Patrick Jattke, Anwar Hithnawi. IEEE S&P 2021 (venue from the DOI 10.1109/SP40001.2021.00068 shown on the arXiv page).
- **Link:** https://arxiv.org/abs/2101.07078
- **Version and date read:** v1, via ar5iv. **First 100,000 of about 120,000 characters; the extraction stopped in §VIII.A**, so the paper's recommendations and conclusions were not read. Read 2026-12-13 through a web reader that returns extracted text and answers questions about it, not by opening the PDF. The reader stops at 100,000 characters. Numbers and section references come from that extraction and should be checked against the PDF before anything is built on them.
- **Relevant to:** the library decision record; Rung 1 and Rung 2.

## In one paragraph

The standard map of FHE software as of 2021. It separates libraries (which give you the raw operations and leave the hard choices to you) from compilers (which make those choices for you), names the five engineering problems every FHE developer hits, and runs the tools on real tasks.

## Claims

- Libraries "implement the underlying cryptographic operations of an FHE scheme and expose a higher-level API"; the developer manages ciphertext maintenance (§V). Compilers are "tools that provide a high-level abstraction" and usually sit on top of a library (§VI). *Asserted (definitions).*
- Five engineering challenges (§III). *Asserted, with evidence from the experiments.*
  - A. Parameter selection: parameters are specific to the computation, and worst-case analyses are "impractically conservative".
  - B. Encoding: what a plaintext can hold often does "not match the intended application semantics exactly".
  - C. Data-independent computation: no branching on encrypted data; if/else must be emulated; arithmetic circuits are limited to polynomial functions.
  - D. SIMD batching: "potentially the most important optimization technique".
  - E. Ciphertext maintenance: relinearisation, modulus switching or rescaling, and bootstrapping must be called explicitly.
- Libraries surveyed (Table I): concrete, FHEW, FV-NFLlib, HEAAN, HElib, lattigo, PALISADE, SEAL, TFHE on CPU; cuFHE and nuFHE on GPU. Compilers (Table II): Alchemy, Cingulata, E3, EVA, Marble, Ramparts, CHET, nGraph-HE, SEALion. *Measured for the subset that was publicly available.*
- A rule of thumb: a computation that takes more than "a few hundred milliseconds" unencrypted is unlikely to be practical under FHE today, meaning 2021 (§VIII.A). *Asserted.*
- CKKS is "formally speaking not an FHE scheme" because its results are approximate. *Asserted.*

## Key definitions and equations

None transcribed.

## Depends on

The scheme papers ([CKKS](2017-cheon-ckks.md), [TFHE](2018-chillotti-tfhe.md), BFV, BGV) and each tool's own paper.

## Leaves open

- Considers only the two-party, FHE-only setting, and leaves out circuit privacy, noting noise flooding would address it in practice.
- No standard benchmarks existed. [Gouert et al. 2023](../graph/papers.yaml) later built one.
- It is from 2021: OpenFHE, TFHE-rs, HEIR, Orion and every GPU library in the graph came after. Its tool list is history; its five challenges are not.

## Checked ourselves

Nothing yet.

## Glossary mapping

The paper's "client" and "server" are our **Querier** and **Host**.

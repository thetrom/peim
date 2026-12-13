# HEIR: A Universal Compiler for Homomorphic Encryption

- **Authors, year, venue:** Asra Ali, Jaeho Choi, Bryant Gipson, Shruthi Gorantala, Jeremy Kun, and others, mainly at Google with co-authors from Moreh, KAIST, KU Leuven, UCSB, Intel, Michigan and Tsinghua. arXiv preprint, 2025.
- **Link:** https://arxiv.org/abs/2508.11095 . Code: https://github.com/google/heir
- **Version and date read:** v1, HTML version. Main body (§1 to §8) read in full; the reference list was cut off. Read 2026-12-13 through a web reader that returns extracted text and answers questions about it, not by opening the PDF. The reader stops at 100,000 characters. Numbers and section references come from that extraction and should be checked against the PDF before anything is built on them.
- **Relevant to:** the library decision record; the software layer of the field map.

## In one paragraph

A compiler framework that sits between "what you want to compute" and "which FHE library or chip runs it". It is built on MLIR, the same compiler infrastructure used across machine learning, and can emit code for several libraries and several hardware accelerators from one description.

## Claims

- Built on MLIR, with layers ("dialects") from a generic "secret" wrapper down to scheme-specific and polynomial-arithmetic levels (§4). *Asserted (design).*
- Schemes: BGV, BFV (as a special case of BGV), CKKS, CGGI (§4.3). Library targets: OpenFHE, Lattigo, TFHE-rs, Jaxite (§4.4). *Asserted.*
- Hardware targets: Belfort FPGA, Optalysys optical accelerator, Google TPU v6e, Niobium BASALISC, Intel HERACLES, Cornami (§7). *Asserted.*
- Front-ends: Python, through a decorator; partial support for importing trained ML models (StableHLO). C++ and ONNX are proposed, not built (§4.6).
- Has ported "the complete functionality of the HECO compiler" (§5.5) and adapted ideas from Fhelipe and EVA (§5).
- The authors say HEIR "does not definitively solve" the core compilation challenges (§4).

## Key definitions and equations

None.

## Depends on

[HECO, EVA, the Google transpiler, OpenFHE](../graph/papers.yaml); MLIR.

## Leaves open

- **No performance results are reported.** The examples show pipelines and generated code only.
- No bootstrapping for BGV or BFV (§5.1). CKKS parameter selection is not fully automatic (§5.2). Polynomial approximations need the user to give degree and range (§5.4). Loops need fixed bounds (§5.5).
- The claim that it is becoming the default compiler is the authors' own.

## Checked ourselves

Nothing yet.

## Glossary mapping

None needed.

# Homomorphic Encryption for Arithmetic of Approximate Numbers (CKKS)

- **Authors, year, venue:** Jung Hee Cheon, Andrey Kim, Miran Kim, Yongsoo Song. ASIACRYPT 2017.
- **Link:** https://eprint.iacr.org/2016/421
- **Version and date read:** ePrint 2016/421, last revised 2017-09-08. **Abstract page only.** Read 2026-12-13 through a web reader that returns extracted text, not by opening the PDF. Numbers and section references come from that extraction and should be checked against the PDF when the rung that depends on them is worked.
- **Relevant to:** Rung 1; the scheme-family decision.

## In one paragraph

A way to encrypt lists of real (in fact complex) numbers so that they can be added and multiplied while encrypted, giving answers that are slightly inexact, the way a calculator rounds. The key idea is to stop fighting the noise that encryption adds and instead treat it as part of the rounding error. A step called rescaling shrinks the numbers after each multiplication so the error stays small relative to the value.

## Claims

All from the abstract.

- Supports approximate addition and multiplication of encrypted messages. *Proved (in the paper; not read).*
- A rescaling procedure reduces the ciphertext modulus and with it the size of the plaintext. *Proved.*
- A batching technique packs a vector of complex numbers into one ciphertext. *Proved.*
- The ciphertext modulus needed grows linearly with the depth of the computation. *Proved.*
- Precision loss is at most about one bit more than ordinary floating-point arithmetic. *Asserted in the abstract; support not read.*
- Applied to inverse, exponential, logistic function and discrete Fourier transform. *Measured (not read).*

## Key definitions and equations

Not transcribed. The full text could not be read automatically (the IACR archive blocks automated PDF access). To be filled in during Rung 1.

## Depends on

Ring learning with errors (RLWE) and earlier levelled schemes. Not yet read.

## Leaves open

- The original scheme is levelled: the depth must be chosen in advance. Bootstrapping for CKKS came in later papers, not yet read.
- Security when decrypted results are shared: see [Li and Micciancio](2021-li-ckks-passive-security.md).

## Checked ourselves

Nothing yet.

## Glossary mapping

None needed yet. "Rescaling" and "level" are the paper's terms and have no glossary entry; add them when Rung 1 sharpens them.

# TFHE: Fast Fully Homomorphic Encryption over the Torus

- **Authors, year, venue:** Ilaria Chillotti, Nicolas Gama, Mariya Georgieva, Malika Izabachène. Journal of Cryptology, 2019 (full version of ASIACRYPT 2016 and 2017 papers).
- **Link:** https://eprint.iacr.org/2018/421
- **Version and date read:** ePrint 2018/421, revised 2019-04-02. **Abstract page only.** Read 2026-12-13 through a web reader that returns extracted text, not by opening the PDF. Numbers and section references come from that extraction and should be checked against the PDF when the rung that depends on them is worked.
- **Relevant to:** Rung 1 (what resets noise); the scheme-family decision.

## In one paragraph

A scheme that works on single bits or very small numbers and makes the noise-resetting step, bootstrapping, fast enough to do after every operation. Because every step ends with a reset, a computation can be as long as you like. The same reset can be made to apply a lookup table at no extra cost, which later work calls programmable bootstrapping.

## Claims

All from the abstract.

- Bootstrapping time reduced from 690 ms to 13 ms on a single core. *Measured.*
- Bootstrapping key reduced from 1 GB to 16 MB at the same security level. *Measured.*
- Techniques for packed data, lookup tables and arbitrary functions in levelled mode. *Proved (not read).*
- A "circuit bootstrapping" that takes 137 ms. *Measured.*

## Key definitions and equations

Not transcribed. Full text not read (the IACR archive blocks automated PDF access).

## Depends on

GSW-style encryption and the earlier FHEW scheme, both named in the abstract. Not read.

## Leaves open

From the abstract alone: nothing stated. From [Stoian et al.](2023-stoian-tfhe-dnn.md): values must fit in a few bits, and cost rises with bit width.

## Checked ourselves

Nothing yet.

## Glossary mapping

"Bootstrapping" is the paper's word for what the Phase 1 plan calls "what resets" noise.

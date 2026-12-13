# SoK: Fully Homomorphic Encryption Accelerators

- **Authors, year, venue:** Junxue Zhang, Xiaodian Cheng, Liu Yang, Jinbin Hu, Ximeng Liu, Kai Chen. arXiv 2022, v4 2024; DOI 10.1145/3676955 (the page read does not name the venue).
- **Link:** https://arxiv.org/abs/2212.01713
- **Version and date read:** v4, via ar5iv. **First 100,000 of about 120,000 characters; the extraction stopped in §7.1.** Read 2026-12-13 through a web reader that returns extracted text and answers questions about it, not by opening the PDF. The reader stops at 100,000 characters. Numbers and section references come from that extraction and should be checked against the PDF before anything is built on them.
- **Relevant to:** understanding why FHE is slow; reading any speed claim; hardware questions.

## In one paragraph

A study of fourteen hardware accelerators for FHE that first explains where the time goes, then sorts the accelerators by platform, and benchmarks the open-source ones on the authors' own machines.

## Claims

- Where the time goes. *Measured or cited, as marked in the paper.*
  - Polynomial arithmetic, mainly the NTT, takes about 70% of the time in some scenarios (§4.1.1).
  - Key switching is dominated by NTT and basis conversion, together over 80% of its time (§4).
  - Bootstrapping may take over 90% of end-to-end time (§4).
  - Memory is a bottleneck in its own right: in one example, loading from memory took 11.7 times the compute time (§4.1.2).
- Platforms and named accelerators (§5.1, Table 2): CPU instructions (HEXL); GPU (cuHE/cuFHE, nuFHE, "100x", TensorFHE); FPGA (HEAT, HEAX, HEXL-FPGA, Poseidon, FAB); custom chips (F1, CraterLake, BTS, ARK).
- End-to-end encrypted logistic regression (§6.2, Fig. 8): F1 1024 ms, the 100x GPU work 775 ms, TensorFHE 222 ms, FAB 103 ms, Poseidon 73 ms. *Figures for closed designs are taken from their own papers (§6.1).*
- Custom chips give the best performance but are costly and mostly closed, which hinders reproducibility (§5.3). *Asserted.*

## Key definitions and equations

None transcribed.

## Depends on

The accelerator papers themselves: [F1, BTS, ARK, FAB, HEAX, HEXL](../graph/papers.yaml) (abstracts read), CraterLake (record only).

## Leaves open

- **The text read does not say whether the custom-chip numbers come from simulation or from fabricated chips.** F1's own abstract says cycle-accurate simulation and synthesis. Treat every custom-chip speed-up before Intel's 2026 Heracles prototype as a design result unless its paper says otherwise.
- Hardware is under-used on shallow workloads (CraterLake is slower than F1 at low depth, §5.3).
- Stops at early 2024: no Cheddar, FIDESlib or Heracles.

## Checked ourselves

Nothing yet.

## Glossary mapping

None needed.

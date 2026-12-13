# Revisiting ML Training under Fully Homomorphic Encryption: Convergence Guarantees, Differential Privacy, and Efficient Algorithms

- **Authors, year, venue:** Yvonne Zhou, Mingyu Liang, Ivan Brugere, Danial Dervovic, Yue Guo, Antigoni Polychroniadou, Min Wu, Dana Dachman-Soled. ICML 2026 (venue as stated on the ePrint page).
- **Link:** https://eprint.iacr.org/2026/2073 ; also arXiv:2605.27782
- **Version and date read:** arXiv v1, HTML version. Main text read; cut off in Appendix C.3. Read 2026-12-13 through a web reader that returns extracted text and answers questions about it, not by opening the PDF. The reader stops at 100,000 characters. Numbers and section references come from that extraction and should be checked against the PDF before anything is built on them.
- **Relevant to:** Phase 4 (Private Training); the combination of FHE and differential privacy.

## In one paragraph

Training under encryption has to replace the model's awkward functions with polynomials. This paper asks the question nobody had answered with proof: does training still arrive at a good model when you do that? It proves that it does for a well-behaved class of problems, and then shows how to get differential privacy for the finished model without the one step (per-example clipping) that is ruinously expensive under encryption.

## Claims

- Setting (§1): a client encrypts its data and pre-sampled noise and sends them to an untrusted server; the server runs noisy gradient descent under FHE and returns an encrypted model. The server learns nothing; the decrypted model is differentially private towards whoever uses it later. *Asserted (model).*
- Convergence with polynomial approximations (§3, Theorem 3.3; §4, Theorem 4.1): the approximate gradients are exact gradients of a nearby "surrogate" problem, and the gap to the true optimum is bounded by the approximation error. *Proved, for smooth and strongly convex objectives (proofs not checked).*
- DP without clipping (§5, Theorem 5.1): a barrier term in the objective keeps the model's numbers within a known range, so the polynomial's valid range and the noise level can be fixed in advance. Clipping is avoided because comparisons, square roots and divisions are very costly under FHE. *Proved.*
- A warning: naively swapping in polynomials can break a differential-privacy guarantee (§5). *Asserted with argument.*
- Experiments (§7, Tables 1 and 2). *Measured.* Depth per iteration falls from 24 to 9; at least 3x faster. On MNIST at ring dimension 32768 with 10 threads: 93.99% at 148.2 seconds per iteration, against 93.62% at 600.1 seconds for standard DP-SGD under FHE.

## Key definitions and equations

Not transcribed. The bound in Theorem 3.3 as extracted: $f(w_{g,T}) - f(w^*) \le 2\alpha + (\rho^2 + 2\zeta\rho + \zeta^2)/(2\mu)$. Check against the PDF before use.

## Depends on

[DP-SGD (Abadi et al.)](../graph/papers.yaml); [CKKS](2017-cheon-ckks.md); polynomial approximation.

## Leaves open

- The theory covers smooth convex objectives only, **not neural networks** (§8).
- The paper is internally inconsistent about its accuracy drop (1.82% in §1; 1.61% and 0.01% in §7).
- This is the same lesson as [Li, Micciancio, Schultz, Sorrell 2022](../graph/papers.yaml) from the other side: FHE and differential privacy protect different things, and each can be needed to repair the other.

## Checked ourselves

Nothing yet.

## Glossary mapping

Their "client" is our **Model Owner** (it owns the training data). Their "server" is the **Host**.

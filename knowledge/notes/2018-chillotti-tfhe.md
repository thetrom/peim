# TFHE: Fast Fully Homomorphic Encryption over the Torus

- **Authors, year, venue:** Ilaria Chillotti, Nicolas Gama, Mariya Georgieva, Malika Izabachène. Journal of Cryptology (venue as given on the ePrint page; the PDF does not name it). The paper says of itself that it is "the complete and extended version" of the authors' ASIACRYPT 2016 and ASIACRYPT 2017 papers.
- **Link:** https://eprint.iacr.org/2018/421
- **Version and date read:** ePrint 2018/421 PDF, 62 pages, downloaded by Hector. **Read in part** on 2026-12-14 from text extracted with `pdftotext -layout` (stored at `papers/text/2018-421.txt` in the project files).
  - Read: abstract and Sections 1 to 3 (background, TLWE, TGSW, external product, CMux), Section 4.2 and 4.3 (sample extraction, blind rotation), Section 6.1 (gate bootstrapping), Section 7 (security analysis), Section 8 (parameters and timings), Section 9 up to the last paragraph.
  - **Not read:** Section 4.1 (key switching proofs), all of Section 5 (packing, lookup tables, weighted automata, the TBSR counter), Section 6.2 beyond its opening (circuit bootstrapping algorithm and proof), the appendix figures. Claims about those parts below come from the abstract, the introduction or the results section and are marked.
  - Equations were transcribed from the extracted text. Figures were not seen as images.
- **Relevant to:** Rung 1 (what resets noise); the scheme-family decision.

## In one paragraph

A scheme that encrypts one bit (or a very small number) at a time and makes the noise-resetting step, bootstrapping, fast enough to run after every single logic gate: 13 milliseconds. Because every gate ends with a reset, a computation can be any length without planning its depth in advance. The price is that every gate costs those 13 milliseconds; the paper itself says bootstrapped bit operations are "still about one billion times slower than their plaintext equivalents". The trick inside the reset is to spin an encrypted dial by an encrypted amount and read off the value that lands at the top, which is also how a lookup table can be applied during the reset.

## Claims

- Gate bootstrapping in 13 ms on one core, down from 690 ms for FHEW, with a 16 MB bootstrapping key instead of 1 GB. *Measured, Section 8, on an Intel Core i7-4910MQ at 2.90 GHz.* (The introduction prints the FHEW figure as "0.69ms"; the abstract's 690 ms is the consistent one.)
- All two-input logic gates cost one bootstrapping, 13 ms; a three-input selector (MUX) costs two, 26 ms. *Measured, Table 2.* The table caption adds that on newer processors the same code runs in 7 to 10 ms.
- An external product (the basic building block) takes 34 microseconds. *Measured, Section 8.*
- FHEW can be rewritten using only the external product between a GSW-type ciphertext and an LWE-type ciphertext, and this is where much of the speed-up comes from. *Proved, Theorem 3.13 and the comparison after Theorem 6.2.*
- The output noise of bootstrapping does not depend on the input noise. *Proved, Theorem 6.2 and 6.3: the bounds contain only key and parameter terms.*
- Noise after bootstrapping has standard deviation $4.05\cdot10^{-3}$, giving a wrong-result probability below $2^{-150}$ per gate. *Computed from Theorem 6.3, Section 8.* A run of random circuits with a million gates matched the predicted noise distribution. *Measured, Remark 10 and Figure 10.*
- Security of the implemented parameters: about 159 to 163 bits for the key-switching key and 198 bits for the bootstrapping key, under the paper's own 2016-era attack model. *Estimated, Section 7 and Table 3.* The text gives the key-switching noise as $2.16\cdot10^{-5}$ in one place and $2.43\cdot10^{-5}$ in Table 3, and the security as 159 and as 163; we record both rather than choose.
- Under the cost models of the HE Standard, new parameters ($n=612$, $\alpha=2^{-15}$ for the switch key; $n=1024$, $\alpha=2^{-26}$ for the bootstrapping key) give 128 and 129 bits classical, 90 and 88 bits quantum. *Estimated, Remark 9 and Table 4.* No timings are given for these newer parameters.
- Circuit bootstrapping, which turns an LWE ciphertext back into a GSW-type ciphertext so that levelled circuits can be chained, takes 137 ms at 152-bit security. *Measured, Section 8, Table 8. The algorithm itself (Section 6.2) was not read.*
- An arbitrary 8-bit to 8-bit function costs 1.096 s and a 16-bit to 8-bit function 2.192 s in fully homomorphic mode. *Measured, Section 8. The method (Section 5) was not read.*

## Key definitions and equations

**The torus.** $\mathbb{T} = \mathbb{R}/\mathbb{Z}$: real numbers where only the fractional part counts, like a clock face with circumference 1. In the code these are 32-bit integers, so wrap-around is free (Section 8).

**Encryption (TLWE).** Secret key $s$ is a vector of bits. A ciphertext is a pair $(a, b)$ with $a$ uniformly random on the torus and

$$b = s\cdot a + e + \mu,$$

where $\mu$ is the message and $e$ a small Gaussian error. The **phase** is $\varphi_s(a,b) = b - s\cdot a = \mu + e$; decryption rounds the phase to the nearest allowed message (Section 2.3, Definitions 3.1 and 3.2). The ring version (TRLWE) uses polynomials modulo $X^N+1$ in place of numbers.

**Adding** ciphertexts adds messages and adds noise variances (Fact 3.5).

**TGSW ciphertext and gadget.** A TGSW encryption of a small integer $\mu$ is $C = Z + \mu\cdot H$, where $Z$ is a stack of encryptions of zero and $H$ is the "gadget" matrix holding the powers $1/B_g, \dots, 1/B_g^{\ell}$ (Definition 3.8, Lemma 3.7). Decomposing a ciphertext against the gadget means writing each coefficient in base $B_g$ with $\ell$ digits, rounding off the rest.

**External product** (Definition 3.12): $A \boxdot b = \mathrm{Dec}_{H,\beta,\epsilon}(b)\cdot A$. It multiplies the message of a TGSW ciphertext $A$ into a TLWE ciphertext $b$. Its noise (Corollary 3.14, average case):

$$\mathrm{Var}(\mathrm{Err}(A\boxdot b)) \le (k+1)\ell N\beta^2\,\mathrm{Var}(\mathrm{Err}(A)) + (1+kN)\lVert\mu_A\rVert_2^2\,\epsilon^2 + \lVert\mu_A\rVert_2^2\,\mathrm{Var}(\mathrm{Err}(b)).$$

The point to notice: the noise of $b$ is multiplied only by the size of the message of $A$ (0 or 1 for a bit), so noise grows by addition, not multiplication.

**CMux, the encrypted selector** (Section 3.4): given an encrypted bit $C$ and two ciphertexts $d_0, d_1$,

$$\mathrm{CMux}(C, d_1, d_0) = C \boxdot (d_1 - d_0) + d_0$$

returns $d_1$ if the bit is 1 and $d_0$ otherwise, adding a fixed amount of noise (Lemma 3.16).

**Blind rotation** (Algorithm 4). Start with an accumulator holding a polynomial $v$. For each key bit, use a CMux to multiply the accumulator by $X^{a_i}$ or leave it alone, depending on the encrypted key bit. The result encrypts $X^{-\rho}\cdot v$ with $\rho = b - \sum_i s_i a_i$, which is the (rescaled) phase of the input ciphertext. So the input's phase has been turned into a rotation of $v$, without anyone seeing it.

**Gate bootstrapping** (Algorithm 9): round the input ciphertext's numbers to multiples of $1/2N$; set the test polynomial $v = (1 + X + \dots + X^{N-1})\cdot X^{N/2}\cdot\mu$; blind-rotate it with the bootstrapping key (one TGSW encryption of each secret key bit, Definition 6.1); extract the constant coefficient (Section 4.2); add $(0,\mu)$. The output encrypts 0 or $\mu_1$ according to which half of the circle the input phase was in, with fresh noise. A final key switch returns to the original key (Algorithm 10).

**Gates** (Section 6.1), with bits encoded as $0$ and $\tfrac14$:

- NOT: $(0,\tfrac14) - c$, no bootstrapping.
- AND: $\mathrm{Bootstrap}((0,-\tfrac18) + c_1 + c_2)$.
- NAND: $\mathrm{Bootstrap}((0,\tfrac58) - c_1 - c_2)$.
- OR: $\mathrm{Bootstrap}((0,\tfrac18) + c_1 + c_2)$.
- XOR: $\mathrm{Bootstrap}(2\cdot(c_1 - c_2))$.

**Implemented parameters** (Section 8): $n = 500$, input noise $\alpha = 2^{-7}$; $N = 1024$, $k = 1$; $\ell = 2$, $B_g = 1024$; key switching with $t = 16$ bits. Sizes: a TLWE ciphertext about 2 kB, a bootstrapping key about 15.6 MB, a key-switching key about 32 MB. Fourier transforms and complex multiplications take 66% of bootstrapping time.

## Depends on

- FHEW (reference 29, Ducas and Micciancio), the scheme being improved: in the graph as `2014-ducas-fhew`; PDF now in the project files (2014/816), not yet read.
- GSW (reference 34): in the graph; PDF in the project files (2013/340), not yet read.
- LWE (Regev, reference 47) and ring-LWE (reference 41): abstracts only.
- A circular security assumption: the bootstrapping and key-switching keys encrypt bits of their own secret key (Section 5 opening, and the remark before Section 7).

## Leaves open

- No efficient way to do many multiplications in parallel slots: "Our packing technique seems not to support efficient multiplicative SIMD" (Section 9; the sentence continues past where the read stopped).
- How to use the residue number system representation that sped up BFV and CKKS: "It is not clear" (Section 9).
- There is no proof that ring-LWE with a binary secret is as hard as ring-LWE in general: "still an open problem" (footnote 9), "still no reduction" (Section 7).
- The paper does not use the phrase "programmable bootstrapping". The idea that the test polynomial can hold any lookup table is here in Algorithm 9's test vector, but the name and the general treatment come from later papers in the graph, read only as abstracts.

## What this means for PEIM [ours]

One bootstrapped gate at 13 ms, and a billion-fold slowdown by the authors' own count, is why bit-level TFHE is not the obvious fit for the matrix arithmetic of a transformer, while CKKS does thousands of multiply-adds in one operation but cannot do exact comparisons. That contrast is the heart of the scheme-family decision. This is our reading; the paper does not compare itself with CKKS.

## Checked ourselves

Nothing run. The gate formulas above are simple enough to check by hand on the clock-face picture, and blind rotation is the natural centrepiece of a from-scratch TFHE build.

## Glossary mapping

"Bootstrapping" is the paper's word for what the Phase 1 plan calls "what resets" noise. "Phase" (message plus noise, before rounding) has no glossary entry yet and is worth adding when Rung 1 reaches decryption. The paper's "sample" means ciphertext.

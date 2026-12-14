# Homomorphic Encryption for Arithmetic of Approximate Numbers (CKKS)

- **Authors, year, venue:** Jung Hee Cheon, Andrey Kim, Miran Kim, Yongsoo Song. ASIACRYPT 2017 (venue as given on the ePrint page; the PDF itself only thanks "an anonymous ASIACRYPT referee").
- **Link:** https://eprint.iacr.org/2016/421
- **Version and date read:** ePrint 2016/421 PDF, 23 pages, downloaded by Hector. **Read in full** on 2026-12-14 from text extracted with `pdftotext -layout` (stored at `papers/text/2016-421.txt` in the project files). Sections 1 to 6 and Appendices A and B were read. The proofs of Lemmas 4 to 7 were skimmed, not checked. Equations below were transcribed from the extracted text, where superscripts and subscripts are easy to misplace; the two figures were not seen as images.
- **Relevant to:** Rung 1 (this is the scheme a from-scratch implementation would most naturally follow); the scheme-family decision.

## In one paragraph

A way to encrypt a list of real or complex numbers so that a server can add and multiply the lists while they stay encrypted, with answers that are slightly inexact, the way a calculator rounds. Every lattice scheme has to add a small random noise for security. Earlier schemes kept the noise apart from the message and had to work hard to remove it exactly. This paper lets the noise sit in the low digits of the message and treats it as ordinary rounding error. After each multiplication a step called rescaling divides the ciphertext by a fixed number, which drops the extra low digits (and most of the noise with them), exactly as floating-point arithmetic drops digits after a multiplication.

## Claims

- Decryption returns the message plus a small error, $\langle c, sk\rangle = m + e \pmod q$, and this is acceptable as long as $e$ is small next to $m$. *Design choice, Section 3.1.*
- Rescaling from level $\ell$ to level $\ell'$ turns an encryption of $m$ into an encryption of about $p^{\ell'-\ell} m$, adding only a small fixed error $B_{\mathrm{scale}}$. *Proved, Lemma 2, under the heuristic that rounding errors behave like uniform random values (Appendix B).*
- The ciphertext modulus needs $\log q$ that grows linearly with the multiplication depth, where earlier approaches needed exponential growth, bootstrapping or bit extraction. *Argued in Sections 1 and 3; follows from the level structure $q_\ell = p^\ell q_0$.*
- A new packing method stores $N/2$ complex numbers in one ciphertext, and the encoding map does not enlarge errors. *Proved, Section 3.2 (the map is an isometric ring isomorphism).*
- Precision loss when evaluating a polynomial of degree $d$ is at most about $\log d + 1$ bits. *Proved, Lemma 7 and the remark after it, given the assumption $\beta_* \le$ a fixed constant.* The abstract's phrasing is "at most one more bit compared to unencrypted approximate arithmetic".
- Measured (Section 5, Tables 2 to 4), on an Intel Core i5 at 2.9 GHz with a parameter set of 80-bit security, timing ciphertext operations only:
  - $x^{16}$: 0.31 s total, 0.07 ms per slot; inverse $x^{-1}$: 0.45 s, 0.11 ms per slot; $\exp(x)$ (Taylor, degree 8): 0.65 s, 0.16 ms per slot. All with $N = 2^{13}$, $\log q = 155$, $\log p = 30$, 4 levels, 14-bit input precision.
  - $x^{1024}$: 7.46 s, 0.43 ms per slot, with $N = 2^{15}$, $\log q = 620$, $\log p = 56$, 10 levels, 36-bit input precision.
  - Logistic function by a degree-7 polynomial: 0.54 s, 0.13 ms per slot ($N = 2^{13}$, $\log q = 155$); degree 9: 0.78 s, 0.09 ms per slot ($N = 2^{14}$, $\log q = 185$).
  - Fourier transform, product, inverse transform at dimension $2^{13}$: 73 minutes single-threaded, 22 minutes on four cores.
- Measured precision is about 4 bits better than the theoretical bound, because the bound multiplies the error variance by 16 to hold with high probability. *Section 5, "Significance Loss".*
- 80-bit security is far below today's 128-bit norm. *[ours], from comparing with the HE Standard, read only as an abstract.*

## Key definitions and equations

**The ring.** Everything is a polynomial with integer coefficients, taken modulo $X^N + 1$ with $N$ a power of two: $R = \mathbb{Z}[X]/(X^N+1)$, and $R_q$ is the same with coefficients modulo $q$ (Section 3.4).

**Levels.** Fix a base $p$ and a bottom modulus $q_0$. Level $\ell$ uses modulus $q_\ell = p^\ell \cdot q_0$, for $\ell = 1, \dots, L$ (Section 3.3).

**Encoding** (Section 3.2). A vector $z$ of $N/2$ complex numbers is turned into a polynomial whose values at $N/2$ chosen roots of unity are (about) $\Delta \cdot z$, where $\Delta$ is the scaling factor:

$$\mathrm{Ecd}(z;\Delta) = \sigma^{-1}\big(\lfloor \Delta\cdot\pi^{-1}(z)\rceil_{\sigma(R)}\big), \qquad \mathrm{Dcd}(m;\Delta) = \pi\circ\sigma(\Delta^{-1}\cdot m).$$

Here $\sigma$ evaluates a polynomial at the roots of unity and $\pi$ keeps one of each complex-conjugate pair. The paper's own small example: $M = 8$ (so $N = 4$), $\Delta = 64$, $z = (3+4i,\ 2-i)$ encodes to $m(X) = 160 + 91X + 160X^2 + 45X^3$, which decodes to about $(3.0082+4.0026i,\ 1.9918-0.9974i)$.

**The scheme** (Section 3.4).

- KeyGen: sample secret $s \leftarrow \mathrm{HWT}(h)$ (coefficients in $\{0,\pm1\}$, exactly $h$ non-zero), $a \leftarrow R_{q_L}$ uniformly, $e \leftarrow \mathrm{DG}(\sigma^2)$. Secret key $sk = (1, s)$. Public key $pk = (b, a)$ with $b = -as + e \pmod{q_L}$. Evaluation key $evk = (b', a')$ with $b' = -a's + e' + P s^2 \pmod{P\cdot q_L}$.
- Enc: sample $v \leftarrow \mathrm{ZO}(0.5)$ and $e_0, e_1 \leftarrow \mathrm{DG}(\sigma^2)$; output $v\cdot pk + (m + e_0,\ e_1) \pmod{q_L}$.
- Dec: for $c = (b, a)$ output $b + a\cdot s \pmod{q_\ell}$.
- Add: $c_1 + c_2 \pmod{q_\ell}$.
- Mult: with $c_i = (b_i, a_i)$, let $(d_0, d_1, d_2) = (b_1b_2,\ a_1b_2 + a_2b_1,\ a_1a_2)$; output $(d_0, d_1) + \lfloor P^{-1}\cdot d_2\cdot evk \rceil \pmod{q_\ell}$.
- Rescale: $\mathrm{RS}_{\ell\to\ell'}(c) = \lfloor \tfrac{q_{\ell'}}{q_\ell}\, c \rceil \pmod{q_{\ell'}}$.

**Noise bounds** (Lemmas 1 to 3, proofs in Appendix B). A ciphertext is tracked as $(c, \ell, \nu, B)$: level, a bound $\nu$ on the message size and a bound $B$ on the noise.

$$B_{\mathrm{clean}} = 8\sqrt{2}\,\sigma N + 6\sigma\sqrt{N} + 16\sigma\sqrt{hN}, \qquad B_{\mathrm{scale}} = \sqrt{N/3}\,(3 + 8\sqrt{h}),$$

$$B_{\mathrm{ks}} = 8\sigma N/\sqrt{3}, \qquad B_{\mathrm{mult}}(\ell) = P^{-1}\cdot q_\ell\cdot B_{\mathrm{ks}} + B_{\mathrm{scale}}.$$

Decoding is exact when $\Delta > N + 2B_{\mathrm{clean}}$ (Lemma 1). A product has noise at most $\nu_1B_2 + \nu_2B_1 + B_1B_2 + B_{\mathrm{mult}}(\ell)$ (Lemma 3).

**Relative error** $\beta = B/\nu$. Multiplying and then rescaling to level $\ell'$ gives

$$\beta' = \beta_1 + \beta_2 + \beta_1\beta_2 + \frac{B_{\mathrm{mult}}(\ell) + p^{\ell-\ell'}\cdot B_{\mathrm{scale}}}{\nu_1\nu_2},$$

which the paper notes is close to $\beta_1 + \beta_2$, the same as plain floating-point multiplication (end of Section 3.4).

**Moving values between slots.** The map $m(X) \mapsto m(X^k)$ permutes the slots; applied to a ciphertext it needs a key switch back to the original secret (Section 3.4, "Permutations over the Plaintext Slots"). This is what libraries call rotation.

**Parameters used.** $\sigma = 3.2$, $h = 64$, $P \approx q_L$, and ring dimension chosen so that $N \ge \frac{\lambda + 110}{7.2}\log(P\cdot q_L)$ for $\lambda$-bit security (Section 5, citing two earlier papers). Implemented on the NTL library over GMP, without the number-theoretic transform; the library is HEAAN (reference 10).

## Depends on

- Ring learning with errors: Lyubashevsky, Peikert and Regev (references 34 and 35). In the graph as `2010-lyubashevsky-rlwe`, read as an abstract only.
- The BGV scheme (reference 5), on which the concrete construction is built "based on BGV" (Section 3.4). In the graph as `2011-brakerski-bgv`; its PDF is now in the project files but not yet read.
- Key switching and the noise heuristics of Gentry, Halevi and Smart (references 24 and 25).

## Leaves open

- No bootstrapping. The conclusion names it as "the primary open problem": the modulus shrinks with each multiplication and at the lowest level no more computation is possible.
- No number-theoretic transform yet; the authors list it as future work.
- Nothing is said about what an attacker learns from seeing decrypted approximate results. That gap is the subject of [Li and Micciancio](2021-li-ckks-passive-security.md).
- The security estimate rests on a 2011 formula and an 80-bit target.

## Checked ourselves

Nothing run. The small encoding example ($M=8$, $\Delta=64$) is a good first thing to reproduce in Rung 1.

## Glossary mapping

"Rescaling", "level" and "scaling factor" are the paper's terms and match how `knowledge/CONCEPTS.md` uses them. The paper says "evaluation key" for what later papers also call a relinearisation key.

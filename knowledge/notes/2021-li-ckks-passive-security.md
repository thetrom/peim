# On the Security of Homomorphic Encryption on Approximate Numbers

- **Authors, year, venue:** Baiyu Li, Daniele Micciancio. EUROCRYPT 2021 (venue as given on the ePrint page; the PDF itself is dated March 7, 2021 and does not name a venue).
- **Link:** https://eprint.iacr.org/2020/1533
- **Version and date read:** ePrint 2020/1533 PDF dated 2021-03-07, 27 pages, downloaded by Hector. **Read in full** on 2026-12-14 from text extracted with `pdftotext -layout` (stored at `papers/text/2020-1533.txt` in the project files). All six sections were read. The proofs of Lemmas 1 to 3 and Propositions 1 and 2, and the proof sketch of Theorem 2, were read but not checked step by step. Equations were transcribed from the extracted text.
- **Relevant to:** Rung 1 (safety); the scheme-family decision; Phase 5 (marketplace), because there a decrypted answer leaves the owner's hands.

## In one paragraph

CKKS hands back the message plus a small leftover noise. This paper shows that the leftover noise is not harmless: anyone who sees an encrypted value and also sees its decrypted result can subtract one from the other and is left with a simple equation in the secret key. One or a few such equations give away the whole key, in seconds, with nothing more than school-level algebra over the ring. The attacker never tampers with anything; they only watch. The usual security definition (IND-CPA) does not cover this because it never lets the attacker see a decrypted result. The paper defines a stronger notion, IND-CPA-D, that does, and tests the attack on every major library of the time.

## Claims

- The standard definition IND-CPA is not enough for approximate schemes: a scheme can meet it and still be "completely insecure" against a passive attacker. *Proved by the attack on CKKS (Section 4) and by constructed examples (Propositions 1 and 2).*
- New definition IND-CPA-D (written IND-CPA^D in the paper; footnote 3 notes IND-CPA-D as an alternative spelling). The attacker may ask for encryptions, ask for computations on them, and see decryptions of results, but only where both candidate messages give the same exact answer. *Definition 2.*
- For exact schemes IND-CPA and IND-CPA-D are the same thing. *Proved, Lemma 1.* So BGV, BFV and TFHE are not affected by this particular gap as long as decryption is exactly correct. (The later attacks that exploit decryption failures in exact schemes are other papers, in the graph but read only as abstracts.)
- A simulation-based version, SIM-CPA-D, implies IND-CPA-D (Lemma 2) and is equivalent to it for exact schemes (Lemma 3).
- For every $q \ge 2$ there is an (artificial) approximate scheme that is safe for $q$ decryption queries and broken at $q+1$. *Proved, Proposition 1.* So "we only reveal a few results" is not a safe rule in general.
- Key recovery against CKKS: given a ciphertext and its decoded decryption, if re-encoding the decrypted values returns exactly the decrypted polynomial, the secret key is recovered. With a prime (or product of distinct primes) modulus a single ciphertext is enough. *Theorem 1.*
- When re-encoding is only approximately right, a lattice method still recovers the key in polynomial time if the encoding error is small enough. *Theorem 2, proof sketch only; the authors did not implement it (Section 5).*
- Measured (Section 5, Tables 1 and 2): the attack was run 100 times per setting against HEAAN 2.1, PALISADE 1.10.4, SEAL 3.5 and HElib 1.1.0 (and RNS-HEAAN), with $N = 2^{16}$ and a modulus of about 350 bits, on variance, logistic and exponential computations. It recovered the key in every run for most settings. It failed only at extreme settings where the plaintext is very large (for example scaling factor $2^{50}$ with large inputs). Each run took "several seconds to just one minute" on an Intel i7-4790, most of it spent on key generation and the encrypted computation itself.
- A deeper computation does not protect: "a deeper level of homomorphic computation has no significant effect on our attack". *Measured, Section 5.3.*
- The libraries were told in October 2020; the authors confirm the attack no longer works against the then-latest development versions of HElib and PALISADE. *Asserted, "Responsible Disclosure" section.* What each library does today has not been checked by us.

## Key definitions and equations

**The attack in its simplest form** (Section 4.1, equation 1). A ciphertext is $(a, b)$ with $b = \langle s, a\rangle + m + e \pmod q$. Approximate decryption returns $m + e$. So

$$c = b - \mathrm{Dec}_s(ct) = (\langle s,a\rangle + m + e) - (m + e) = \langle s, a\rangle \pmod q.$$

The noise cancels and what is left is a linear equation in the secret $s$. In the ring setting this is $a \cdot s = c$, solved with one ciphertext by

$$s = a^{-1}\cdot c \in \mathcal{O}_q \qquad \text{(equation 2)}.$$

**What the attacker does in practice** (Algorithm 1): take the decoded result $z'$, re-encode it as $m'' = \mathrm{Encode}(z';\Delta)$, and compute $s' = a^{-1}\cdot(m'' - b)$ where $(b, a)$ is the output ciphertext.

**When re-encoding is exact** (Section 4.2): if the floating-point Fourier transform has relative error $\mu$, the encoding error satisfies $\lVert\varepsilon\rVert_\infty \le (2\mu + \mu^2)\lVert m'\rVert_2$, and re-encoding is exact when this is below $\tfrac12$. With double precision and $N = 2^{16}$ the paper estimates failure only when $\lVert m'\rVert_2 > 2^{45}$, and in experiments only above about $2^{52}$.

**The security game** (Definition 2). The game keeps a list of triples (message 0, message 1, ciphertext). The encryption oracle encrypts message $b$ of a pair; the evaluation oracle applies a function to listed ciphertexts and to both message columns; the decryption oracle decrypts entry $j$ only if its two messages are equal. The attacker wins by guessing $b$.

**Bounded versions.** $(q,\ell)$-IND-CPA-D limits decryption queries to $q$ and encryption plus evaluation queries to $\ell$; ordinary IND-CPA is the case $(0, 1)$ (Definition 4).

## Depends on

- [CKKS](2017-cheon-ckks.md), reference 19: the scheme attacked.
- The RNS variant of CKKS (reference 18) and CKKS bootstrapping (references 17 and 15), mentioned as variants equally affected; not read by us beyond abstracts.
- The HE Standard (reference 1), used for the claim that the tested parameters are above 256-bit security.

## Leaves open

- A CKKS variant that provably meets IND-CPA-D at modest cost is "left to future work". Later papers in the graph take this up (`2022-li-securing-ckks-dp` and others), read only as abstracts so far.
- Countermeasures discussed in Section 6, none proved:
  - Adding fresh random noise at decryption does not work if the same ciphertext can be decrypted repeatedly, because averaging removes it.
  - Adding deterministic noise (noise flooding) might give security for a fixed number of decryptions; the cost is not analysed.
  - Making decryption exact by rounding away the noise is called "a more promising direction".
- Whether security for $\ell$ ciphertexts implies security for $\ell+1$ is posed as an open question (Section 3.3).

## What this means for PEIM [ours]

In Phase 1 the querier holds the key and is the only one who sees decrypted answers, so the attacker in this paper (someone who sees both the ciphertext and the decrypted result but does not hold the key) is not present. The moment a decrypted CKKS result is shown to anyone other than the key holder, including the model owner in a marketplace, this attack applies unless the library's countermeasure is switched on and understood. This is our reasoning from the paper's threat model, not a claim the paper makes about any particular product.

## Checked ourselves

Nothing run. The basic attack (equations 1 and 2) is short enough to reproduce against our own Rung 1 implementation, and doing so would be a good test that we understand both the scheme and the flaw. The authors' code is at https://github.com/ucsd-crypto/CKKSKeyRecovery (not opened).

## Glossary mapping

The paper's "IND-CPA^D" is our `ind-cpa-d` concept. "Passive attacker" matches our "honest-but-curious host" only in part: our host sees ciphertexts but in Phase 1 never sees decrypted results.

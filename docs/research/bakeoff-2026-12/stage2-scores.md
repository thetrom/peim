# Stage 2 hand scores

Scored by hand on 2026-12-14, one scorer, one pass. Per answer: correct (1, 0.5, 0) / cites a page where the answer is (1, 0) / wrong or unsupported statements. The last column of the summary counts answers scored 0 with nothing unsupported, which are mostly plain "not found".

| Candidate | Correct of 25 | Cites the right page | Unsupported statements | "Not found" |
| --- | --- | --- | --- | --- |
| Keyword search + reading | 16 | 16 | 5 | 5 |
| RAG-Anything (tables only) | 14 | 13 | 11 | 4 |
| PaperQA2 | 13.5 | 14 | 9 | 7 |
| Keyword + vector | 12.5 | 11 | 5 | 8 |
| LightRAG | 12 | 11 | 11 | 4 |
| Vector search | 10 | 10 | 4 | 11 |
| Hand-kept graph | 7.5 | 3 | 4 | 13 |

## Correct by question type

| Candidate | fact (6) | equation (4) | parameter (1) | table (5) | cross (4) | wrong-words (5) |
| --- | --- | --- | --- | --- | --- | --- |
| Keyword search + reading | 4.5 | 1 | 1 | 4 | 2.5 | 3 |
| Vector search | 1.5 | 1 | 0 | 2 | 2 | 3.5 |
| Keyword + vector | 3.5 | 1 | 0 | 3 | 2 | 3 |
| PaperQA2 | 2 | 2 | 1 | 3 | 1.5 | 4 |
| LightRAG | 2.5 | 1 | 0 | 3 | 1.5 | 4 |
| RAG-Anything (tables only) | 3.5 | 1 | 0 | 3 | 2 | 4.5 |
| Hand-kept graph | 2 | 0.5 | 0 | 1 | 2 | 2 |

## Per question

### F1 (fact)

**Question.** In the FHEW paper by Ducas and Micciancio, how long does one homomorphic NAND gate plus refresh take in their implementation, and on what hardware?

**Checked answer.** 0.69 seconds per HomNAND and Refresh, on a single 64-bit Intel core at 3 GHz (it uses 2.2 GB of memory). Source: 2014-816 p. 15.

| Candidate | Correct | Page | Unsupported | Note |
| --- | --- | --- | --- | --- |
| Keyword search + reading | 0.5 | 1 | 1 | 0.69 s right, hardware missing, guessed 'high-performance servers' |
| Vector search | 0.5 | 0 | 0 | only 'less than a second' from p.2 |
| Keyword + vector | 0.5 | 0 | 0 | only 'less than a second' from p.2 |
| PaperQA2 | 0 | 0 | 1 | wrote 0.69 ms |
| LightRAG | 0.5 | 0 | 0 | only 'less than a second' from p.2 |
| RAG-Anything (tables only) | 0.5 | 0 | 0 | only 'less than a second' from p.2 |
| Hand-kept graph | 0.5 | 1 | 0 | 'about half a second' from the abstract |

### F2 (fact)

**Question.** In the first TFHE paper (Chillotti, Gama, Georgieva, Izabachene, 'Bootstrapping in less than 0.1 seconds'), how much did the bootstrapping key shrink?

**Checked answer.** From 1 GB to 24 MB. Source: 2016-870 p. 1.

| Candidate | Correct | Page | Unsupported | Note |
| --- | --- | --- | --- | --- |
| Keyword search + reading | 0 | 0 | 1 | gave the factor k+1=2 from the journal paper instead |
| Vector search | 0 | 0 | 0 | not found |
| Keyword + vector | 0 | 0 | 0 | not found |
| PaperQA2 | 0 | 0 | 0 | cannot answer |
| LightRAG | 0 | 0 | 1 | gave a factor n+1=501 for a different key |
| RAG-Anything (tables only) | 0 | 0 | 1 | 15.6 MB and a factor 501, from the journal paper |
| Hand-kept graph | 1 | 1 | 0 |  |

### F3 (fact)

**Question.** In 'Bootstrapping for Approximate Homomorphic Encryption' (Cheon, Han, Kim, Kim, Song), how long does it take to refresh a ciphertext holding 128 numbers, at what precision, and what is the amortised rate?

**Checked answer.** 139.8 seconds for 128 numbers with 12 bits of precision, an amortised rate of 1.1 seconds per slot. Source: 2018-153 p. 1.

| Candidate | Correct | Page | Unsupported | Note |
| --- | --- | --- | --- | --- |
| Keyword search + reading | 1 | 1 | 0 |  |
| Vector search | 1 | 1 | 0 |  |
| Keyword + vector | 1 | 1 | 0 |  |
| PaperQA2 | 1 | 1 | 1 | right numbers but says the paper's excerpt lacks them |
| LightRAG | 1 | 1 | 0 |  |
| RAG-Anything (tables only) | 1 | 1 | 0 |  |
| Hand-kept graph | 0.5 | 0 | 0 | time and precision, no amortised rate, no page |

### F4 (fact)

**Question.** In 'Fully Homomorphic SIMD Operations' by Smart and Vercauteren, what is the total cost of recrypting a ciphertext for an arbitrary element with their naive method?

**Checked answer.** Essentially N * T_bits + 2 * N * T_mod,d. Source: 2011-133 p. 9.

| Candidate | Correct | Page | Unsupported | Note |
| --- | --- | --- | --- | --- |
| Keyword search + reading | 1 | 1 | 0 |  |
| Vector search | 0 | 0 | 0 | gave the parallel-recrypt formula, said naive cost not given |
| Keyword + vector | 1 | 1 | 0 |  |
| PaperQA2 | 1 | 1 | 0 |  |
| LightRAG | 1 | 0 | 0 | right formula, cited p.14 instead of p.9 |
| RAG-Anything (tables only) | 1 | 1 | 0 |  |
| Hand-kept graph | 0 | 0 | 0 | not found |

### F5 (fact)

**Question.** According to the TFHE journal paper's security analysis, which attack is often the most efficient against LWE for the dimensions and noise used in FHE?

**Checked answer.** The SIS-distinguisher attack. Source: 2018-421 p. 49.

| Candidate | Correct | Page | Unsupported | Note |
| --- | --- | --- | --- | --- |
| Keyword search + reading | 1 | 1 | 0 |  |
| Vector search | 0 | 0 | 0 | not found |
| Keyword + vector | 1 | 1 | 0 | found it in the conference version, p.26 |
| PaperQA2 | 0 | 0 | 0 | cannot answer |
| LightRAG | 0 | 0 | 1 | answered 'hybrid dual attack' |
| RAG-Anything (tables only) | 1 | 1 | 0 |  |
| Hand-kept graph | 0 | 0 | 1 | answered 'the lattice estimator' |

### F6 (fact)

**Question.** What unusual arithmetic does Joux's 2019 homomorphic scheme use, according to the 2022 survey of fully homomorphic encryption?

**Checked answer.** Arithmetic modulo large Fermat numbers, F = 2^(2^f) + 1. Source: 2022-1602 p. 19.

| Candidate | Correct | Page | Unsupported | Note |
| --- | --- | --- | --- | --- |
| Keyword search + reading | 1 | 1 | 1 | formula right, wrote f not in N |
| Vector search | 0 | 0 | 0 | not found |
| Keyword + vector | 0 | 0 | 0 | not found |
| PaperQA2 | 0 | 0 | 0 | cannot answer |
| LightRAG | 0 | 0 | 0 | not found |
| RAG-Anything (tables only) | 0 | 0 | 0 | not found |
| Hand-kept graph | 0 | 0 | 0 | not found |

### E1 (equation)

**Question.** In the original CKKS paper (Homomorphic Encryption for Arithmetic of Approximate Numbers), how is the evaluation key evk generated? Give the formula for b' and say what a' and e' are sampled from.

**Checked answer.** a' is sampled from R_{P*q_L}, e' from DG(sigma^2), and b' = -a's + e' + P*s^2 (mod P*q_L); evk = (b', a'). Source: 2016-421 p. 11.

| Candidate | Correct | Page | Unsupported | Note |
| --- | --- | --- | --- | --- |
| Keyword search + reading | 0 | 0 | 1 | read p.12, not p.11; claims the paper does not give it |
| Vector search | 0 | 0 | 1 | claims the paper does not give it |
| Keyword + vector | 0 | 0 | 1 | claims the paper does not give it |
| PaperQA2 | 0 | 0 | 1 | claims the paper does not give it |
| LightRAG | 0 | 0 | 2 | invented a KSGen step; b' = -a's + e' mod q without the P s^2 term |
| RAG-Anything (tables only) | 0 | 0 | 1 | gave another paper's evaluation key as CKKS's |
| Hand-kept graph | 0.5 | 0 | 2 | b' right from the note; a' and e' distributions wrong |

### E2 (equation)

**Question.** In Fan and Vercauteren's 'Somewhat Practical Fully Homomorphic Encryption', what is the bound on the norm of v3 in the multiplication lemma (Lemma 2)?

**Checked answer.** ||v3|| < 2*delta_R*t*E*(delta_R*||s|| + 1) + 2*t^2*delta_R^2*(||s|| + 1)^2. Source: 2012-144 p. 7.

| Candidate | Correct | Page | Unsupported | Note |
| --- | --- | --- | --- | --- |
| Keyword search + reading | 0 | 0 | 0 | not found |
| Vector search | 0 | 0 | 0 | not found |
| Keyword + vector | 0 | 0 | 0 | not found |
| PaperQA2 | 0 | 0 | 0 | cannot answer |
| LightRAG | 0 | 0 | 1 | invented an O(n log q) bound |
| RAG-Anything (tables only) | 0 | 0 | 0 | not found |
| Hand-kept graph | 0 | 0 | 0 | not found |

### E3 (equation)

**Question.** Which polynomial does the original CKKS paper use to approximate the logistic function 1/(1+exp(-x))? Give the coefficients up to degree 9.

**Checked answer.** 1/2 + x/4 - x^3/48 + x^5/480 - 17x^7/80640 + 31x^9/1451520. Source: 2016-421 p. 18.

| Candidate | Correct | Page | Unsupported | Note |
| --- | --- | --- | --- | --- |
| Keyword search + reading | 0 | 0 | 0 | not found |
| Vector search | 0 | 0 | 0 | not found |
| Keyword + vector | 0 | 0 | 0 | not found |
| PaperQA2 | 1 | 1 | 0 |  |
| LightRAG | 0 | 0 | 1 | says the paper gives no polynomial |
| RAG-Anything (tables only) | 0 | 0 | 1 | says the paper gives no coefficients |
| Hand-kept graph | 0 | 0 | 0 | not found |

### E4 (parameter)

**Question.** In the Meta-BTS paper (Bae et al., high-precision CKKS bootstrapping), what is the maximum number of iterations k for N = 2^17 and what maximum precision does that give?

**Checked answer.** k <= 14, giving nk = 420 bits of precision. Source: 2022-1167 p. 10.

| Candidate | Correct | Page | Unsupported | Note |
| --- | --- | --- | --- | --- |
| Keyword search + reading | 1 | 1 | 0 |  |
| Vector search | 0 | 0 | 0 | not found |
| Keyword + vector | 0 | 0 | 0 | had the formula, not the numbers |
| PaperQA2 | 1 | 1 | 0 | from the table on p.2 |
| LightRAG | 0 | 0 | 0 | formula only, no numbers |
| RAG-Anything (tables only) | 0 | 0 | 0 | formula only, no numbers |
| Hand-kept graph | 0 | 0 | 0 | not found |

### E5 (equation)

**Question.** What is Lindner and Peikert's estimate for the running time of BKZ as a function of the root-Hermite factor, as quoted in the 2022 FHE survey?

**Checked answer.** log t_BKZ(delta_0) = 1.8 / log(delta_0) - 110. Source: 2022-1602 p. 19.

| Candidate | Correct | Page | Unsupported | Note |
| --- | --- | --- | --- | --- |
| Keyword search + reading | 1 | 1 | 0 | found the same estimate in the FV paper p.16 |
| Vector search | 1 | 1 | 0 |  |
| Keyword + vector | 1 | 1 | 0 |  |
| PaperQA2 | 1 | 1 | 0 |  |
| LightRAG | 1 | 1 | 0 |  |
| RAG-Anything (tables only) | 1 | 1 | 0 |  |
| Hand-kept graph | 0 | 0 | 0 | not found |

### T1 (table)

**Question.** In the original CKKS paper's implementation table, what parameters (N, log q) and timings (total and amortised) are reported for evaluating x^1024?

**Checked answer.** N = 2^15, log q = 620 (log p = 56, 10 levels, 36 bits input precision), total time 7.46 s, amortised 0.43 ms. Source: 2016-421 p. 18.

| Candidate | Correct | Page | Unsupported | Note |
| --- | --- | --- | --- | --- |
| Keyword search + reading | 1 | 1 | 0 |  |
| Vector search | 0 | 0 | 0 | not found |
| Keyword + vector | 0 | 0 | 0 | not found |
| PaperQA2 | 0 | 0 | 0 | cannot answer |
| LightRAG | 0 | 0 | 0 | not found |
| RAG-Anything (tables only) | 0 | 0 | 0 | not found |
| Hand-kept graph | 1 | 0 | 0 | from the reading note; no page |

### T2 (table)

**Question.** In the 2022 Meta-BTS paper's table of experimental results, what encoding scaling factor and boot time are listed for 14 iterations?

**Checked answer.** Delta_Ecd = 2^444 and boot time 903 s (log QP = 2881). Source: 2022-1167 p. 10.

| Candidate | Correct | Page | Unsupported | Note |
| --- | --- | --- | --- | --- |
| Keyword search + reading | 1 | 1 | 0 |  |
| Vector search | 0 | 0 | 0 | not found |
| Keyword + vector | 0 | 0 | 0 | not found |
| PaperQA2 | 0 | 0 | 0 | cannot answer |
| LightRAG | 0 | 0 | 1 | says the table does not list it, with p.10 among its references |
| RAG-Anything (tables only) | 0.5 | 1 | 1 | 903 s right; 2^294 is the row for 9 iterations |
| Hand-kept graph | 0 | 0 | 0 | not found |

### T3 (table)

**Question.** In the THOR paper's comparison of plaintext-ciphertext matrix multiplication methods, how many plaintext multiplications and rotations does the DiagBlock method need?

**Checked answer.** d/c + dn/c plaintext multiplications and n + 2d/c rotations (Basic needs 2d/c + dn/c and d + 2d/c). Source: 2024-1881 p. 6.

| Candidate | Correct | Page | Unsupported | Note |
| --- | --- | --- | --- | --- |
| Keyword search + reading | 1 | 1 | 0 |  |
| Vector search | 1 | 1 | 0 |  |
| Keyword + vector | 1 | 1 | 0 |  |
| PaperQA2 | 1 | 1 | 1 | adds the naive method's rotation count as DiagBlock's |
| LightRAG | 1 | 1 | 0 |  |
| RAG-Anything (tables only) | 1 | 1 | 0 |  |
| Hand-kept graph | 0 | 0 | 0 | not found |

### T4 (table)

**Question.** In 'Security Guidelines for Implementing Homomorphic Encryption', what is the maximal log2 of the modulus q for dimension N = 32768 at 128-bit security with a ternary secret? And with a Gaussian secret?

**Checked answer.** 868 for ternary, 870 for Gaussian. Source: 2024-463 p. 12.

| Candidate | Correct | Page | Unsupported | Note |
| --- | --- | --- | --- | --- |
| Keyword search + reading | 1 | 1 | 0 |  |
| Vector search | 1 | 1 | 0 |  |
| Keyword + vector | 1 | 1 | 0 |  |
| PaperQA2 | 1 | 1 | 0 |  |
| LightRAG | 1 | 1 | 0 |  |
| RAG-Anything (tables only) | 1 | 1 | 0 |  |
| Hand-kept graph | 0 | 0 | 0 | not found |

### T5 (table)

**Question.** In the first TFHE paper, how many FFTs does one bootstrapping need in the Lagrange half-complex representation, compared with the bootstrapping of Ducas and Micciancio?

**Checked answer.** 4006, against 48000 for Ducas-Micciancio (external product: 8). Source: 2016-870 p. 20.

| Candidate | Correct | Page | Unsupported | Note |
| --- | --- | --- | --- | --- |
| Keyword search + reading | 0 | 0 | 0 | not found |
| Vector search | 0 | 0 | 0 | not found |
| Keyword + vector | 1 | 1 | 0 |  |
| PaperQA2 | 1 | 1 | 1 | right numbers, then says no comparison is given |
| LightRAG | 1 | 1 | 0 |  |
| RAG-Anything (tables only) | 0.5 | 1 | 1 | 4006 right; gave 72000 classical products instead of 48000 FFTs |
| Hand-kept graph | 0 | 0 | 1 | says the paper does not give the count |

### X1 (cross)

**Question.** Who introduced IND-CPA^D security, and what did the later paper by Cheon, Choe, Passelegue, Stehle and Suvanto show about exact FHE schemes under that notion?

**Checked answer.** Li and Micciancio introduced it (Eurocrypt 2021) and claimed it coincides with IND-CPA for exact schemes. Cheon et al. show that exact schemes (BFV, CGGI/TFHE implementations) are also vulnerable, because implementations allow noticeable decryption-failure probability. Source: 2020-1533 p. 3, 2024-127 p. 1.

| Candidate | Correct | Page | Unsupported | Note |
| --- | --- | --- | --- | --- |
| Keyword search + reading | 1 | 1 | 0 |  |
| Vector search | 1 | 1 | 0 |  |
| Keyword + vector | 1 | 1 | 0 |  |
| PaperQA2 | 1 | 1 | 0 |  |
| LightRAG | 1 | 1 | 0 |  |
| RAG-Anything (tables only) | 1 | 1 | 0 |  |
| Hand-kept graph | 0 | 0 | 0 | not found |

### X2 (cross)

**Question.** Compare the measured bootstrapping time of FHEW with that of the first TFHE paper. Give both numbers.

**Checked answer.** FHEW: 0.69 s per NAND plus refresh. TFHE: 52 ms per bootstrapping (under 0.1 s). Source: 2014-816 p. 15, 2016-870 p. 20, 2016-870 p. 1.

| Candidate | Correct | Page | Unsupported | Note |
| --- | --- | --- | --- | --- |
| Keyword search + reading | 0 | 0 | 0 | 0.5 s from the abstract, no TFHE number |
| Vector search | 0.5 | 0 | 1 | 690 ms right; 13 ms is the journal paper, not the first |
| Keyword + vector | 0.5 | 0 | 1 | 690 ms right; 13 ms is the journal paper, not the first |
| PaperQA2 | 0 | 0 | 0 | cannot answer |
| LightRAG | 0.5 | 1 | 0 | 52 ms right; FHEW only 'less than a second' |
| RAG-Anything (tables only) | 0.5 | 0 | 2 | 690 ms right; 13 ms is the journal paper; cites a CKKS page |
| Hand-kept graph | 0.5 | 0 | 0 | 'under 1 s' and 'under 0.1 s', no measured numbers |

### X3 (cross)

**Question.** How many bits of precision did the original CKKS bootstrapping paper report in its headline example, and what maximum precision does Meta-BTS reach for N = 2^17?

**Checked answer.** 12 bits in the original bootstrapping paper; 420 bits with Meta-BTS. Source: 2018-153 p. 1, 2022-1167 p. 10.

| Candidate | Correct | Page | Unsupported | Note |
| --- | --- | --- | --- | --- |
| Keyword search + reading | 0.5 | 0 | 1 | 420 right; '100 bits' for the original paper is wrong |
| Vector search | 0.5 | 1 | 1 | 420 right; '100 bits' wrong |
| Keyword + vector | 0.5 | 1 | 1 | 420 right; '100 bits' wrong |
| PaperQA2 | 0.5 | 1 | 2 | 420 right; '15 bits' and a guess about 100 bits |
| LightRAG | 0 | 0 | 2 | '23-bit' for the original paper; no 420 |
| RAG-Anything (tables only) | 0 | 0 | 2 | '100 bits' for both papers |
| Hand-kept graph | 0.5 | 0 | 0 | 12 bits right; Meta-BTS number missing |

### X4 (cross)

**Question.** Li and Micciancio showed a passive key-recovery attack on CKKS. Which later paper gives a provable fix, and what is the fix?

**Checked answer.** Li, Micciancio, Schultz and Sorrell, 'Securing Approximate Homomorphic Encryption using Differential Privacy': add Gaussian noise to the output of CKKS decryption (a differential-privacy mechanism sized to worst-case error growth) to achieve IND-CPA^D. Source: 2022-816 p. 1, 2020-1533 p. 3.

| Candidate | Correct | Page | Unsupported | Note |
| --- | --- | --- | --- | --- |
| Keyword search + reading | 1 | 1 | 0 |  |
| Vector search | 0 | 0 | 0 | not found |
| Keyword + vector | 0 | 0 | 0 | not found |
| PaperQA2 | 0 | 0 | 1 | says no later paper gives a fix, citing the paper that does |
| LightRAG | 0 | 0 | 0 | says the context names no fix |
| RAG-Anything (tables only) | 0.5 | 0 | 0 | the fix in outline from the survey, not the paper that proves it |
| Hand-kept graph | 1 | 1 | 0 |  |

### W1 (wrong-words)

**Question.** After multiplying two encrypted approximate numbers the scale gets too large. What does the approximate-arithmetic scheme of Cheon, Kim, Kim and Song do to shrink the ciphertext back down, and what is the formula?

**Checked answer.** Rescaling: RS_{l->l'}(c) = round((q_l'/q_l) * c) (mod q_l'). Source: 2016-421 p. 12.

| Candidate | Correct | Page | Unsupported | Note |
| --- | --- | --- | --- | --- |
| Keyword search + reading | 0.5 | 1 | 0 | rescaling; formula with floor instead of rounding |
| Vector search | 0.5 | 1 | 0 | rescaling; floor instead of rounding |
| Keyword + vector | 0.5 | 0 | 0 | rescaling named, no formula |
| PaperQA2 | 0.5 | 1 | 0 | rescaling; floor instead of rounding |
| LightRAG | 1 | 0 | 0 | rescaling with the correct rounding bracket; cites titles, not pages |
| RAG-Anything (tables only) | 0.5 | 0 | 1 | rescaling named, then the FV multiplication formula |
| Hand-kept graph | 0 | 0 | 0 | not found |

### W2 (wrong-words)

**Question.** Normal TFHE bootstrapping needs a spare empty top bit in the message. Is there a bootstrapping method that works when the message uses every bit, and what is it called?

**Checked answer.** Yes: the programmable bootstrapping without padding, WoP-PBS (Chillotti, Ligier, Orfila, Tap, 'Improved Programmable Bootstrapping with Larger Precision and Efficient Arithmetic Circuits for TFHE'). Source: 2021-729 p. 17.

| Candidate | Correct | Page | Unsupported | Note |
| --- | --- | --- | --- | --- |
| Keyword search + reading | 0.5 | 0 | 0 | named the Tree and Chained variants on p.31 |
| Vector search | 1 | 1 | 0 |  |
| Keyword + vector | 0 | 0 | 1 | answered 'generalized PBS' |
| PaperQA2 | 1 | 1 | 0 |  |
| LightRAG | 1 | 1 | 0 |  |
| RAG-Anything (tables only) | 1 | 1 | 0 |  |
| Hand-kept graph | 0 | 0 | 0 | not found |

### W3 (wrong-words)

**Question.** When AES is run under encryption (Gentry, Halevi, Smart), how expensive is the step that shuffles the rows and mixes the columns, in rotations and in noise levels?

**Checked answer.** ShiftRows and MixColumns are lumped into one linear transformation that uses only six rotations and consumes 1/2 level. Source: 2012-099 p. 14.

| Candidate | Correct | Page | Unsupported | Note |
| --- | --- | --- | --- | --- |
| Keyword search + reading | 0 | 0 | 0 | read pp.4-13, stopped before p.14 |
| Vector search | 1 | 1 | 0 |  |
| Keyword + vector | 0.5 | 0 | 1 | 1/2 level from another passage, a cost formula from another paper |
| PaperQA2 | 1 | 1 | 1 | right, plus a cost from another paper presented as this one's |
| LightRAG | 0.5 | 1 | 1 | 1/2 level right, no rotation count, adds a cost from another paper |
| RAG-Anything (tables only) | 1 | 1 | 1 | right, plus a detail from another paper |
| Hand-kept graph | 0 | 0 | 0 | not found |

### W4 (wrong-words)

**Question.** If an eavesdropper only gets to see the decrypted results of approximate homomorphic computations, can they steal the secret key? Which paper shows this?

**Checked answer.** Yes. Li and Micciancio, 'On the Security of Homomorphic Encryption on Approximate Numbers', show a key recovery attack on CKKS by a passive adversary; IND-CPA does not cover it. Source: 2020-1533 p. 3.

| Candidate | Correct | Page | Unsupported | Note |
| --- | --- | --- | --- | --- |
| Keyword search + reading | 1 | 1 | 0 |  |
| Vector search | 1 | 1 | 0 |  |
| Keyword + vector | 1 | 1 | 0 |  |
| PaperQA2 | 1 | 1 | 0 |  |
| LightRAG | 0.5 | 1 | 1 | yes, but credits the 2024 exact-schemes paper |
| RAG-Anything (tables only) | 1 | 1 | 0 |  |
| Hand-kept graph | 1 | 0 | 0 | from the reading note; no page |

### W5 (wrong-words)

**Question.** Is there a version of the BFV scheme that never needs big-number arithmetic and works only with small residues? What speed-ups does it report?

**Checked answer.** Yes: Bajard, Eynard, Hasan, Zucca, 'A Full RNS Variant of FV like Somewhat Homomorphic Encryption Schemes'; 5x to 20x for decryption and 2x to 4x for multiplication, for dimensions 2^11 to 2^15. Source: 2016-510 p. 1.

| Candidate | Correct | Page | Unsupported | Note |
| --- | --- | --- | --- | --- |
| Keyword search + reading | 1 | 1 | 0 |  |
| Vector search | 0 | 0 | 1 | described scheme switching from another paper |
| Keyword + vector | 1 | 1 | 0 |  |
| PaperQA2 | 0.5 | 0 | 0 | named the paper, no speed-ups |
| LightRAG | 1 | 1 | 0 |  |
| RAG-Anything (tables only) | 1 | 1 | 0 | from the conclusion, p.18 |
| Hand-kept graph | 1 | 0 | 0 | no page |

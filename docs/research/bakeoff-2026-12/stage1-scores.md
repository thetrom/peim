# Stage 1 scores, item by item

Each row is one equation, expression, table row or algorithm line on the page, checked by hand against the 200 dpi page image. 1 means the reader's output carries the item correctly; 0 means wrong, garbled or missing. Item names are shorthand, not the exact text. Scored by Claude on 2026-12-14, one pass, one scorer.

## 2016-421-p11 (16 items)

| # | Item | pdftotext | MinerU2.5-Pro | Granite Docling V2 | Qwen3-VL-8B | Marker | PaddleOCR-VL 1.6 | PaddleOCR-VL 1.8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | R^vee=N^-1.R | 0 | 1 | 1 | 0 | 1 | 1 | 1 |
| 2 | R=Z[X]/(X^N+1) | 0 | 1 | 1 | 0 | 1 | 1 | 1 |
| 3 | (a,b=a.s'+e') in R_q x R_q^vee | 0 | 1 | 1 | 0 | 0 | 1 | 1 |
| 4 | s=s'.N, e=e'.N | 0 | 1 | 1 | 0 | 1 | 1 | 1 |
| 5 | rounding bracket (floor-left, ceil-right) sub R^vee | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| 6 | CRT_M^-1 | 0 | 1 | 1 | 0 | 0 | 1 | 1 |
| 7 | DG(sigma^2), Z^N, {0,+-1}^N | 0 | 1 | 1 | 0 | 0 | 1 | 1 |
| 8 | rho/2, 1-rho | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| 9 | KeyGen(1^lambda) | 0 | 1 | 0 | 0 | 0 | 1 | 1 |
| 10 | M=M(lambda,q_L) etc | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| 11 | pk in R_{q_L}^2, b<- -as+e | 0 | 1 | 1 | 0 | 1 | 1 | 1 |
| 12 | evk, b'<- -a's+e'+Ps^2 (mod P.q_L) | 0 | 1 | 1 | 0 | 1 | 1 | 1 |
| 13 | Ecd rounding expr | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| 14 | Dcd z_j rounding expr | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 15 | Enc line | 0 | 1 | 1 | 0 | 1 | 1 | 1 |
| 16 | Mult line with rounding | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| | **Total** | **2** | **12** | **11** | **0** | **11** | **12** | **12** |

## 2016-421-p18 (16 items)

| # | Item | pdftotext | MinerU2.5-Pro | Granite Docling V2 | Qwen3-VL-8B | Marker | PaddleOCR-VL 1.6 | PaddleOCR-VL 1.8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | x^16 | 0 | 1 | 0 | 1 | 0 | 1 | 1 |
| 2 | x^-1 | 0 | 1 | 0 | 1 | 0 | 1 | 1 |
| 3 | exp(x) | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 4 | x^1024 | 0 | 1 | 0 | 1 | 0 | 1 | 1 |
| 5 | N=2^13 | 0 | 1 | 0 | 1 | 0 | 1 | 1 |
| 6 | N=2^15 | 0 | 1 | 0 | 1 | 0 | 1 | 1 |
| 7 | 155/30/4/14 bits | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 8 | 0.31s 0.07ms | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 9 | 0.45s 0.11ms | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 10 | 0.65s 0.16ms | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 11 | row 4 values | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 12 | 2^14 slots | 0 | 1 | 1 | 1 | 1 | 1 | 1 |
| 13 | Fig 4 caption tuple | 0 | 1 | 1 | 1 | 0 | 1 | 1 |
| 14 | f(x)=(1+exp(-x))^-1 | 0 | 1 | 1 | 1 | 1 | 1 | 1 |
| 15 | Taylor series | 0 | 1 | 1 | 1 | 1 | 1 | 1 |
| 16 | inline x^16, x^1024 | 0 | 1 | 0 | 1 | 0 | 1 | 1 |
| | **Total** | **6** | **16** | **10** | **16** | **9** | **16** | **16** |

## 2018-421-p49 (20 items)

| # | Item | pdftotext | MinerU2.5-Pro | Granite Docling V2 | Qwen3-VL-8B | Marker | PaddleOCR-VL 1.6 | PaddleOCR-VL 1.8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Translation row | 1 | 1 | 1 | 1 | 0 | 1 | 1 |
| 2 | Rotation row X^{u_i} | 0 | 1 | 0 | 1 | 0 | 0 | 1 |
| 3 | Z[X]-linear sums | 0 | 1 | 1 | 1 | 0 | 1 | 1 |
| 4 | sum ‖v_i‖_2^2 theta_i | 0 | 1 | 0 | 1 | 0 | 1 | 1 |
| 5 | SampleExtract row | 0 | 1 | 0 | 1 | 0 | 1 | 1 |
| 6 | f(m_1..m_p) R-lipschitzian | 1 | 1 | 1 | 1 | 0 | 1 | 1 |
| 7 | PubKS_KS(...) | 1 | 1 | 1 | 1 | 0 | 1 | 1 |
| 8 | PrivKS_KS(f)(...) | 1 | 1 | 1 | 1 | 0 | 1 | 1 |
| 9 | R^2 theta + n log(1/alpha) Cst_KS | 0 | 1 | 0 | 1 | 1 | 1 | 1 |
| 10 | R^2 theta + np log(1/alpha) Cst_KS | 0 | 1 | 0 | 1 | 1 | 1 | 1 |
| 11 | C_1 boxdot c_2 | 1 | 0 | 0 | 0 | 0 | 1 | 1 |
| 12 | b_1 theta_2 + Cst_TRGSW theta_1 | 1 | 1 | 1 | 1 | 0 | 1 | 1 |
| 13 | CMux row | 1 | 1 | 1 | 1 | 0 | 1 | 0 |
| 14 | max(...) + Cst_TRGSW theta_1 | 1 | 1 | 1 | 1 | 0 | 1 | 1 |
| 15 | X^{-phi(c_1)} mu_2 | 0 | 1 | 0 | 1 | 0 | 1 | 1 |
| 16 | theta + n Cst_TRGSW | 1 | 1 | 1 | 1 | 0 | 1 | 1 |
| 17 | Bootstrapping row | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 18 | caption symbols | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 19 | delta>1, m-dim basis B volume V | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 20 | delta^m V^{1/m} | 0 | 1 | 1 | 1 | 1 | 1 | 1 |
| | **Total** | **12** | **19** | **13** | **19** | **6** | **19** | **19** |

## 2012-099-p14 (20 items)

| # | Item | pdftotext | MinerU2.5-Pro | Granite Docling V2 | Qwen3-VL-8B | Marker | PaddleOCR-VL 1.6 | PaddleOCR-VL 1.8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | (F_{2^8})^16 | 0 | 1 | 0 | 1 | 0 | 1 | 1 |
| 2 | X->X^{g^i} | 0 | 1 | 1 | 1 | 0 | 1 | 1 |
| 3 | g in (Z/mZ)^* | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 4 | c'' | 0 | 1 | 1 | 1 | 0 | 1 | 1 |
| 5 | l/16 | 0 | 1 | 1 | 1 | 0 | 1 | 1 |
| 6 | a ~ [16 alphas] | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 7 | matrix A | 1 | 1 | 1 | 1 | 0 | 1 | 1 |
| 8 | a_11,a_6,a_1 / A_11,A_6,A_1 | 1 | 1 | 1 | 1 | 0 | 1 | 1 |
| 9 | a_11 ~ | 1 | 1 | 0 | 1 | 1 | 1 | 1 |
| 10 | a_6 ~ | 1 | 1 | 0 | 1 | 1 | 1 | 1 |
| 11 | a_1 ~ | 1 | 1 | 0 | 1 | 1 | 1 | 1 |
| 12 | matrix A_11 | 1 | 1 | 1 | 1 | 0 | 1 | 1 |
| 13 | matrix A_6 | 1 | 1 | 1 | 1 | 0 | 1 | 1 |
| 14 | matrix A_1 | 1 | 1 | 1 | 1 | 0 | 1 | 1 |
| 15 | C_1, C_X, C_{X+1} | 1 | 1 | 1 | 1 | 1 | 1 | 0 |
| 16 | B'_0 | 0 | 1 | 1 | 1 | 0 | 1 | 1 |
| 17 | B'_1 | 0 | 1 | 1 | 1 | 0 | 1 | 1 |
| 18 | B'_2 | 0 | 1 | 1 | 1 | 0 | 1 | 1 |
| 19 | B'_3 | 0 | 1 | 1 | 1 | 0 | 1 | 1 |
| 20 | B = B'_0 + (B'_1 >> 1) + ... | 0 | 1 | 1 | 1 | 1 | 1 | 1 |
| | **Total** | **11** | **20** | **16** | **20** | **7** | **20** | **19** |

## 2012-144-p7 (17 items)

| # | Item | pdftotext | MinerU2.5-Pro | Granite Docling V2 | Qwen3-VL-8B | Marker | PaddleOCR-VL 1.6 | PaddleOCR-VL 1.8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | r_a size bound | 0 | 1 | 1 | 1 | 1 | 1 | 1 |
| 2 | m1.m2=[..]_t + t.r_m, ‖r_m‖<(t.d_R)/4 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 3 | v1.v2=[..]_D + D.r_v, bound (E^2.d_R)/D | 0 | 1 | 1 | 1 | 1 | 1 | 1 |
| 4 | t.D = q - r_t(q) | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 5 | big eq line 1 (fraction) | 0 | 1 | 1 | 1 | 0 | 1 | 1 |
| 6 | line 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 7 | line 3 (two fractions) | 0 | 1 | 1 | 1 | 0 | 1 | 1 |
| 8 | d_R.(t+1/2)^2+1/2 | 0 | 1 | 1 | 1 | 1 | 1 | 1 |
| 9 | rounded eq line 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| 10 | rounded eq line 2 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| 11 | Lemma 2 conditions | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 12 | ct1(x).ct2(x)=c0+c1.x+c2.x^2 | 0 | 1 | 1 | 1 | 1 | 1 | 1 |
| 13 | lemma eq with rounding | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| 14 | ‖v3‖ bound | 0 | 1 | 1 | 1 | 1 | 1 | 1 |
| 15 | factor 2.t.d_R^2.‖s‖ | 0 | 1 | 1 | 1 | 1 | 1 | 1 |
| 16 | ct, ct' | 0 | 1 | 1 | 1 | 1 | 1 | 1 |
| 17 | relinearisation eq | 0 | 1 | 1 | 1 | 1 | 1 | 1 |
| | **Total** | **4** | **17** | **14** | **14** | **12** | **14** | **14** |

## 2021-729-p17 (20 items)

| # | Item | pdftotext | MinerU2.5-Pro | Granite Docling V2 | Qwen3-VL-8B | Marker | PaddleOCR-VL 1.6 | PaddleOCR-VL 1.8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Alg 4 header | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 2 | s in Z_q^n | 0 | 1 | 0 | 1 | 1 | 1 | 1 |
| 3 | s' in Z_q^{kN} | 0 | 1 | 0 | 1 | 0 | 0 | 1 |
| 4 | S' in R_q^k | 0 | 1 | 0 | 1 | 0 | 0 | 1 |
| 5 | S'^(i) sum formula | 0 | 1 | 0 | 1 | 0 | 0 | 1 |
| 6 | P_1 (blackboard 1) LUT | 1 | 1 | 0 | 0 | 0 | 1 | 1 |
| 7 | (beta,m')=PTModSwitch_q(...) | 0 | 1 | 0 | 1 | 1 | 1 | 1 |
| 8 | CT_f = GLWE_{S'}(...) | 0 | 1 | 0 | 1 | 0 | 1 | 1 |
| 9 | ct_in = LWE_s(...) in Z_q^{n+1} | 0 | 1 | 0 | 1 | 0 | 1 | 1 |
| 10 | BSK set | 0 | 1 | 0 | 0 | 0 | 0 | 1 |
| 11 | RLK set | 0 | 1 | 0 | 1 | 0 | 0 | 0 |
| 12 | KSK set | 0 | 1 | 0 | 1 | 0 | 0 | 0 |
| 13 | Output ct_out = LWE_{s'}(...) | 0 | 1 | 0 | 0 | 0 | 1 | 1 |
| 14 | line 2 | 0 | 1 | 0 | 0 | 0 | 1 | 1 |
| 15 | line 3 | 0 | 1 | 0 | 0 | 0 | 1 | 1 |
| 16 | line 4 | 1 | 1 | 0 | 1 | 0 | 1 | 1 |
| 17 | theorem S', s' | 0 | 1 | 0 | 1 | 0 | 1 | 0 |
| 18 | q 2^theta / (Delta_in 2^kappa) < 2N | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 19 | theorem PTModSwitch | 0 | 1 | 0 | 1 | 1 | 1 | 1 |
| 20 | chi_{sigma^(1)}, chi_{sigma^(2)} | 0 | 1 | 0 | 1 | 0 | 1 | 0 |
| | **Total** | **3** | **19** | **1** | **14** | **4** | **13** | **15** |

## 2011-133-p9 (17 items)

| # | Item | pdftotext | MinerU2.5-Pro | Granite Docling V2 | Qwen3-VL-8B | Marker | PaddleOCR-VL 1.6 | PaddleOCR-VL 1.8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | A<-0, A in M_{s x (p+1)}(Z_d) | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 2 | y <- c.x_i (mod d) | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 3 | for j from 0 upto S-1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 4 | sum <- sum xor c_{i,j} | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 5 | b <- compute_bits(y) | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 6 | A_{i,u} <- A_{i,u} xor (b_u . c_{i,j}) | 1 | 1 | 1 | 1 | 1 | 1 | 0 |
| 7 | y <- y.R (mod d) | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 8 | a <- school_book_add(A); cbar <- sum xor a_0; return (cbar) | 0 | 1 | 0 | 1 | 0 | 1 | 1 |
| 9 | T_bits formula exactly as printed | 0 | 1 | 0 | 0 | 0 | 0 | 1 |
| 10 | cbar_i = BitRecrypt([c.w_i]_d, pk) | 0 | 1 | 1 | 1 | 1 | 1 | 0 |
| 11 | cbar <- sum cbar_i (.) alpha^i | 0 | 1 | 1 | 1 | 0 | 1 | 1 |
| 12 | alpha^i (mod d), w_i | 0 | 1 | 1 | 1 | 1 | 1 | 1 |
| 13 | Alg 2: cbar <- 0 | 0 | 1 | 0 | 1 | 0 | 1 | 1 |
| 14 | cbar_i <- BitRecrypt(...) | 0 | 1 | 0 | 1 | 1 | 0 | 1 |
| 15 | cbar <- cbar xor cbar_i (.) alpha^i | 0 | 1 | 0 | 1 | 1 | 1 | 1 |
| 16 | N.T_bits + 2.N.T_mod,d | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 17 | algorithm name BitRecrypt in the header | 1 | 1 | 1 | 1 | 1 | 0 | 0 |
| | **Total** | **9** | **17** | **12** | **16** | **13** | **14** | **14** |

## 2022-1167-p10 (24 items)

| # | Item | pdftotext | MinerU2.5-Pro | Granite Docling V2 | Qwen3-VL-8B | Marker | PaddleOCR-VL 1.6 | PaddleOCR-VL 1.8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Table 4 rows (1 of 2) | 0 | 1 | 1 | 1 | 0 | 1 | 1 |
| 2 | Table 4 rows (2 of 2) | 0 | 1 | 1 | 1 | 0 | 1 | 1 |
| 3 | Table 5 rows (iter 1..9, 14) (1 of 10) | 0 | 1 | 1 | 1 | 0 | 1 | 1 |
| 4 | Table 5 rows (iter 1..9, 14) (2 of 10) | 0 | 1 | 1 | 1 | 0 | 1 | 1 |
| 5 | Table 5 rows (iter 1..9, 14) (3 of 10) | 0 | 1 | 1 | 1 | 0 | 1 | 1 |
| 6 | Table 5 rows (iter 1..9, 14) (4 of 10) | 0 | 1 | 1 | 1 | 0 | 1 | 1 |
| 7 | Table 5 rows (iter 1..9, 14) (5 of 10) | 0 | 1 | 1 | 1 | 0 | 1 | 1 |
| 8 | Table 5 rows (iter 1..9, 14) (6 of 10) | 0 | 1 | 1 | 1 | 0 | 1 | 1 |
| 9 | Table 5 rows (iter 1..9, 14) (7 of 10) | 0 | 1 | 1 | 1 | 0 | 1 | 1 |
| 10 | Table 5 rows (iter 1..9, 14) (8 of 10) | 0 | 1 | 1 | 1 | 0 | 1 | 1 |
| 11 | Table 5 rows (iter 1..9, 14) (9 of 10) | 0 | 1 | 1 | 1 | 0 | 1 | 1 |
| 12 | Table 5 rows (iter 1..9, 14) (10 of 10) | 0 | 1 | 1 | 1 | 0 | 1 | 1 |
| 13 | Table 6 rows (1 of 2) | 0 | 1 | 1 | 1 | 0 | 1 | 1 |
| 14 | Table 6 rows (2 of 2) | 0 | 1 | 1 | 1 | 0 | 1 | 1 |
| 15 | Table 7 rows (1 of 2) | 0 | 1 | 1 | 1 | 0 | 1 | 1 |
| 16 | Table 7 rows (2 of 2) | 0 | 1 | 1 | 1 | 0 | 1 | 1 |
| 17 | Table 8 rows (1 of 2) | 0 | 1 | 1 | 1 | 0 | 1 | 1 |
| 18 | Table 8 rows (2 of 2) | 0 | 1 | 1 | 1 | 0 | 1 | 1 |
| 19 | Table 9 rows (1 of 2) | 0 | 1 | 1 | 1 | 0 | 1 | 1 |
| 20 | Table 9 rows (2 of 2) | 0 | 1 | 1 | 1 | 0 | 1 | 1 |
| 21 | formula for k | 0 | 1 | 1 | 0 | 0 | 1 | 1 |
| 22 | N = 2^17 | 0 | 1 | 1 | 1 | 1 | 1 | 1 |
| 23 | 51.4s.3 = 154.2s, 51.4s.5 = 257s | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 24 | 51.4s.14 = 719.6s | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| | **Total** | **2** | **24** | **24** | **23** | **3** | **24** | **24** |

## 2022-1602-p19 (12 items)

| # | Item | pdftotext | MinerU2.5-Pro | Granite Docling V2 | Qwen3-VL-8B | Marker | PaddleOCR-VL 1.6 | PaddleOCR-VL 1.8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Table I header structure | 0 | 1 | 1 | 1 | 0 | 1 | 1 |
| 2 | row Second Generation marks | 0 | 1 | 1 | 1 | 0 | 1 | 1 |
| 3 | row Third Generation marks | 0 | 1 | 1 | 1 | 0 | 1 | 1 |
| 4 | row Fourth Generation marks (last is a grey dot) | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 5 | F = 2^{2^f}+1 | 0 | 1 | 1 | 1 | 0 | 1 | 1 |
| 6 | s in Z_q^n, b in Z_q^m | 0 | 1 | 1 | 1 | 0 | 1 | 1 |
| 7 | A in (Z_q)^{m x n}, As+e = b mod q | 0 | 1 | 1 | 1 | 1 | 1 | 1 |
| 8 | e in Z_q^m, chi | 0 | 1 | 1 | 1 | 0 | 1 | 1 |
| 9 | log t_BKZ(d_0) = 1.8/log d_0 - 110 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 10 | both footnote URLs | 1 | 1 | 1 | 1 | 1 | 0 | 0 |
| 11 | Fig. 10 text captured | 1 | 0 | 1 | 0 | 1 | 0 | 0 |
| 12 | Fig. 11 text captured | 1 | 0 | 1 | 0 | 1 | 0 | 0 |
| | **Total** | **4** | **9** | **11** | **9** | **5** | **8** | **8** |

## 2024-1881-p6 (20 items)

| # | Item | pdftotext | MinerU2.5-Pro | Granite Docling V2 | Qwen3-VL-8B | Marker | PaddleOCR-VL 1.6 | PaddleOCR-VL 1.8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Fig 3 parameters | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 2 | Fig 3 hat-L = (bar-L, bar-L) equations | 0 | 1 | 0 | 0 | 0 | 1 | 1 |
| 3 | Table 1 caption sets | 0 | 1 | 1 | 1 | 1 | 1 | 1 |
| 4 | Table 1 header with daggers | 1 | 1 | 1 | 1 | 0 | 1 | 1 |
| 5 | Basic row | 0 | 1 | 1 | 1 | 0 | 1 | 1 |
| 6 | DiagBlock row | 0 | 1 | 1 | 1 | 0 | 1 | 1 |
| 7 | table footnote | 1 | 1 | 1 | 1 | 0 | 0 | 1 |
| 8 | hat-L_r(C^(i)), i in [d_n], r in [n_c] | 0 | 1 | 0 | 1 | 0 | 1 | 1 |
| 9 | order tuple C_{0,d_n-i}.. | 0 | 1 | 1 | 1 | 0 | 1 | 1 |
| 10 | (c-1).n_c ~ n | 0 | 1 | 1 | 1 | 1 | 1 | 1 |
| 11 | 2(d_n-1).n_c ~ 2d/c | 0 | 1 | 1 | 1 | 1 | 1 | 1 |
| 12 | O(d), O(n) | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 13 | Fig 4 caption incl. U'_k(A) in R^n | 0 | 0 | 1 | 1 | 1 | 0 | 0 |
| 14 | m<=n, s=cn | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 15 | m_c, n_c | 0 | 1 | 1 | 1 | 0 | 1 | 1 |
| 16 | U encodings | 0 | 1 | 1 | 1 | 0 | 0 | 1 |
| 17 | L_{cj}(C) encoding | 0 | 1 | 1 | 1 | 0 | 0 | 1 |
| 18 | sum formula for L_{cj+r}(C) | 0 | 1 | 0 | 1 | 1 | 0 | 1 |
| 19 | (m+1)n, mn, mn/c | 0 | 1 | 1 | 1 | 1 | 1 | 1 |
| 20 | hat-L_j(A) eq, ct.B_l, (L_l(B),...,L_l(B)) | 0 | 1 | 1 | 1 | 0 | 0 | 1 |
| | **Total** | **5** | **19** | **17** | **19** | **9** | **14** | **19** |

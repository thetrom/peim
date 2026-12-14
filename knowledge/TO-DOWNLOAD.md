# Papers to download

Generated 2026-12-13 from the knowledge graph, status updated 2026-12-14. These are the sources held on the IACR ePrint archive, which does not let our reader open its PDFs. Each link goes straight to the PDF.

**Status: 45 of 97 are on file.** Hector downloaded them on 2026-12-13. The PDFs and their extracted text are in the project files under `papers/pdf/` and `papers/text/` (not in this repository, since the papers are their authors' work). Rows marked "On file" need no download. Three have been read so far; the rest are read as a rung or a question needs them, and each then gets a note.

**Where to put new ones:** keep the file name the archive gives (for example `2016-421.pdf`) and drop them in the same folder as before, then tell the Teacher thread.

## First: the 24 that matter most

In reading order. The first three are the ones the Syllabus says Rung 1 cannot start without.

| # | Paper | Why | PDF | Save as |
| --- | --- | --- | --- | --- |
| 1 | Homomorphic Encryption for Arithmetic of Approximate Numbers (Cheon et al., 2017) | The scheme every encrypted transformer uses. Rung 1. | [PDF](https://eprint.iacr.org/2016/421.pdf) | `2016-421.pdf` **On file, read in full.** |
| 2 | TFHE: Fast Fully Homomorphic Encryption over the Torus (Chillotti et al., 2018) | The other scheme family. Rung 1. | [PDF](https://eprint.iacr.org/2018/421.pdf) | `2018-421.pdf` **On file, read in part.** |
| 3 | On the Security of Homomorphic Encryption on Approximate Numbers (Li et al., 2021) | Why decrypted results must not be shared. Rung 1. | [PDF](https://eprint.iacr.org/2020/1533.pdf) | `2020-1533.pdf` **On file, read in full.** |
| 4 | Fully Homomorphic Encryption without Bootstrapping (Brakerski et al., 2011) | BGV, the first practical levelled scheme. | [PDF](https://eprint.iacr.org/2011/277.pdf) | `2011-277.pdf` On file, not yet read. |
| 5 | Somewhat Practical Fully Homomorphic Encryption (Fan et al., 2012) | BFV. | [PDF](https://eprint.iacr.org/2012/144.pdf) | `2012-144.pdf` On file, not yet read. |
| 6 | Homomorphic Encryption from Learning with Errors: Conceptually-Simpler, Asymptotically-Faster, Attribute-Based (Gentry et al., 2013) | GSW, the engine inside TFHE bootstrapping. | [PDF](https://eprint.iacr.org/2013/340.pdf) | `2013-340.pdf` On file, not yet read. |
| 7 | FHEW: Bootstrapping Homomorphic Encryption in less than a second (Ducas et al., 2014) | FHEW, first sub-second bootstrapping. | [PDF](https://eprint.iacr.org/2014/816.pdf) | `2014-816.pdf` On file, not yet read. |
| 8 | Faster Fully Homomorphic Encryption: Bootstrapping in less than 0.1 Seconds (Chillotti et al., 2016) | The first TFHE paper. | [PDF](https://eprint.iacr.org/2016/870.pdf) | `2016-870.pdf` On file, not yet read. |
| 9 | Programmable Bootstrapping Enables Efficient Homomorphic Inference of Deep Neural Networks (Chillotti et al., 2021) | Programmable bootstrapping. | [PDF](https://eprint.iacr.org/2021/091.pdf) | `2021-091.pdf` On file, not yet read. |
| 10 | Bootstrapping for Approximate Homomorphic Encryption (Cheon et al., 2018) | First CKKS bootstrapping. | [PDF](https://eprint.iacr.org/2018/153.pdf) | `2018-153.pdf` On file, not yet read. |
| 11 | Demystifying Bootstrapping in Fully Homomorphic Encryption (Badawi et al., 2023) | The survey of bootstrapping across families. Best single read on it. | [PDF](https://eprint.iacr.org/2023/149.pdf) | `2023-149.pdf` On file, not yet read. |
| 12 | Survey on Fully Homomorphic Encryption, Theory, and Applications (Marcolla et al., 2022) | The broad survey of the whole field. | [PDF](https://eprint.iacr.org/2022/1602.pdf) | `2022-1602.pdf` On file, not yet read. |
| 13 | Guide to Fully Homomorphic Encryption over the [Discretized] Torus (Joye, 2021) | The readable guide to TFHE. | [PDF](https://eprint.iacr.org/2021/1402.pdf) | `2021-1402.pdf` On file, not yet read. |
| 14 | Bootstrapping Small Integers With CKKS (Bae et al., 2024) | Lookup tables inside CKKS. Bears on the scheme decision. | [PDF](https://eprint.iacr.org/2024/1637.pdf) | `2024-1637.pdf` On file, not yet read. |
| 15 | Securing Approximate Homomorphic Encryption Using Differential Privacy (Li et al., 2022) | The fix for sharing CKKS results. | [PDF](https://eprint.iacr.org/2022/816.pdf) | `2022-816.pdf` On file, not yet read. |
| 16 | Attacks Against the INDCPA-D Security of Exact FHE Schemes (Cheon et al., 2024) | The same weakness in exact schemes. | [PDF](https://eprint.iacr.org/2024/127.pdf) | `2024-127.pdf` On file, not yet read. |
| 17 | FHE Circuit Privacy Almost For Free (Bourse et al., 2016) | Hiding the weights from the Querier. Phase 3. | [PDF](https://eprint.iacr.org/2016/381.pdf) | `2016-381.pdf` On file, not yet read. |
| 18 | Powerformer: Efficient Privacy-Preserving Transformer with Batch Rectifier-Power Max Function and Optimized Homomorphic Attention (Park et al., 2024) | BERT-tiny on one CPU thread. Our scale. | [PDF](https://eprint.iacr.org/2024/1429.pdf) | `2024-1429.pdf` On file, not yet read. |
| 19 | THOR: Secure Transformer Inference with Homomorphic Encryption (Moon et al., 2025) | BERT-base in 10 minutes on one GPU. | [PDF](https://eprint.iacr.org/2024/1881.pdf) | `2024-1881.pdf` On file, not yet read. |
| 20 | Bootstrapping is All You Need: Secure Transformer Inference via Improved CKKS Functional Bootstrapping (Xiao et al., 2026) | 2026 speed result. | [PDF](https://eprint.iacr.org/2026/1255.pdf) | `2026-1255.pdf` On file, not yet read. |
| 21 | Euston: Efficient and User-Friendly Secure Transformer Inference with Non-Interactivity (Gao et al., 2026) | 2026, cuts the Querier-side cost. | [PDF](https://eprint.iacr.org/2026/046.pdf) | `2026-046.pdf` On file, not yet read. |
| 22 | Privacy-Preserving Machine Learning with Fully Homomorphic Encryption for Deep Neural Network (Lee et al., 2021) | Reports agreement with the plain model (98.43%). Bears on our 99% test. | [PDF](https://eprint.iacr.org/2021/783.pdf) | `2021-783.pdf` On file, not yet read. |
| 23 | Security Guidelines for Implementing Homomorphic Encryption (Bossuat et al., 2024) | Current parameter guidance. | [PDF](https://eprint.iacr.org/2024/463.pdf) | `2024-463.pdf` On file, not yet read. |
| 24 | SoK: Private Transformer Inference Across Systems, Models, and Cryptography (Kei et al., 2026) | The second 2026 map of private transformers. | [PDF](https://eprint.iacr.org/2026/2005.pdf) | `2026-2005.pdf` On file, not yet read. |

## The rest, by layer

### Foundations: the hard problems and the pre-history

- [On Ideal Lattices and Learning with Errors Over Rings](https://eprint.iacr.org/2012/230.pdf) (Lyubashevsky et al., 2010). Save as `2012-230.pdf`. On file, not yet read.
- [A Decade of Lattice Cryptography](https://eprint.iacr.org/2015/939.pdf) (Peikert, 2015). Save as `2015-939.pdf`. On file, not yet read.

### Schemes: the families of FHE

- [Fully Homomorphic Encryption over the Integers](https://eprint.iacr.org/2009/616.pdf) (Dijk et al., 2010). Save as `2009-616.pdf`. On file, not yet read.
- [Fully Homomorphic SIMD Operations](https://eprint.iacr.org/2011/133.pdf) (Smart et al., 2011). Save as `2011-133.pdf`. On file, not yet read.
- [Efficient Fully Homomorphic Encryption from (Standard) LWE](https://eprint.iacr.org/2011/344.pdf) (Brakerski et al., 2011). Save as `2011-344.pdf`. On file, not yet read.
- [Fully Homomorphic Encryption without Modulus Switching from Classical GapSVP](https://eprint.iacr.org/2012/078.pdf) (Brakerski, 2012). Save as `2012-078.pdf`. On file, not yet read.
- [Homomorphic Evaluation of the AES Circuit](https://eprint.iacr.org/2012/099.pdf) (Gentry et al., 2012). Save as `2012-099.pdf`. On file, not yet read.
- [A Full RNS Variant of FV like Somewhat Homomorphic Encryption Schemes](https://eprint.iacr.org/2016/510.pdf) (Bajard et al., 2016). Save as `2016-510.pdf`. On file, not yet read.
- [A Full RNS Variant of Approximate Homomorphic Encryption](https://eprint.iacr.org/2018/931.pdf) (Cheon et al., 2018). Save as `2018-931.pdf`. On file, not yet read.
- [CHIMERA: Combining Ring-LWE-based Fully Homomorphic Encryption Schemes](https://eprint.iacr.org/2018/758.pdf) (Boura et al., 2018). Save as `2018-758.pdf`. On file, not yet read.
- [PEGASUS: Bridging Polynomial and Non-polynomial Evaluations in Homomorphic Encryption](https://eprint.iacr.org/2020/1606.pdf) (Lu et al., 2020). Save as `2020-1606.pdf`. On file, not yet read.

### Bootstrapping: resetting the noise

- [Faster Bootstrapping with Polynomial Error](https://eprint.iacr.org/2014/094.pdf) (Alperin-Sheriff et al., 2014). Save as `2014-094.pdf`. On file, not yet read.
- [Bootstrapping for HElib](https://eprint.iacr.org/2014/873.pdf) (Halevi et al., 2014). Save as `2014-873.pdf`. On file, not yet read.
- [Homomorphic Lower Digits Removal and Improved FHE Bootstrapping](https://eprint.iacr.org/2018/067.pdf) (Chen et al., 2018). Save as `2018-067.pdf`. On file, not yet read.
- [Efficient Bootstrapping for Approximate Homomorphic Encryption with Non-Sparse Keys](https://eprint.iacr.org/2020/1203.pdf) (Bossuat et al., 2020). Save as `2020-1203.pdf`. On file, not yet read.
- [Better Bootstrapping for Approximate Homomorphic Encryption](https://eprint.iacr.org/2019/688.pdf) (Han et al., 2020). Save as `2019-688.pdf`. On file, not yet read.
- [Improved Programmable Bootstrapping with Larger Precision and Efficient Arithmetic Circuits for TFHE](https://eprint.iacr.org/2021/729.pdf) (Chillotti et al., 2021). Save as `2021-729.pdf`. On file, not yet read.
- [META-BTS: Bootstrapping Precision Beyond the Limit](https://eprint.iacr.org/2022/1167.pdf) (Bae et al., 2022). Save as `2022-1167.pdf`. On file, not yet read.
- [Efficient FHEW Bootstrapping with Small Evaluation Keys, and Applications to Threshold Homomorphic Encryption](https://eprint.iacr.org/2022/198.pdf) (Lee et al., 2022). Save as `2022-198.pdf`. On file, not yet read.
- [Bootstrapping for BGV and BFV Revisited](https://eprint.iacr.org/2022/1363.pdf) (Geelen et al., 2022). Save as `2022-1363.pdf`. On file, not yet read.

### Security: what FHE does and does not protect

- [On the concrete hardness of Learning with Errors](https://eprint.iacr.org/2015/046.pdf) (Albrecht et al., 2015). Save as `2015-046.pdf`. On file, not yet read.
- [On the practical CPAD security of "exact" and threshold FHE schemes and libraries](https://eprint.iacr.org/2024/116.pdf) (Checri et al., 2024). Save as `2024-116.pdf`.

### More than one key holder: threshold and multi-key

- [Multiparty Computation with Low Communication, Computation and Interaction via Threshold FHE](https://eprint.iacr.org/2011/613.pdf) (Asharov et al., 2011). Save as `2011-613.pdf`.
- [On-the-Fly Multiparty Computation on the Cloud via Multikey Fully Homomorphic Encryption](https://eprint.iacr.org/2013/094.pdf) (López-Alt et al., 2012). Save as `2013-094.pdf`.
- [Threshold Cryptosystems From Threshold Fully Homomorphic Encryption](https://eprint.iacr.org/2017/956.pdf) (Boneh et al., 2017). Save as `2017-956.pdf`.
- [Efficient Multi-Key Homomorphic Encryption with Packed Ciphertexts with Application to Oblivious Neural Network Inference](https://eprint.iacr.org/2019/524.pdf) (Chen et al., 2019). Save as `2019-524.pdf`.
- [Multiparty Homomorphic Encryption from Ring-Learning-With-Errors](https://eprint.iacr.org/2020/304.pdf) (Mouchet et al., 2020). Save as `2020-304.pdf`.

### Software: libraries and compilers

- [Algorithms in HElib](https://eprint.iacr.org/2014/106.pdf) (Halevi et al., 2014). Save as `2014-106.pdf`.
- [Design and implementation of HElib: a homomorphic encryption library](https://eprint.iacr.org/2020/1481.pdf) (Halevi et al., 2020). Save as `2020-1481.pdf`.
- [OpenFHE: Open-Source Fully Homomorphic Encryption Library](https://eprint.iacr.org/2022/915.pdf) (Badawi et al., 2022). Save as `2022-915.pdf`.
- [SoK: New Insights into Fully Homomorphic Encryption Libraries via Standardized Benchmarks](https://eprint.iacr.org/2022/425.pdf) (Gouert et al., 2023). Save as `2022-425.pdf`.
- [Phantom: A CUDA-Accelerated Word-Wise Homomorphic Encryption Library](https://eprint.iacr.org/2023/049.pdf) (Yang et al., 2023). Save as `2023-049.pdf`.

### Hardware acceleration

- [Over 100x Faster Bootstrapping in Fully Homomorphic Encryption through Memory-centric Optimization with GPUs](https://eprint.iacr.org/2021/508.pdf) (Jung et al., 2021). Save as `2021-508.pdf`.

### Standards and industry bodies

- [Homomorphic Encryption Standard](https://eprint.iacr.org/2019/939.pdf) (Albrecht et al., 2018). Save as `2019-939.pdf`.

### Deployed and classic applications outside machine learning

- [Fast Private Set Intersection from Homomorphic Encryption](https://eprint.iacr.org/2017/299.pdf) (Chen et al., 2017). Save as `2017-299.pdf`.
- [PIR with compressed queries and amortized query processing](https://eprint.iacr.org/2017/1142.pdf) (Angel et al., 2018). Save as `2017-1142.pdf`.
- [Spiral: Fast, High-Rate Single-Server PIR via FHE Composition](https://eprint.iacr.org/2022/368.pdf) (Menon et al., 2022). Save as `2022-368.pdf`.
- [One Server for the Price of Two: Simple and Fast Single-Server Private Information Retrieval](https://eprint.iacr.org/2022/949.pdf) (Henzinger et al., 2023). Save as `2022-949.pdf`.

### HE with multi-party computation

- [Multiparty Computation from Somewhat Homomorphic Encryption](https://eprint.iacr.org/2011/535.pdf) (Damgård et al., 2011). Save as `2011-535.pdf`.
- [ABY3: A Mixed Protocol Framework for Machine Learning](https://eprint.iacr.org/2018/403.pdf) (Mohassel et al., 2018). Save as `2018-403.pdf`.

### HE with zero-knowledge proofs: verifiable computation

- [On the Size of Pairing-based Non-interactive Arguments](https://eprint.iacr.org/2016/260.pdf) (Groth, 2016). Save as `2016-260.pdf`.
- [Boosting Verifiable Computation on Encrypted Data](https://eprint.iacr.org/2020/132.pdf) (Fiore et al., 2020). Save as `2020-132.pdf`.
- [zkCNN: Zero Knowledge Proofs for Convolutional Neural Network Predictions and Accuracy](https://eprint.iacr.org/2021/673.pdf) (Liu et al., 2021). Save as `2021-673.pdf`.
- [Verifiable FHE via Lattice-based SNARKs](https://eprint.iacr.org/2024/032.pdf) (Atapoor et al., 2024). Save as `2024-032.pdf`.
- [Towards Verifiable FHE in Practice: Proving Correct Execution of TFHE's Bootstrapping using plonky2](https://eprint.iacr.org/2024/451.pdf) (Thibault et al., 2024). Save as `2024-451.pdf`.

### HE with trusted hardware

- [Intel SGX Explained](https://eprint.iacr.org/2016/086.pdf) (Costan et al., 2016). Save as `2016-086.pdf`.
- [CHEX-MIX: Combining Homomorphic Encryption with Trusted Execution Environments for Two-party Oblivious Inference in the Cloud](https://eprint.iacr.org/2021/1603.pdf) (Natarajan et al., 2021). Save as `2021-1603.pdf`.

### HE with federated learning

- [Privacy-Preserving Deep Learning via Additively Homomorphic Encryption](https://eprint.iacr.org/2017/715.pdf) (Phong et al., 2017). Save as `2017-715.pdf`.
- [Practical Secure Aggregation for Privacy Preserving Machine Learning](https://eprint.iacr.org/2017/281.pdf) (Bonawitz et al., 2017). Save as `2017-281.pdf`.

### Private inference: running a model on encrypted input

- [Oblivious Neural Network Predictions via MiniONN transformations](https://eprint.iacr.org/2017/452.pdf) (Liu et al., 2017). Save as `2017-452.pdf`.
- [Privacy-Preserving Classification on Deep Neural Network](https://eprint.iacr.org/2017/035.pdf) (Chabanne et al., 2017). Save as `2017-035.pdf`.
- [GAZELLE: A Low Latency Framework for Secure Neural Network Inference](https://eprint.iacr.org/2018/073.pdf) (Juvekar et al., 2018). Save as `2018-073.pdf`.
- [Fast Homomorphic Evaluation of Deep Discretized Neural Networks](https://eprint.iacr.org/2017/1114.pdf) (Bourse et al., 2018). Save as `2017-1114.pdf`.
- [Delphi: A Cryptographic Inference Service for Neural Networks](https://eprint.iacr.org/2020/050.pdf) (Mishra et al., 2020). Save as `2020-050.pdf`.
- [CrypTFlow2: Practical 2-Party Secure Inference](https://eprint.iacr.org/2020/1002.pdf) (Rathee et al., 2020). Save as `2020-1002.pdf`.
- [Minimax Approximation of Sign Function by Composite Polynomial for Homomorphic Comparison](https://eprint.iacr.org/2020/834.pdf) (Lee et al., 2020). Save as `2020-834.pdf`.
- [Efficient Homomorphic Comparison Methods with Optimal Complexity](https://eprint.iacr.org/2019/1234.pdf) (Cheon et al., 2020). Save as `2019-1234.pdf`.
- [Cheetah: Lean and Fast Secure Two-Party Deep Neural Network Inference](https://eprint.iacr.org/2022/207.pdf) (Huang et al., 2022). Save as `2022-207.pdf`.
- [Low-Complexity Deep Convolutional Neural Networks on Fully Homomorphic Encryption Using Multiplexed Parallel Convolutions](https://eprint.iacr.org/2021/1688.pdf) (Lee et al., 2022). Save as `2021-1688.pdf`.
- [Towards Practical Secure Neural Network Inference: The Journey So Far and the Road Ahead](https://eprint.iacr.org/2022/1483.pdf) (Mann et al., 2023). Save as `2022-1483.pdf`.
- [BOLT: Privacy-Preserving, Accurate and Efficient Inference for Transformers](https://eprint.iacr.org/2023/1893.pdf) (Pang et al., 2023). Save as `2023-1893.pdf`.
- [BumbleBee: Secure Two-party Inference Framework for Large Transformers](https://eprint.iacr.org/2023/1678.pdf) (Lu et al., 2023). Save as `2023-1678.pdf`.
- [CipherGPT: Secure Two-Party GPT Inference](https://eprint.iacr.org/2023/1147.pdf) (Hou et al., 2023). Save as `2023-1147.pdf`.
- [Zephyr: GPU-Efficient Homomorphic Encryption for Privacy-Preserving Transformer Inference](https://eprint.iacr.org/2026/932.pdf) (Seo et al., 2026). Save as `2026-932.pdf`.
- [ATLAS: Automated Approximation of Transformers for Efficient Homomorphic Inference in One Hour](https://eprint.iacr.org/2026/1817.pdf) (Xie et al., 2026). Save as `2026-1817.pdf`.

### Private training: learning from encrypted data

- [ML Confidential: Machine Learning on Encrypted Data](https://eprint.iacr.org/2012/323.pdf) (Graepel et al., 2012). Save as `2012-323.pdf`.
- [SecureML: A System for Scalable Privacy-Preserving Machine Learning](https://eprint.iacr.org/2017/396.pdf) (Mohassel et al., 2017). Save as `2017-396.pdf`.
- [Secure Logistic Regression Based on Homomorphic Encryption: Design and Evaluation](https://eprint.iacr.org/2018/074.pdf) (Kim et al., 2018). Save as `2018-074.pdf`.
- [Logistic Regression Model Training based on the Approximate Homomorphic Encryption](https://eprint.iacr.org/2018/254.pdf) (Kim et al., 2018). Save as `2018-254.pdf`.
- [Efficient Logistic Regression on Large Encrypted Data](https://eprint.iacr.org/2018/662.pdf) (Han et al., 2018). Save as `2018-662.pdf`.
- [Doing Real Work with FHE: The Case of Logistic Regression](https://eprint.iacr.org/2018/202.pdf) (Crawford et al., 2018). Save as `2018-202.pdf`.
- [FLoRA: LoRA Fine-Tuning for Language Models under Fully Homomorphic Encryption](https://eprint.iacr.org/2026/3033.pdf) (Ahmed et al., 2026). Save as `2026-3033.pdf`.
- [PriFT: Private Fine-Tuning using off-the-shelf MPC and HE libraries](https://eprint.iacr.org/2026/1381.pdf) (Ma et al., 2026). Save as `2026-1381.pdf`.

## Not on this list

Sources on arXiv and on open conference sites can be read without your help, 100,000 characters at a time. Fourteen sources are known only from a catalogue record (Gentry 2009, Regev 2005, the textbooks, the ISO standard and others); those are listed in [FIELD-MAP.md](FIELD-MAP.md), Part 4. Of them, Gentry 2009 is the one worth having: https://doi.org/10.1145/1536414.1536440 (ACM, may need a login).

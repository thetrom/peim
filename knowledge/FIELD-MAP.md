# Field map: homomorphic encryption and its neighbours

The Teacher's map of the whole field, from the question asked in 1978 to the work of late 2026. Written 2026-12-13. It sits beside the [Syllabus](SYLLABUS.md): the Syllabus is the route to the Capstone, this is the country the route runs through.

## How to read this

It is in Lego order. Part 1 is the finished thing: the whole field on one page. Part 2 takes it apart, one layer at a time. Part 3 is what it means for building a privacy-enhanced model. Part 4 says what has not been read.

Behind this page is a knowledge graph: 190 sources and 76 concepts, with typed links between them, kept in [graph/](graph/). Two files are generated from it:

- [INDEX.md](INDEX.md) lists every source by layer, with a link, a one-line contribution and how well it is grounded.
- [CONCEPTS.md](CONCEPTS.md) gives each concept a plain-language explanation and the sources linked to it.

Every claim below carries a tag. They are the graph's grounding levels:

| Tag | Meaning |
| --- | --- |
| **[note]** | Read beyond the abstract. There is a note in [notes/](notes/) that says how much was read. |
| **[abstract]** | Only the source's own abstract page was read. Good for what it claims, not for its details. |
| **[secondary]** | Known from a news article, blog or announcement about the work. |
| **[record]** | Only a catalogue listing was checked. Nothing of the content was read. |
| **[ours]** | Our own reasoning. Not a published result. |

Most of the field is at **[abstract]**: 146 of 190 sources. That is honest breadth, not depth. Depth comes when a rung or a question needs a paper, and the paper is then read and gets a note.

---

## Part 1. The finished thing

### The idea in one picture

```mermaid
flowchart LR
    A[Your data] -->|lock with your key| B[Ciphertext]
    B -->|someone else computes<br/>without the key| C[Ciphertext of the answer]
    C -->|unlock with your key| D[The answer]
```

Homomorphic encryption lets someone compute on data while it stays encrypted, and decrypting the result gives the same answer as computing on the original. **[abstract]** (Ko 2025)

Three facts explain almost everything else in the field:

1. **Every operation adds noise.** Encryption hides the data under a little random noise, and each addition or multiplication makes the noise bigger. Too much and the answer cannot be recovered. Early schemes could therefore only do a limited number of operations. **[note]** (Acar et al. 2017, §1)
2. **Bootstrapping resets the noise, and it is the slow part.** Gentry's 2009 breakthrough was to run the decryption procedure on the ciphertext while it is still encrypted, which gives a fresh ciphertext with low noise. **[record]** (Gentry 2009) Bootstrapping may take over 90% of end-to-end time. **[note]** (Zhang et al. 2022, §4)
3. **Only adding and multiplying are native.** Anything else (compare, divide, exponential) has to be approximated by a polynomial or looked up in a table. **[note]** (Viand et al. 2021, §III-C)

### The whole field as layers

```mermaid
flowchart TB
    L1[1. Foundations<br/>hard lattice problems: LWE, ring-LWE] --> L2
    L2[2. Schemes<br/>BGV, BFV, CKKS, GSW, FHEW, TFHE] --> L3[3. Bootstrapping]
    L2 --> L4[4. Security<br/>what is and is not protected]
    L2 --> L5[5. Several key holders<br/>threshold and multi-key]
    L3 --> L6[6. Software<br/>libraries and compilers]
    L6 --> L7[7. Hardware<br/>CPU, GPU, FPGA, custom chips]
    L4 --> L8[8. Standards]
    L6 --> AP[9. Applications]
    AP --> P[10 to 14. HE with the other<br/>privacy technologies<br/>MPC, ZK, TEE, DP, FL]
    P --> I[15. Private inference]
    P --> T[16. Private training]
    I --> M[17. The model side<br/>transformers, decision models]
    T --> M
```

### The history in one line

```mermaid
timeline
    1978 : The question is asked (Rivest, Adleman, Dertouzos)
    1999 : Paillier, add-only encryption
    2005 : LWE, the hard problem (Regev)
    2009 : Gentry, the first FHE, with bootstrapping
    2011-2013 : Second generation, BGV, BFV, GSW, packing many values per ciphertext
    2014-2016 : Fast bootstrapping, FHEW under 1 s, TFHE under 0.1 s. CryptoNets, the first encrypted neural network
    2017-2018 : CKKS, real numbers, then CKKS bootstrapping. First community standard
    2018-2022 : Hybrid HE plus MPC inference (Gazelle to Cheetah). GPUs and chip designs. Deep networks under CKKS
    2021-2024 : Sharing decrypted results found unsafe, for CKKS then for exact schemes
    2022-2026 : Encrypted transformers, from THE-X to BERT-base in minutes on one GPU. ISO standard. Intel prototype chip
```

Sources for the line: 1978 and 2009 **[abstract]** (Joye 2021: "an open challenge posed in 1978 and … first solved in 2009 by Gentry") and **[record]**; the rest from the abstracts and notes of the papers named, all in [INDEX.md](INDEX.md).

---

## Part 2. Taking it apart, layer by layer

Each layer names where to start, then the landmarks, then where it stands now. Full lists with links are in [INDEX.md](INDEX.md) under the same layer number.

### Layer 0. Orientation

Start with one of these, not with a scheme paper.

- Marcolla et al. 2022, the broad survey: maths, schemes, security, machine learning, libraries and hardware. **[abstract]**
- Acar et al. 2017, the history of partial, somewhat and fully homomorphic schemes. **[note](notes/2017-acar-he-survey.md)**
- Ko 2025, a textbook built from the ground up, in four parts: basic maths, lattice cryptography, generic FHE operations, then TFHE, BFV, CKKS and BGV with a Python demo library. Still being revised in 2026. **[abstract]**, table of contents read.
- Joye 2021, the guide to TFHE. **[abstract]**

### Layer 1. Foundations

FHE's security rests on the **learning with errors** problem (LWE, Regev 2005 **[record]**) and its faster ring version (ring-LWE, Lyubashevsky, Peikert and Regev 2010 **[abstract]**). Lattice schemes "appear to hold up against quantum attacks" (Peikert 2015 **[abstract]**). The same family of problems underlies the US post-quantum encryption standard, FIPS 203 **[record]**. That is the sense in which FHE is "post-quantum": it stands on the problems the post-quantum standards chose, and falls with them if they fall. **[ours]**

Before FHE there were schemes that could do one operation only: RSA multiplies, Paillier adds. **[note]** (Acar et al. 2017, §3.1) and **[record]** (Paillier 1999)

### Layer 2. Schemes

There are three working families. This table is the single most useful thing to be able to draw.

| Family | Works on | Strength | Weakness | First papers |
| --- | --- | --- | --- | --- |
| **BGV, BFV** | Exact whole numbers, thousands packed per ciphertext | Exact arithmetic in bulk | No lookup tables during bootstrapping | BGV 2011; Brakerski 2012; Fan and Vercauteren 2012 **[abstract]** |
| **CKKS** | Real numbers, approximately, thousands packed per ciphertext | Highest throughput; natural for machine learning | Answers are slightly inexact; sharing decrypted results needs care | Cheon, Kim, Kim, Song 2017 **[note](notes/2017-cheon-ckks.md)** (full text) |
| **FHEW, TFHE** | Bits or small whole numbers, one at a time | Fastest single bootstrap; applies any lookup table while refreshing | Low throughput; numbers must be squeezed into a few bits | Ducas and Micciancio 2014; Chillotti et al. 2016 **[abstract]** |

The comparison in the Strength and Weakness columns is from Al Badawi and Polyakov 2023. **[abstract]**

Supporting ideas that every library uses: packing many values into one ciphertext (Smart and Vercauteren 2011), relinearisation and modulus switching (Brakerski and Vaikuntanathan 2011), matrix-style ciphertexts (GSW 2013), doing everything in machine-sized numbers (Bajard et al. 2016; Cheon et al. 2018), and switching between schemes mid-computation (CHIMERA 2018; PEGASUS 2020). All **[abstract]**.

The lines between families are blurring. By 2024 to 2026, CKKS bootstrapping can itself apply lookup tables to small whole numbers, in bulk (Bae et al. 2024; Agulló-Domingo et al. 2026). **[abstract]** This matters for our scheme-family decision: "CKKS cannot do exact comparisons" was true in 2021 and is less true now.

### Layer 3. Bootstrapping

The story is speed. HElib: about six minutes per batch (as reported in the FHEW abstract). FHEW 2014: about half a second for one bit. TFHE 2016: under 0.1 seconds, with the key shrunk from 1 GB to 24 MB. CKKS 2018: 139.8 seconds for 128 numbers. Bossuat et al. 2020: 18 seconds for 32,768 numbers with standard security. GPU, 2021: 257 times faster than one CPU thread. All **[abstract]**.

**Programmable bootstrapping** (Chillotti, Joye, Paillier 2021 **[abstract]**) is the idea to hold on to: the refresh step applies a lookup table for free. It is how TFHE does activation functions exactly.

Start with Al Badawi and Polyakov 2023. **[abstract]**

### Layer 4. Security

What FHE promises is narrower than it sounds. Four limits, each with its source:

1. **Do not share decrypted results carelessly.** For CKKS, seeing decrypted results lets an attacker recover the key (Li and Micciancio 2021 **[note](notes/2021-li-ckks-passive-security.md)**, full text). The fix is to add noise after decrypting (Li et al. 2022 **[abstract]**). In 2024 two groups showed the exact schemes, as implemented, have the same weakness (Cheon et al. 2024; Checri et al. 2024 **[abstract]**).
2. **FHE does not check the Host's work.** A cheating Host can do more than return wrong answers; it can use the Querier's reactions to recover the key. **[note](notes/2023-viand-verifiable-fhe.md)**
3. **FHE does not by default hide the function from the key holder.** Hiding the weights from the Querier needs circuit privacy, usually by flooding the result with extra noise. **[note](notes/2021-viand-sok-fhe-compilers.md)**; Bourse et al. 2016 **[abstract]**
4. **No encryption stops model extraction through answers.** Tramèr et al. 2016; Carlini et al. 2024 **[abstract]**

Security levels come from estimating the cost of every known attack on LWE (Albrecht, Player, Scott 2015 **[abstract]**).

### Layer 5. Several key holders

Two shapes. **Threshold**: one public key, the secret key split among parties who must cooperate to decrypt (Asharov, Jain, Wichs 2011; Mouchet et al. 2020 **[abstract]**). **Multi-key**: ciphertexts under unrelated keys are combined later (López-Alt, Tromer, Vaikuntanathan 2012; Chen et al. 2019 **[abstract]**). These are what Phase 3 and Phase 5 will need, since a marketplace has a Model Owner and a Querier who should not hold each other's keys. **[ours]**

### Layer 6. Software

A **library** gives you the operations and leaves parameter choice and noise management to you. A **compiler** makes those choices. The five things that make FHE programming hard are parameter selection, encoding, the ban on branching on encrypted data, packing, and ciphertext maintenance. **[note](notes/2021-viand-sok-fhe-compilers.md)**

| Tool | What it is | Grounding |
| --- | --- | --- |
| HElib | The first widely used library. C++, BGV and CKKS. | abstract |
| Microsoft SEAL | C++ library, BFV and CKKS. Underneath TenSEAL. | [note](notes/2021-benaissa-tenseal.md) |
| OpenFHE | Successor to PALISADE. All families, bootstrapping, scheme switching, hardware back-ends. Used by FHE-BERT-Tiny. | abstract; [note](notes/2024-rovida-fhe-bert-tiny.md) |
| Lattigo | Go library with multiparty schemes built in. | abstract |
| TFHE-rs, Concrete | Zama's TFHE libraries. | [note](notes/2023-stoian-tfhe-dnn.md) |
| TenSEAL | Python tensors on SEAL. | [note](notes/2021-benaissa-tenseal.md) |
| Phantom, Cheddar, FIDESlib | GPU libraries. FIDESlib pairs with OpenFHE on the client. | abstract |
| Orion | PyTorch network in, CKKS program out, bootstraps placed automatically. | [note](notes/2023-ebel-orion.md) |
| HEIR | Compiler framework from Google and others; targets OpenFHE, Lattigo, TFHE-rs and six hardware accelerators. Reports no performance numbers. | [note](notes/2025-ali-heir.md) |

Benchmarks across libraries: Gouert, Mouris, Tsoutsos 2023. **[abstract]**

### Layer 7. Hardware

In software, FHE is "4 to 5 orders of magnitude slower" than plain computing (F1 abstract, 2021). **[abstract]** The time goes into polynomial arithmetic (about 70% in some workloads) and into moving large keys through memory. **[note](notes/2022-zhang-sok-fhe-accelerators.md)**

Four rungs of hardware, from what you own to what does not exist yet:

1. **CPU vector instructions.** Intel HEXL, up to 7.2x on the core transform. **[abstract]**
2. **GPU.** Available now. The encrypted-transformer records are on GPUs. **[abstract]**
3. **FPGA.** HEAX 2019; FAB 2022. **[abstract]**
4. **Custom chips.** F1, CraterLake, BTS, ARK and SHARP are chip designs. F1's abstract says its results come from simulation and synthesis **[abstract]**; we have not confirmed that any of the others was fabricated. In February 2026 Intel showed Heracles, a fabricated prototype, up to 5,000x a server CPU, with no stated commercial plans. **[secondary]**

How to read a speed claim: check whether it is measured on hardware that exists, and whether it is "amortised" over a batch. **[ours]**

### Layer 8. Standards

- 2018: the community standard from HomomorphicEncryption.org, with schemes and parameter tables. **[abstract]**
- 2024: updated parameter guidance (Bossuat et al.). **[abstract]**
- 2026: ISO/IEC 28033, the first formal international standard, in four parts (general; exact arithmetic; approximate arithmetic; look-up table evaluation), in publication through the year. **[record]**
- January 2026: NIST's call for threshold schemes names FHE as in scope. **[secondary]**
- 2024: FHETCH, an industry consortium for a common hardware interface. **[secondary]**

### Layer 9. Applications outside machine learning

These are where homomorphic encryption is deployed at scale, and they are simpler than neural networks: looking something up privately (PIR: SealPIR 2018, Spiral 2022, SimplePIR 2023) and finding common items (PSI: Chen, Laine, Rindal 2017). **[abstract]** Apple states that Live Caller ID Lookup in iOS 18 uses BFV so the server never learns the phone number. **[secondary]**

### Layers 10 to 14. HE with the other privacy technologies

The technologies are not rivals. Each covers a gap the others leave.

```mermaid
flowchart LR
    HE((Homomorphic<br/>encryption))
    MPC[MPC] ---|"HE makes MPC's preparation cheap (SPDZ).<br/>MPC does the steps HE finds hard (Gazelle)"| HE
    ZK[Zero-knowledge] ---|"proves the Host computed correctly<br/>(verifiable FHE)"| HE
    TEE[Trusted hardware] ---|"enclave guards the weights,<br/>encryption guards the query (CHEX-MIX)"| HE
    DP[Differential privacy] ---|"noise makes decrypted results safe to share;<br/>noise hides patterns encryption cannot (Wally)"| HE
    FL[Federated learning] ---|"server adds encrypted updates<br/>and never sees one user's"| HE
```

| Pairing | What each side contributes | Start with | Grounding |
| --- | --- | --- | --- |
| **HE + MPC** | Two directions. HE is used to prepare MPC cheaply (SPDZ 2011). And MPC handles the non-linear steps while HE handles the linear ones: the "hybrid" line from Gazelle 2018 through Delphi, CrypTFlow2, Cheetah, to Iron, BOLT and BumbleBee for transformers. Threshold HE is itself a form of MPC. | The 2026 USENIX SoK | [note](notes/2026-chen-sok-private-transformer-inference.md); the rest abstract |
| **HE + ZK** | FHE hides data but proves nothing. Proofs add "the Host really ran this". A whole TFHE bootstrap can be proved, in under 20 minutes on a large machine (Thibault and Walter 2024). | Viand, Knabenhans, Hithnawi 2023 | [note](notes/2023-viand-verifiable-fhe.md); abstract |
| **HE + TEE** | The enclave is fast but must be trusted; encryption is slow but need not be. CHEX-MIX puts the client's data under encryption and the model in the enclave. | Natarajan et al. 2021 | abstract |
| **HE + DP** | DP noise repairs CKKS's sharing problem (Li et al. 2022). DP hides access patterns that encryption alone does not (Wally). DP protects the trained model's outputs where FHE protects the training data in use (Zhou et al. 2026). | Li et al. 2022 | abstract; [note](notes/2024-asi-wally.md); [note](notes/2026-zhou-fhe-training-convergence.md) |
| **HE + FL** | Shared gradients leak the training data (Zhu, Liu, Han 2019). Encrypting them so the server only adds ciphertexts fixes that (Phong et al. 2017). Multiparty HE goes further and keeps the model itself encrypted (POSEIDON). | Sav et al. 2020 | [note](notes/2020-sav-poseidon.md); abstract |

### Layer 15. Private inference

Three strategies, in the order they appeared.

1. **HE-only on a reshaped model.** CryptoNets 2016 replaced activations with squaring. **[note](notes/2016-giladbachrach-cryptonets.md)** Deeper networks needed batch normalisation and fitted polynomials (Chabanne et al. 2017; CryptoDL 2017 **[abstract]**). With CKKS bootstrapping, a standard ResNet-20 ran unchanged in 2021, at about 3 hours per image and 98.43% agreement with the unencrypted model (Lee et al. 2021 **[abstract]**).
2. **Hybrid HE plus MPC.** Faster, but both parties stay online. Gazelle to BumbleBee, above.
3. **HE-only transformers.** THE-X 2022, NEXUS 2025, Powerformer 2024, THOR 2025, MOAI 2026, and in 2026 Euston (IEEE S&P), Zephyr, ATLAS and Xiao et al. **[note]** for the first, second and fifth; **[abstract]** for the rest. Generative models are being attempted: GPT-2 (De Castro et al. 2025), and an 8-billion-parameter model with only part of the input encrypted (Park et al. 2026 **[note](notes/2026-park-llama3-fhe.md)**).

The other axis is the scheme. TFHE-based inference uses small whole numbers and a table lookup per activation (FHE-DiNN 2018 **[abstract]**; Stoian et al. 2023 **[note](notes/2023-stoian-tfhe-dnn.md)**).

Comparing an encrypted number with zero, the heart of ReLU and of softmax's maximum, has its own literature: Cheon, Kim, Kim 2020; Lee et al. 2020. **[abstract]**

Maps: Mann et al. 2023 for networks in general **[abstract]**; the two 2026 SoKs for transformers **[note](notes/2026-chen-sok-private-transformer-inference.md)**, **[abstract]**.

### Layer 16. Private training

Harder than inference, because training multiplies far more often and goes round many times.

- **It began with simple models.** Graepel, Lauter, Naehrig 2012 restricted themselves to learners that are low-degree polynomials. Logistic regression followed in 2018: six minutes for 1,579 samples (Kim et al.), 17 hours for 422,108 samples (Han et al.). **[abstract]**
- **Neural networks** by switching schemes (Glyph 2019), or by training only the last layer on top of a public model (HETAL 2023). **[abstract]**
- **Several data owners** under a shared key: SPINDLE and POSEIDON, 2020. **[note](notes/2020-sav-poseidon.md)**
- **Transformers and language models, 2025 to 2026**: Rho et al. (ICLR 2025) **[note](notes/2025-rho-encryption-friendly-llm.md)**; LoRA fine-tuning under encryption (Frery et al. 2025; FLoRA 2026); Felid 2026, a 2-layer BERT-style model fine-tuned at batch 16 in 650 seconds. **[abstract]**
- **Theory**, 2026: the first proof that training still converges with polynomial stand-ins, for convex problems only. **[note](notes/2026-zhou-fhe-training-convergence.md)**
- **The MPC alternative**: SecureML 2017, ABY3 2018. A 2026 comparison using standard libraries found MPC faster than HE for private fine-tuning (PriFT). **[abstract]**

### Layer 17. The model side

Covered by the [Syllabus](SYLLABUS.md), Parts 3 and 4.

---

## Part 3. What this means for building a privacy-enhanced model

Everything in this part is **[ours]**: advice reasoned from the sources above, to be settled in decision records, not published results.

1. **The scheme-family question is less binary than the Syllabus drew it.** CKKS remains what every HE-only transformer we have read uses. But the 2024 to 2026 work on lookup tables inside CKKS bootstrapping means "CKKS for arithmetic, TFHE for comparisons" may not need two schemes. Worth reading Bae et al. 2024 properly before the scheme decision.
2. **The 99% agreement test has a published precedent.** Lee et al. 2021 report agreement, not just accuracy: 98.43% for ResNet-20. That is the right kind of number, and it is below our bar, on a different kind of model. It makes the Syllabus's warning about the 99% test firmer.
3. **Whoever decrypts must not pass raw results on.** The IND-CPA-D line of work applies to our design the moment a Querier shows a Decision to anyone who can also submit queries. In Phase 1 the Querier keeps the Decision, so this is safe by construction; in Phase 5 (pay per query, many Queriers) it becomes a design constraint.
4. **A Private Model is a circuit-privacy problem.** Hiding the weights from the Querier is not automatic even when the weights are encrypted. Phase 3 should start from Bourse et al. 2016 and the multi-key work.
5. **The Full Private Lifecycle exists in the literature only with everyone online.** POSEIDON hides data, model and queries, but its parties cooperate at every bootstrap. The North Star's "publish it anywhere" is the part nobody has shown.
6. **The Marketplace's hardest problem is outside encryption.** Model extraction through answers is out of scope for every system here. Differential privacy on the outputs is the only tool in the map that speaks to it, and it costs accuracy.
7. **Speed claims need translating to our PC.** The records are on data-centre GPUs. A consumer GPU with 8 GB will not hold what an H200 holds. Two-layer models on CPU in minutes is what has been shown at our scale (FHE-BERT-Tiny; Powerformer's 503 seconds for BERT-tiny on one thread).
8. **A compiler may be the right "see it work" tool.** Orion takes a PyTorch model and matches our Phase 1 setting (weights in the clear, input encrypted). Whether it handles attention is unknown to us.

---

## Part 4. What this map does not stand on

- **146 of 190 sources are abstract-only.** The IACR archive does not allow automated reading of its PDFs, so those papers have to be downloaded by hand. As of 2026-12-14, 45 are on file and three have been read from the PDF: CKKS and Li and Micciancio in full, TFHE in part. BGV, BFV, GSW and FHEW are on file but not yet read. [TO-DOWNLOAD.md](TO-DOWNLOAD.md) has the status of each.
- **14 sources are record-only**: Gentry 2009, Regev 2005, Rivest-Adleman-Dertouzos 1978, Paillier 1999, the differential-privacy, zero-knowledge and MPC textbooks, CraterLake, SHARP, Lattigo, Ng and Chow's SoK, FIPS 203 and ISO/IEC 28033. Their one-line descriptions are common knowledge of the field, not something read here.
- **Every note built in this pass is partial.** The reader stops at 100,000 characters, so most notes cover introductions, designs and definitions but not evaluations or conclusions. Each note says where it stopped.
- **Venues.** Where the page read did not state a venue, the index gives the archive number only, even where the venue is well known.
- **"builds_on" links marked `ours` in the graph** are our reading of the lineage from titles and abstracts, not checked against the papers' own related-work sections.
- **Not searched for:** homomorphic encryption for images and vision transformers in depth; decision trees and classical models; private databases; blockchain uses of FHE; side-channel and fault attacks on FHE implementations; the 2025 to 2026 TEE attack papers themselves; company documentation (Zama, CryptoLab, Duality, Apple) beyond the pages cited.
- **Nothing has been run.**

## Explain it back

1. Draw the three scheme families and say what each works on.
2. What does bootstrapping do, and why does everyone try to do less of it?
3. A friend says "FHE means the server can't cheat." Which layer says otherwise, and what would fix it?
4. Name one thing differential privacy protects that encryption does not, and one thing encryption protects that differential privacy does not.
5. Why is POSEIDON not already the North Star?

# Syllabus

The map of the territory, written before any building. It ends in the Capstone, which is Rung 3 of [Phase 1](../docs/phase-1-plan.md).

Written 2026-12-13. This field moves monthly, so every section says what it rests on, and Part 7 lists what has not been read yet.

## How to read this

It is laid out in Lego order. Part 1 shows the finished thing. Parts 2 to 4 are the box of parts. Part 5 is the build instructions (the reading list). Part 6 is the Capstone. Nothing here needs maths.

Every claim carries a tag that says how well it is grounded:

| Tag | Meaning |
| --- | --- |
| **[note]** | There is a paper note in [notes/](notes/), built from the paper's full text. |
| **[abstract]** | Only the paper's abstract page was read. Enough to say what the paper is about, not to rely on its details. |
| **[secondary]** | The claim comes from a survey, blog or news article describing the work, not from the work itself. |
| **[ours]** | Our own reasoning from the sources. Not a published result. To be tested or settled in a decision record. |

One limit applies to everything below. The papers were read through a web reader that returns extracted text, not by opening each PDF. Numbers and section references were taken from that text. Each note records this, and "take apart" in each rung includes checking the numbers we depend on against the PDF.

---

## Part 1. The finished thing

This is what Phase 1 ends with. Published systems already work this way at small scale, so the picture below is drawn from them and not imagined.

```mermaid
sequenceDiagram
    participant Q as Querier (own machine)
    participant H as Honest-but-Curious Host
    Note over Q: Makes a key pair. Keeps the secret key.
    Note over Q: Turns State + Question into numbers
    Q->>H: Encrypted numbers (one message)
    Note over H: Runs the Decision Model on ciphertext.<br/>Weights are in the clear.<br/>Sees only scrambled data.
    H->>Q: Encrypted Decision (one message)
    Note over Q: Decrypts with the secret key.<br/>Reads "yes, 0.93".
```

The closest published finished example is FHE-BERT-Tiny (Rovida and Leporati, 2024): a two-layer transformer answering "is this sentence positive or negative?" on an encrypted sentence, with an Honest-but-Curious Host, one message each way, on a laptop CPU. Its code is public. **[note](notes/2024-rovida-fhe-bert-tiny.md)**

Three things in that paper already tell us what the Capstone will feel like:

1. The Querier does a little model work itself. It turns words into numbers (the embedding step) before encrypting, using a table of about 16 MB. So "which parts run on the Querier's side" is a real design question, as the Phase 1 plan guessed.
2. It takes minutes. Reading the paper's runtime figure, roughly 200 to 600 seconds for 10 to 40 tokens on an Apple M1 Pro. The paper gives no exact timings in its text.
3. It loses accuracy. 83.7% in the clear became 79.0% encrypted on its test task. This matters for our own success test, see [Part 6](#part-6-the-capstone).

---

## Part 2. Families of privacy technology

Six families. They are not rivals; each hides a different thing from a different party.

### The one-table version

| Family | What it hides | From whom | What you must trust | Main cost | Where it sits for us |
| --- | --- | --- | --- | --- | --- |
| **Fully homomorphic encryption (FHE)** | The data being computed on, and the result | Whoever runs the computation | The maths of the encryption, and that the Host follows the steps | Very slow computation; only addition and multiplication are native | **The trunk.** Phases 1 to 4. |
| **Multi-party computation (MPC)** | Each party's input, from the other parties | The other parties in the computation | That the parties do not secretly team up (in most protocols), and a good network between them | Many rounds of messages, large data transfer | An alternative to FHE we are not taking first. Reappears in Phase 3 for shared keys. |
| **Zero-knowledge proofs (ZK)** | Whatever the prover wants kept secret (for example, the weights) while proving the computation was done correctly | The verifier | The maths of the proof system | Producing a proof is expensive | Side branch "Verifiable computation". Removes "honest" from Honest-but-Curious. |
| **Trusted hardware (TEE)** | Data while in use, inside a sealed area of a chip | The operating system, the cloud operator, other software | The chip maker, and that nobody has physical access to the machine | Close to normal speed. The cost is the trust. | Not on our path. Worth knowing as the fast competitor. |
| **Differential privacy (DP)** | Whether any one person's record was in the training data | Anyone who sees the model or its answers | That the noise was added correctly | Accuracy | Phase 4 and 5. A defence for what leaks through *answers*. |
| **Federated learning (FL)** | The raw training data, which stays on each owner's device | The central trainer | Little on its own; shared updates can still leak | Coordination; weaker guarantee | Phase 4 neighbour. Usually combined with the others. |

Sources for the table, row by row:

- **FHE.** The Querier encrypts, the Host computes on ciphertext and returns an encrypted result; one round of communication, heavy computation; non-linear functions need polynomial approximations or lookup tables. (Zeng et al. 2025, §1 and §2.3.2 **[secondary]**; Oualha 2025, §5.2.5 **[secondary]**.) First construction: Gentry, STOC 2009 **[cited, not read]**.
- **MPC.** Parties jointly compute each layer on secret-shared values; interactive, round by round; the Host learns nothing of the input and the Querier nothing of the weights beyond the result; the common assumption is semi-honest parties, and three-party protocols assume an honest majority. (Zeng et al. 2025, §1, §2.2, §2.3 **[secondary]**.) Cost example from the same survey: one MPC protocol needed 370 GB of communication for a single large image model. Deployment guidance from the 2026 USENIX Security SoK: MPC suits fast, high-bandwidth networks; HE suits slow or low-bandwidth ones; "no single approach dominates" (§10). **[note](notes/2026-chen-sok-private-transformer-inference.md)**
- **ZK.** The service provider proves to the client that a prediction really is the output of the committed model, while the model's parameters stay hidden; proving cost is the main bottleneck. (Peng et al., survey, arXiv:2502.18535v2, §I-B and §III-A **[secondary]**.)
- **TEE.** Hardware isolation protects data in use from the operating system, hypervisor and cloud provider; vulnerable to side channels (Oualha 2025, §5.2.6 **[secondary]**). The standard deep description is Costan and Devadas, "Intel SGX Explained" **[abstract]**. In late 2025 the attacks "Battering RAM", "Wiretap" and "TEE.fail" extracted secrets from current Intel, AMD and Nvidia enclaves using a small device attached to the memory, which needs physical access (Schneier's summary, November 2025 **[secondary]**; the papers themselves have not been read).
- **DP.** Calibrated noise makes any one person's presence barely change the output; lower privacy budget means more privacy and less accuracy; mainly used in training (Oualha 2025, §5.2.2 **[secondary]**). The training recipe everyone uses is Abadi et al. 2016 **[abstract]**. Textbook: Dwork and Roth 2014 **[cited, not read]**.
- **FL.** Data stays on each device and only model updates are combined (McMahan et al. 2017 **[abstract]**); a malicious server may still extract information from the updates, so FL is usually combined with DP or encryption (Oualha 2025, §5.3.1 **[secondary]**). Field overview: Kairouz et al. 2021 **[abstract]**.

### The same thing as a picture

A model has a life: data, training, the finished model, a query, an answer. Each family guards a different stretch of it.

```mermaid
flowchart LR
    D[Training data] --> T[Training] --> M[Finished model<br/>the weights] --> I[Query<br/>State + Question] --> A[Decision]

    FL[Federated learning] -. keeps raw data at home .-> D
    DP[Differential privacy] -. hides who was in the data .-> T
    DP -. limits what answers reveal .-> A
    FHE[FHE] -. hides data from whoever computes .-> I
    FHE -. Phase 4 .-> T
    FHE -. Phase 3 .-> M
    MPC[MPC] -. splits secrets between parties .-> I
    MPC -.-> T
    ZK[ZK proofs] -. proves the right model ran .-> A
    TEE[Trusted hardware] -. sealed box around any stage .-> T
    TEE -.-> I
```

### Two lessons from the map

**Hiding the computation is not hiding what the answers reveal.** FHE, MPC and TEEs protect data *during* computation. None of them stops a paying Querier learning the model from its answers. That is Model Extraction: Tramèr et al. (2016) copied models served behind pay-per-query interfaces using only queries **[abstract]**, and Carlini et al. (2024) recovered a layer of production language models for under $20 **[abstract]**. This is the North Star's hardest corner, and it belongs to Phase 5.

**They combine.** FL adds DP or encryption (above). The mainstream of private transformer inference from 2022 to 2024 was a hybrid: FHE for the linear parts, MPC for the non-linear parts. The 2026 USENIX Security SoK sorts the whole field into HE-only, MPC, and hybrid (§3). **[note](notes/2026-chen-sok-private-transformer-inference.md)**

### Why FHE is the trunk for us

**[ours]** Our settled setting is one Querier, one Host, the Host Honest-but-Curious, and a Querier who should be able to send a query and go away. FHE-only inference matches that: the SoK describes it as single-server, non-interactive, with no assumption that parties do not collude, and the client "can go offline" (§4.2). MPC needs the Querier online and exchanging messages throughout. This is the reasoning to be recorded in the first decision record, not a decision yet.

---

## Part 3. Families of model, and why encryption likes some and not others

### The one rule that explains everything

Under FHE, the Host can do two things to encrypted numbers: **add** them and **multiply** them. Everything else has to be built from those two or avoided.

| Operation | Under encryption | Why it matters |
| --- | --- | --- |
| Add two encrypted numbers | Cheap | |
| Multiply encrypted by a known number (a weight in the clear) | Cheap | This is why Phase 1 keeps the weights in the clear. |
| Multiply encrypted by encrypted | Expensive, and each one uses up some of a limited budget | "Noise growth is particularly strong in multiplication" (CryptoNets §5). |
| Compare, take a maximum, "if" | Not available directly | Must be approximated or done another way. |
| Divide, square root, exponential | Not available directly | Same. These are exactly what transformers use. |
| Refresh the budget ("bootstrapping") | Possible but the slowest step of all | 62% of the Host's time in NEXUS (§VI.D); 50 to 90% in another system (SoK §4.1). |

The "limited budget" is what Rung 1 is about: watching it run out, and learning what resets it.

There are two styles of FHE scheme, and the choice between them is the first open decision:

- **Approximate arithmetic (CKKS).** Encrypts lists of real numbers and gives slightly inexact answers, like a calculator that rounds. Introduced by Cheon, Kim, Kim and Song, 2017. **[abstract → note](notes/2017-cheon-ckks.md)** Every non-interactive encrypted transformer in the 2026 SoK's HE-only list that we have read uses it.
- **Exact arithmetic on small whole numbers, with table lookups (TFHE).** Each refresh can also apply any lookup table, which gives comparisons and "if" for free, but numbers must be squeezed into a few bits. Introduced by Chillotti et al.; the journal version reports a 13 ms refresh for a single bit. **[abstract → note](notes/2018-chillotti-tfhe.md)** Applied to neural networks by Stoian et al. 2023. **[note](notes/2023-stoian-tfhe-dnn.md)**

### Model families against that rule

| Family | What it is, in a sentence | Awkward operations | Encryption-friendliness | Evidence |
| --- | --- | --- | --- | --- |
| **One-layer model** (logistic regression) | Multiply each input by a weight, add up, squash to a probability | Only the final squash, which the Querier can do after decrypting | Friendliest. This is Rung 2. | TenSEAL ships a tutorial doing exactly this **[secondary]**; the "skip the last squash" trick is in CryptoNets §4.2 **[note](notes/2016-giladbachrach-cryptonets.md)** |
| **Small neural network** | Several such layers with a simple bend between them | The bend (activation) | Friendly if the bend is replaced by "square it" | CryptoNets: 99% on handwritten digits, 250 s per batch of 4,096 **[note](notes/2016-giladbachrach-cryptonets.md)**. TenSEAL: under 1.5 s for one image on 8 CPU cores **[note](notes/2021-benaissa-tenseal.md)** |
| **Transformer encoder** (BERT-style) | Every word looks at every other word, several times over; one pass in, one answer out | Softmax (needs exponential and division), GELU, layer normalisation (needs division and square root) | Hard but done. Each awkward piece has published replacements. | See next table |
| **Generative model** (GPT-style) | A transformer that produces one word at a time, feeding each back in | All of the above, repeated once per word produced | Hardest. | NEXUS measured a large generative model only for a single output word (Table IV caption) **[note](notes/2025-zhang-nexus.md)** |
| **Decision Model** (ours) | State + Question in, typed Decision out, one pass | Same as a transformer encoder, once | As hard as an encoder, and no harder | **[ours]**, see Part 4 |

That last row is the project's core bet, and the map supports it: **a single pass is the natural fit for encryption, because cost is paid per pass.** A Decision Model pays once. A generative model pays per word.

### How the awkward transformer pieces get replaced

The original transformer defines the pieces (Vaswani et al. 2017, §3). **[note](notes/2017-vaswani-attention.md)** Published replacements:

| Piece | THE-X (2022) | FHE-BERT-Tiny (2024) | NEXUS (2025) | Rho et al. (2025) |
| --- | --- | --- | --- | --- |
| Softmax | Small learned network; needs the Querier's help mid-computation | Short series for the exponential, polynomial for the division | Polynomial exponential, iterative division | Removed: attention is replaced by a "Gaussian kernel" with no division |
| GELU | Swapped for ReLU; needs the Querier's help | Polynomial | Piecewise polynomial | (not extracted) |
| Layer normalisation | Replaced by a learned scale and shift | Statistics worked out in advance from training data | Iterative inverse square root | (not extracted) |
| Retraining needed? | Yes | No, but statistics come from training data | No | Yes (it is a new architecture) |
| Notes | [note](notes/2022-chen-thex.md) | [note](notes/2024-rovida-fhe-bert-tiny.md) | [note](notes/2025-zhang-nexus.md) | [note](notes/2025-rho-encryption-friendly-llm.md) |

Two strategies are visible. One keeps the model and approximates the pieces (NEXUS, FHE-BERT-Tiny). The other **changes the model so the pieces are friendly to begin with** (THE-X, Rho et al.). Because we are building our own model, the second is open to us. The SoK counts 21 of 58 frameworks as needing additional training (Kei and Chow 2026, abstract **[abstract]**).

### Where the state of the art is

All figures are the papers' own claims, for one sentence of 128 tokens through BERT-base (12 layers) unless stated. Hardware differs, so the rows are not directly comparable.

| System | Year, venue | Time | Hardware | Source |
| --- | --- | --- | --- | --- |
| NEXUS | NDSS 2025 | 857 s | CPU, 32 threads | Table IV **[note](notes/2025-zhang-nexus.md)** |
| NEXUS | NDSS 2025 | 37 s (amortised over a batch) | four A100 GPUs | Table IV |
| THOR | CCS 2025 | about 10 minutes | one GPU | abstract **[abstract]** |
| MOAI | arXiv:2611.13641 | 2.36 minutes (amortised over 256 inputs) | one H200 GPU | abstract **[note](notes/2026-zhang-moai.md)** |
| MOAI | | 9.6 minutes | 56-core CPU | |
| Xiao et al. | ePrint 2026/1255 | 349.5 s, against 662.3 s for prior best | not in abstract | abstract **[abstract]** |
| FHE-BERT-Tiny (2 layers, not 12) | IWSPA 2024 | roughly 200 to 600 s for 10 to 40 tokens | laptop CPU | Figure 16 **[note](notes/2024-rovida-fhe-bert-tiny.md)** |

**[ours]** Reading this against our hardware (8 cores, 8 GB of graphics memory): the 12-layer results come from data-centre GPUs and 32 to 56 core machines. The two-layer scale is what has been shown on a laptop. That is the scale the Capstone should aim at.

---

## Part 4. Single-pass decision models

### What is known about Jev

Jev is the inspiration and only that: it is proprietary and reachable only through an API. There is **no paper**. Everything public comes from the maker's announcement and commentary on it. **[note](notes/2026-typesafe-jev.md)**

| Known (from TypeSafe's own post, 2026-09-15) | Not disclosed |
| --- | --- |
| Input: unstructured State as text, plus typed Questions | Whether it is a transformer, encoder, or something else |
| Output: typed values with probabilities, fixed in advance; no free text | Size, layers, context length |
| All answers produced in one pass, not word by word ("parallel sampler") | Training data |
| Trained with something called "Reinforcement Learning for Calibrated Decisions" | How that training works |
| Response in 70 to 500 ms | Independent benchmarks |

The post itself says only that TypeSafe built "a new model architecture, parallel sampler for maximum efficiency, and training method".

One preprint goes further. Roitman's "Hitchhiker's Guide to System 1 Models" (arXiv:2610.33775, October 2026) describes Jev as a shared bidirectional encoder, a head selector, and three heads, one per Question type (§6.1). **[note](notes/2026-roitman-system1-guide.md)** Treat this with care: it is a single-author preprint, not peer reviewed, and TypeSafe has not confirmed it. Commentary elsewhere says the base model is unconfirmed (DigitalOcean article **[secondary]**).

A wording note: commentators name Jev's question types Choice, Score and "Noul" (yes/no). Our glossary says **Question** and **Decision**, and a yes/no Question is what Phase 1 uses.

### The published lineage we can actually build on

"One pass in, typed answer out" is older than Jev. Roitman's guide defines the family by exactly two traits: the output is a bounded, structured decision, and computation is not word-by-word (§2.4). Open, published members:

```mermaid
flowchart TD
    T[Transformer<br/>Vaswani 2017] --> B[BERT 2018<br/>encoder: reads everything at once,<br/>one extra layer gives an answer]
    B --> Z[Zero-shot by entailment<br/>Yin 2019<br/>the label becomes part of the input]
    B --> G[GLiNER 2023<br/>label types as input,<br/>all answers in parallel]
    Z --> C[GLiClass 2025<br/>text + many labels in,<br/>a score per label out, one pass]
    G --> C
    K[Calibration<br/>Guo 2017<br/>making 0.9 mean 90%] --> S
    C --> S[System 1 models<br/>Roitman 2026 survey;<br/>Jev 2026, closed]
    S --> P[Our Decision Model<br/>Capstone]
```

- **BERT** (Devlin et al. 2018). A transformer that reads the whole text in both directions; add one output layer and it answers a fixed question. This is the shape of Rung 3's model. **[abstract]**
- **The question as an input.** Yin, Hay and Roth (2019) recast classification as "does this text entail this label?", which lets one model answer questions it was not trained on. **[abstract]** This is the published root of "the Question is an input too".
- **GLiNER** (Zaratiana et al. 2023). A small bidirectional encoder that takes the things to look for as input and answers for all of them in parallel instead of generating words. **[abstract]**
- **GLiClass** (Stepanov et al. 2025). The closest open model to Jev's interface: text and a list of candidate labels go through one encoder together, and a score per label comes out in a single pass. Its smallest version has 32.7 million parameters. The authors note its probabilities are unevenly calibrated across datasets. **[note](notes/2025-stepanov-gliclass.md)**
- **Calibration** (Guo et al. 2017). Modern networks are over-confident; a one-number fix called temperature scaling repairs most of it. **[abstract]** A Decision carries a probability, so this is what makes that probability honest.

### What this means for the Capstone

**[ours]** Three observations, none of them published results:

1. In the GLiClass design, the Question and the State are joined and fed in together. If the Querier encrypts that joined input, the Question is encrypted "for free". That is the simplest route to the Capstone's requirement that the Question itself be hidden.
2. Temperature scaling divides by a fixed number chosen in advance. A fixed number is in the clear, so this looks cheap under encryption, or can be done by the Querier after decrypting. Untested.
3. We found no published work that runs a typed-Question Decision Model under FHE. We did not search for that exhaustively, so this is "not found yet", not "does not exist". If it holds, it is where a blog post or paper might live.

---

## Part 5. The reading list, in rung order

Each rung follows the Lego order from the [Phase 1 plan](../docs/phase-1-plan.md): **see it work**, **take it apart**, **rebuild**. Items marked ★ have a note.

The "see it work" items name specific libraries because those are what the sources use. Choosing the library is still an open decision (see Part 6).

### Before Rung 1: the whole thing at once

The Phase 1 plan says the first hands-on step is a full encrypted yes/no decision on the local PC, before understanding any of it.

| # | Read or run | Why |
| --- | --- | --- |
| 0.1 | ★ Run [FHE-BERT-Tiny](https://github.com/narger-ef/FHE-BERT-Tiny) on one sentence | The Capstone in miniature, someone else's. C++ with a Python tokeniser; Linux or macOS. |
| 0.2 | Part 1 and Part 2 of this syllabus | The picture, then the map. |

### Rung 1: encryption itself

Goal: explain why noise grows and what resets it.

| # | Order | Read or run | Why |
| --- | --- | --- | --- |
| 1.1 | See it work | TenSEAL "Getting Started" and "Tutorial 2: Working with Approximate Numbers" ([repository](https://github.com/OpenMined/TenSEAL)) | Encrypt numbers, add, multiply, decrypt, in Python. |
| 1.2 | Take apart | Ronny Ko, "The Beginner's Textbook for Fully Homomorphic Encryption", [arXiv:2503.05136](https://arxiv.org/abs/2503.05136) **[abstract]** | A from-the-ground-up text, revised many times through 2025. Dip in, do not read cover to cover. |
| 1.3 | Take apart | ★ Cheon, Kim, Kim, Song, "Homomorphic Encryption for Arithmetic of Approximate Numbers" (CKKS), 2017 | The scheme behind every encrypted transformer in Part 3. Source of "rescaling". |
| 1.4 | Take apart | ★ Chillotti et al., "TFHE: Fast Fully Homomorphic Encryption over the Torus", 2018 | The other style. Source of fast "bootstrapping", the thing that resets noise. |
| 1.5 | Safety | ★ Li and Micciancio, "On the Security of Homomorphic Encryption on Approximate Numbers", 2021 | If decrypted CKKS results are shown to others, the secret key can be recovered. Shapes what a Querier may do with a Decision. |
| 1.6 | History | Gentry, "Fully Homomorphic Encryption Using Ideal Lattices", STOC 2009, [doi:10.1145/1536414.1536440](https://doi.org/10.1145/1536414.1536440) **[cited, not read]** | Where it started. Optional. |

### Rung 2: one-layer encrypted Decision

Goal: one fixed Question ("is this message spam?"), success tests pass.

| # | Order | Read or run | Why |
| --- | --- | --- | --- |
| 2.1 | See it work | TenSEAL "Tutorial 1: Training and Evaluation of Logistic Regression on Encrypted Data" | The one-layer model, encrypted, in a notebook. |
| 2.2 | Take apart | ★ Gilad-Bachrach et al., "CryptoNets", ICML 2016 | The founding paper. Shortest route to *why* models must be reshaped for encryption. |
| 2.3 | Take apart | ★ Benaissa et al., "TenSEAL", 2021 | What the library from 2.1 actually does, and its limits. |
| 2.4 | Contrast | ★ Stoian et al., "Deep Neural Networks for Encrypted Inference with TFHE", 2023 | The same job in the other style of scheme: exact, small whole numbers, much slower per layer. |
| 2.5 | Contrast | Chillotti, Joye, Paillier, "Programmable Bootstrapping Enables Efficient Homomorphic Inference of Deep Neural Networks", [ePrint 2021/091](https://eprint.iacr.org/2021/091) **[abstract]** | The idea underneath 2.4. |

### Rung 3: the Capstone

Goal: a tiny transformer, Question encrypted too, success tests pass.

| # | Order | Read or run | Why |
| --- | --- | --- | --- |
| 3.1 | See it work | ★ FHE-BERT-Tiny again, now reading the code | Take apart the thing run at 0.1. |
| 3.2 | Take apart | ★ Vaswani et al., "Attention Is All You Need", 2017 | What a transformer is. Four equations define it. |
| 3.3 | Take apart | Devlin et al., "BERT", [arXiv:1810.04805](https://arxiv.org/abs/1810.04805) **[abstract]** | The encoder-only, one-pass form. |
| 3.4 | Take apart | ★ Rovida and Leporati, "Transformer-based Language Models and Homomorphic Encryption: An Intersection with BERT-tiny", 2024 | The paper behind 3.1. Our nearest neighbour. |
| 3.5 | Take apart | ★ Stepanov et al., "GLiClass", 2025 | How to make the Question an input. |
| 3.6 | Go deeper | ★ Chen et al., "THE-X", 2022 | The first attempt. Shows the "change the model" strategy, and why needing the Querier mid-computation is a weakness. |
| 3.7 | Go deeper | ★ Zhang et al., "Secure Transformer Inference Made Non-interactive" (NEXUS), NDSS 2025 | The "keep the model, approximate the pieces" strategy done fully. |
| 3.8 | Go deeper | ★ Rho et al., "Encryption-Friendly LLM Architecture", ICLR 2025 | Designing the model for encryption. Co-authored by one of CKKS's inventors. |
| 3.9 | Frontier | ★ Zhang et al., "MOAI", 2026 | Where speed stands now. |
| 3.10 | The map | ★ Chen et al., "SoK: Private Transformer-Based Model Inference", USENIX Security 2026 | Read last. By now every name in it will be familiar. |
| 3.11 | Decision side | ★ Roitman, "The Hitchhiker's Guide to System 1 Models", 2026; ★ the Jev announcement; Guo et al., "On Calibration of Modern Neural Networks", [arXiv:1706.04599](https://arxiv.org/abs/1706.04599) **[abstract]** | What a Decision Model is, and how its probability is made honest. |

### Kept for later phases

| Phase or branch | Starting point | Tag |
| --- | --- | --- |
| 3, Private Model | NEXUS argues the weights stay hidden from the Querier (App. D.1) | [note](notes/2025-zhang-nexus.md) |
| 4, Private Training | Rho et al. fine-tune on encrypted data; Abadi et al., "Deep Learning with Differential Privacy", [arXiv:1607.00133](https://arxiv.org/abs/1607.00133); McMahan et al., [arXiv:1602.05629](https://arxiv.org/abs/1602.05629); Kairouz et al., [arXiv:1912.04977](https://arxiv.org/abs/1912.04977) | note / abstract |
| 5, Marketplace | Tramèr et al., "Stealing Machine Learning Models via Prediction APIs", [arXiv:1609.02943](https://arxiv.org/abs/1609.02943); Carlini et al., "Stealing Part of a Production Language Model", [arXiv:2403.06634](https://arxiv.org/abs/2403.06634) | abstract |
| Verifiable computation | Peng et al., "A Survey of Zero-Knowledge Proof Based Verifiable Machine Learning", [arXiv:2502.18535](https://arxiv.org/abs/2502.18535) | secondary |
| MPC, for contrast | Evans, Kolesnikov, Rosulek, "A Pragmatic Introduction to Secure Multi-Party Computation", [securecomputation.org](https://securecomputation.org/) | cited, not read |
| Trusted hardware, for contrast | Costan and Devadas, "Intel SGX Explained", [ePrint 2016/086](https://eprint.iacr.org/2016/086) | abstract |
| Whole-field surveys | Oualha, "SoK: Privacy-Enhancing Technologies in Artificial Intelligence", [arXiv:2506.14576](https://arxiv.org/abs/2506.14576); Zeng et al., [arXiv:2507.14519](https://arxiv.org/abs/2507.14519); Kei and Chow, "SoK: Private Transformer Inference Across Systems, Models, and Cryptography", [ePrint 2026/2005](https://eprint.iacr.org/2026/2005) | secondary / abstract |

---

## Part 6. The Capstone

**A small Decision Model of our own. The Querier encrypts a State and a yes/no Question. An Honest-but-Curious Host runs the model on the ciphertext with weights in the clear. Only the Querier can read the Decision.**

```mermaid
flowchart LR
    subgraph Querier
        S[State + Question] --> E[Turn into numbers]
        E --> ENC[Encrypt]
        DEC[Decrypt] --> D[Decision<br/>yes, 0.93]
    end
    subgraph Host
        L1[Layer 1<br/>attention + feed-forward] --> L2[Layer 2] --> HD[Decision head]
    end
    ENC -- ciphertext --> L1
    HD -- ciphertext --> DEC
```

### What the published work says about our three success tests

| Success test | What the evidence says | Tag |
| --- | --- | --- |
| Agrees with the plaintext model at least 99% of the time | **At risk.** The nearest published system lost 4.7 points of accuracy when encrypted (83.7% to 79.0%), and its authors trace most of that to one approximated division. It did not report agreement, which is a different measure from accuracy. Larger systems lose much less: NEXUS loses about 0.2 to 0.4 points on BERT-base, MOAI about 0.1 to 0.2. | notes; the judgement is **[ours]** |
| Minutes, not hours, on the local PC | **Plausible at two layers.** Roughly 200 to 600 s on a laptop CPU for short inputs. | [note](notes/2024-rovida-fhe-bert-tiny.md) |
| Hector can draw it and explain each box | This syllabus is the first draft of that drawing. | |

The first row is the most useful thing the survey turned up. The 99% bar is harder than what the closest published example achieved. Because we design our own model, we can choose friendlier pieces (Part 3), which is a reason for optimism but not evidence. It should be discussed when Rung 3 is grilled.

### Open decisions this syllabus feeds

These are the "not yet decided" items in the Phase 1 plan. The syllabus supplies evidence, not answers. Each will be a decision record.

| Decision | Evidence gathered so far |
| --- | --- |
| Which family of scheme | The encrypted transformers we read all use CKKS. TFHE gives exact answers and free comparisons but its network results are small and slow (Stoian et al., Table: 31 s to 85 minutes for digit recognition). CKKS has a known trap when results are shared (Li and Micciancio). |
| Which library for "see it work" | TenSEAL: Python, has the Rung 1 and Rung 2 tutorials, wraps Microsoft SEAL; its paper describes a levelled scheme with a fixed number of multiplications and never mentions bootstrapping, so by the paper it cannot run a deep circuit; its README flags parts of its build as unmaintained. OpenFHE: what FHE-BERT-Tiny is built on, with bootstrapping; C++. Concrete ML: the TFHE route; its documentation was not successfully read for this syllabus. |
| Capstone architecture and the Querier/Host split | FHE-BERT-Tiny puts tokenising and embedding on the Querier's side. GLiClass shows how to feed the Question in with the State. Rho et al. show attention without division. |
| Dataset for Rungs 2 and 3 | Not researched. The Phase 1 plan's example is spam; the [SMS Spam Collection](https://archive.ics.uci.edu/dataset/228/) at UCI is a public candidate, details unverified. FHE-BERT-Tiny used SST-2 (sentence sentiment). |

---

## Part 7. What this syllabus does not yet stand on

Said plainly, as the working agreement asks.

- **Read only as abstracts:** CKKS, TFHE, Li and Micciancio, BERT, GLiNER, Yin et al., Guo et al., THOR, Xiao et al., Kei and Chow's SoK, and the DP, FL, TEE and extraction papers. The IACR archive does not allow automated reading of its PDFs, which is why the two foundational scheme papers are among them. Reading CKKS and TFHE properly is the first job of Rung 1.
- **Partly read:** Rho et al. (the reader cut off before its accuracy tables), Roitman's guide (cut off in §6.1.3, before its description of Jev's training and its list of open implementations), the USENIX SoK (results tables not extracted), MOAI (publication date not confirmed).
- **Not read at all:** Gentry 2009, Dwork and Roth, Evans et al., the TEE attack papers, Powerformer, BOLT, BumbleBee, Iron, and the Concrete ML documentation.
- **Not searched for:** private training in depth (Phase 4), multi-key and threshold schemes (Phase 3), image models under encryption (Phase 2), datasets.
- **No equation has been checked against a PDF.** Where a note quotes an equation, it came from the web reader's extraction of the paper's HTML version.
- **Nothing has been run.** Every "Checked ourselves" section in the notes is empty.

## How this was surveyed

The roadmap says the Syllabus doubles as a first lesson in surveying a field. The method, so it can be repeated:

1. **Start from the newest "SoK" or survey.** SoK means "systematisation of knowledge": a paper whose job is to map a field. Two for private transformers appeared in 2026 alone. They give the vocabulary and the names.
2. **Follow names backwards** to the paper that first did each thing (CryptoNets for encrypted networks, THE-X for encrypted transformers), and **forwards** to whoever most recently beat it (MOAI, Xiao et al.).
3. **Find the nearest neighbour** to what we want to build, not the most famous paper. For us that is a workshop paper with public code, not a headline result.
4. **Separate claimed from checked.** A paper's abstract is its sales pitch. Twice in this survey the abstract and the body disagreed on a number (NEXUS's bandwidth ratio; THE-X's average loss). The notes record both.
5. **Write down what was not read.** Part 7 is as much a part of the survey as Part 2.

## Explain it back

The charter says explaining it back is how Hector finds out whether it stuck. Before Rung 1:

1. Without looking, name the party that holds the secret key, and say what the Host sees.
2. Why does Phase 1 keep the weights in the clear? Which row of the table in Part 3 is the reason?
3. A friend says "just run it in a secure chip, it's a thousand times faster." What are they trusting that we are not?
4. Why is a Decision Model a better fit for encryption than a chatbot?
5. Which of our three success tests is most at risk, and what in the published work says so?

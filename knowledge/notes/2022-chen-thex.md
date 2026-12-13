# THE-X: Privacy-Preserving Transformer Inference with Homomorphic Encryption

- **Authors, year, venue:** Tianyu Chen, Hangbo Bao, Shaohan Huang, Li Dong, Binxing Jiao, Daxin Jiang, Haoyi Zhou, Jianxin Li, Furu Wei. Findings of ACL 2022 (venue from the ACL Anthology listing).
- **Link:** https://arxiv.org/abs/2206.00216
- **Version and date read:** arXiv 2206.00216, full text via ar5iv. Read 2026-12-13 through a web reader that returns extracted text, not by opening the PDF. Numbers and section references come from that extraction and should be checked against the PDF when the rung that depends on them is worked.
- **Relevant to:** Rung 3.

## In one paragraph

The first attempt to run a transformer on encrypted text. It changes the model so that its awkward pieces become additions and multiplications, then retrains it. Two pieces could not be fully converted, so for those the Host sends an encrypted intermediate value back to the Querier, who decrypts, does the step, re-encrypts and returns it.

## Claims

- Average accuracy drop of 1.48% across GLUE tasks on BERT-tiny. *Measured, Table 1 and §4.3.* The introduction says 1.49%.
- Largest drop on the one regression task (STS-B): 4.44 points. *Measured, Table 1.*
- "At no point does the cloud service provider gain access to the plain text." *Asserted, §2.2.*
- No encrypted running time is reported in the text read. The 2026 USENIX Security SoK quotes about 78 minutes for BERT-base (§3 of that paper).

## Key definitions and equations

Equation (2), §3.1.1, the GELU being replaced:

$$G(x)=0.5x(1+tanh[\sqrt{2/\pi}(x+0.044715x^{3})])$$

Replaced by ReLU, whose comparison is done by the Querier.

Equation (4), §3.1.2, the softmax replacement:

$$S(x_{i})=x_{i}\ast T(\sum_{j}ReLU(((x_{j})/2+1)^{3}))$$

$T$ is a small three-layer network trained to stand in for "one divided by".

Equation (5), §3.1.3, layer normalisation, and Equation (6), its replacement:

$$y=\frac{x-E[x]}{\sqrt{Var[x]+\epsilon}}\ast\gamma+\beta$$

$$\hat{y}=x\circ\boldsymbol{\gamma}+\beta$$

The division and square root are dropped; a learned scale and shift is kept.

## Depends on

[CKKS](2017-cheon-ckks.md) through Microsoft SEAL (§2.2). [The transformer](2017-vaswani-attention.md).

## Leaves open

- **It is interactive.** The Querier must stay online and take part mid-computation (§3.1.1, §3.1.2, Algorithm 2). The intermediate values the Querier decrypts are also something a Querier could learn from.
- Only a two-layer model was evaluated (§4.2).
- Attention values can overflow, up to about 10,000; handled by regularisation (§4.5).
- Fine-tuning all approximations together performed badly (§4.6).
- The authors call it "a first step" (§5).

## Checked ourselves

Nothing yet.

## Glossary mapping

"Client" = **Querier**. "Cloud service provider" = **Host**.

# Attention Is All You Need

- **Authors, year, venue:** Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszkoreit, Llion Jones, Aidan N. Gomez, Łukasz Kaiser, Illia Polosukhin. NeurIPS 2017 (venue from general knowledge; the page read lists only arXiv).
- **Link:** https://arxiv.org/abs/1706.03762
- **Version and date read:** v7 (2023-08-02), HTML version, first 100,000 characters. Read 2026-12-13 through a web reader that returns extracted text, not by opening the PDF. Numbers and section references come from that extraction and should be checked against the PDF when the rung that depends on them is worked.
- **Relevant to:** Rung 3.

## In one paragraph

The paper that introduced the transformer. Its one new idea is attention: to understand a word, look at every other word and take a weighted blend, where the weights are worked out from the words themselves. Stack a few such layers and you have the model behind BERT, GPT and every system in this knowledge base from 2022 on.

## Claims

Not extracted for this note. The paper's results are about translation quality and are not what we need it for.

## Key definitions and equations

Equation (1), §3.2.1, scaled dot-product attention:

$$\mathrm{Attention}(Q,K,V)=\mathrm{softmax}(\frac{QK^{T}}{\sqrt{d_{k}}})V$$

Compare every word with every other ($QK^T$), turn the comparisons into weights that sum to one (softmax), blend ($\cdot V$).

§3.2.2, unnumbered, multi-head attention:

$$\mathrm{MultiHead}(Q,K,V)=\mathrm{Concat}(\mathrm{head_{1}},...,\mathrm{head_{h}})W^{O}$$

$$\mathrm{head_{i}}=\mathrm{Attention}(QW^{Q}_{i},KW^{K}_{i},VW^{V}_{i})$$

Do the above several times in parallel with different learned views, and join the results.

Equation (2), §3.3, feed-forward network:

$$\mathrm{FFN}(x)=\max(0,xW_{1}+b_{1})W_{2}+b_{2}$$

Two multiply-and-add steps with a bend (the max) between them.

§3.1: each sub-layer is wrapped as $\mathrm{LayerNorm}(x+\mathrm{Sublayer}(x))$.

## Which pieces are awkward under encryption (ours, from the equations above)

| Piece | Where | Needs |
| --- | --- | --- |
| $QK^T$ | Eq. (1) | Encrypted times encrypted. Allowed, but the expensive kind. |
| softmax | Eq. (1) | Exponential and division. Not native. |
| max(0, ·) | Eq. (2) | A comparison. Not native. |
| LayerNorm | §3.1 | Division and square root. Not native. |
| $xW_1$, $\cdot W_2$ | Eq. (2) | Encrypted times a clear weight. Cheap. |

How others replace them: [THE-X](2022-chen-thex.md), [FHE-BERT-Tiny](2024-rovida-fhe-bert-tiny.md), [NEXUS](2025-zhang-nexus.md), [Rho et al.](2025-rho-encryption-friendly-llm.md).

## Depends on

Earlier attention work. Not followed.

## Leaves open

Not relevant to us.

## Checked ourselves

Nothing yet.

## Glossary mapping

None. The paper's "encoder" is the half of the transformer a **Decision Model** would use; its "decoder" is the word-by-word half we avoid.

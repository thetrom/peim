# ADR 0002: Add a page-anchored evidence layer under the knowledge graph

- **Status:** Proposed 2026-12-14. Not in force until Hector accepts it. Extends ADR 0001 and supersedes none of it.
- **Accepted so far:** the parsing model, MinerU2.5-Pro (A1 and B1), accepted by Hector on 2026-12-15. It has only been run on a rented 48 GB GPU; running it on the local 8 GB card is not yet tested (ADR 0003, open items). The rest of this ADR is still Proposed.
- **Decided by:** Claude, at Hector's request ("I'd like to keep a high-fidelity approach, but I don't know what that means").
- **Plain-language report:** https://claude.ai/artifact/GdwjmJLWsh8Pj7NCSwsTFc

## Context

ADR 0001 left open how papers are read and whether to add embedding search. Since then 45 ePrint PDFs (1,319 pages) have been put on file with `pdftotext` output, and the Teacher reads those text files.

The text files are wrong where the papers matter most. Checked against rendered page images [ours]:

| Paper, page | Page image | `pdftotext` |
| --- | --- | --- |
| CKKS 2016/421, p. 18, Fig. 4 caption | N = 2^13, f(x) = x^16 | `213`, `x16` |
| CKKS 2016/421, p. 11 | s′, e′; b′ = −a′s + e′ + P·s² | `s0`, `e0`; `b0 ← −a0 s + e0 + P s2` |
| CKKS 2016/421, p. 11 | the rounding symbol ⌊·⌉ | `b·e` |
| TFHE 2018/421, p. 49, Table 1 | R²ϑ + n log(1/α) Cst | `R2 ϑ + n log α1 CstKS` |
| TFHE 2018/421, p. 49, Table 1 | C1 ⊡ c2 | `C1 c2` |

Prose on the same pages came through intact. The working agreement says no guessing, so a reading that silently turns 2^13 into 213 cannot be the basis for a note.

Hector also asked whether a different kind of knowledge store (vector RAG, GraphRAG and its variants) would serve better than the hand-kept graph.

## Decision

Keep the graph of ADR 0001 as the knowledge layer. Put two layers under it.

| Layer | Holds | Trust |
| --- | --- | --- |
| Source | The PDF and a rendered image of each page | The authority |
| Evidence | Per paper, split by page: (a) the PDF text layer, (b) a structured transcription from a document-parsing model, with equations as LaTeX and tables as tables | For finding and reading. Not trusted alone. |
| Knowledge | `knowledge/graph/*.yaml` and `knowledge/notes/` | What the Teacher has read and recorded |

Rules that follow:

1. **Check before recording.** An equation, parameter or table value enters a note or the graph only after it has been compared with the page image.
2. **Cite the page.** Anything taken from a paper on file carries the archive number and page.
3. **Disagreement means look.** Where the text layer and the structured transcription differ on something being used, the page image decides.
4. **No automatic graph extraction.** Unchanged from ADR 0001.
5. **No vector index for now.** Search is keyword search and the Teacher reading files. Revisit when keyword search misses a passage that reading later finds.

The parsing model is not chosen here. It is chosen by a bake-off (see Consequences).

This ADR does not edit `knowledge/graph/` or `tools/build_knowledge.py`. Applying rules 1 and 2 to the ontology and the note template is the Teacher thread's work once the ADR is accepted.

## Why this shape

All figures below were read from the linked pages on 2026-12-14 through a fetch tool that summarises; none was recomputed.

- **Small specialised vision models lead on formulas and tables.** On the OmniDocBench leaderboard (stored copy of 2026-11-27; first 100,000 of 111,201 characters read), PaddleOCR-VL-1.6 (0.9B) scores 96.34 overall with formula 97.53 and table 94.76; MinerU2.5-Pro (1.2B) 95.75, 97.45, 93.42. Pipeline tools trail: MinerU pipeline 86.47 (formula 83.07), Marker 78.44 (table 65.77). General models: Gemini 3 Pro 92.91, GPT-5.2 86.59. https://github.com/opendatalab/OmniDocBench
- **A high score still leaves plausible, wrong output.** PureDocBench tested 58 parsers; the best three-track average was 79.69, and its case studies include a subscript turned into a division, 426,370.00 read as 420,370.00, and "+11%" read as "112%". It also found general vision models ahead of specialised ones on formulas by 7.39 points on average, the reverse of OmniDocBench (Li et al., arXiv:2605.07492v2; first 100,000 characters read). The benchmarks disagree, which is why the model is chosen by our own test.
- **Vision models can rewrite; the text layer cannot.** Lee et al. report that vision models sometimes replace printed text with a more plausible version, and that traditional OCR did so 0% of the time. Numbers and formulas were excluded from that study (arXiv:2607.21617v2). This is the reason for keeping the text layer beside the transcription.
- **GraphRAG answers a different question.** It was designed for whole-corpus questions such as "what are the main themes?" on datasets of about one million tokens (Edge et al., arXiv:2404.16130; abstract read).
- **GraphRAG loses on fact lookup.** GraphRAG-Bench reports plain retrieval with reranking at 60.92 on fact retrieval against 49.29 for MS-GraphRAG; graph methods lead on complex reasoning (HippoRAG 2 53.38 against 42.93) (Xiang et al., arXiv:2506.05690v3; first 100,000 characters read). The hand-kept graph already supplies typed links for multi-step questions.
- **At this size an index buys little.** At 1,144 documents (1.7M tokens), a file-searching agent with no index scored 77.4 and BM25 74.7, a statistical tie; building graph indexes for that tier took about 7.5M generated tokens for HippoRAG 2 and about 35M for MS-GraphRAG (Wang et al., arXiv:2607.26497v1). Our 45 text files total about 5.5 MB, roughly 1.4M tokens at four characters per token [ours, estimate].
- **Keyword tools hold up for agents.** Subramanian et al. report over 90% of classic RAG performance from keyword tools alone (arXiv:2602.23368; abstract read). Sen et al. report grep generally more accurate than vector retrieval in their first experiment, with strong dependence on the agent harness (arXiv:2605.15184; abstract read).

## Alternatives considered

| Alternative | Why not now |
| --- | --- |
| Keep reading `pdftotext` output only | Shown above to corrupt exponents, primes, fractions and operators. |
| Have a general vision model read page images on demand and keep nothing | Works for one page and is how the checks above were done. Leaves no stored, reviewable transcription, and costs a model call per page per reading. Kept as the checking step, not the ingestion step. |
| Trust one parser's output as the paper | No parser is error-free, and the errors are plausible ones. |
| Vector RAG over the papers | Not shown to beat keyword search or direct reading at this corpus size. Deferred with a trigger, not rejected. |
| RAG-Anything (raised by Hector) | It parses with MinerU, Docling or PaddleOCR, which agrees with the evidence layer here. It then has a model write descriptions of each equation, table and figure and extract a graph automatically, on top of LightRAG. Its paper reports 63.4% on DocBench against 60.0% for its own chunk-only variant, compares against no plain vector, keyword or agentic baseline, does not evaluate equation-heavy papers, and does not measure whether the generated descriptions are faithful (Guo et al., arXiv:2510.12323v1, self-reported; first 100,000 characters read). MIT licence, version 1.4.4 (https://pypi.org/project/raganything/). It can be run later over the same parsed files as a question-answering aid without changing this design. |
| PaperQA2 (from the search answer Hector shared) | An agent that searches papers, summarises evidence and answers with page citations; supports Docling as a parser and local models; Apache 2.0 (https://github.com/Future-House/paper-qa README, stored copy of 2026-12-01). It keeps a vector index, not a graph, and its evidence summaries are model-written. Not rejected: it is a stage 2 candidate. |
| GraphRAG, LightRAG, HippoRAG 2 | Microsoft's GraphRAG README says the project "is largely in maintenance mode" (https://github.com/microsoft/graphrag, stored copy of 2026-10-28), so it is not tested. LightRAG is a stage 2 candidate. A model writes the graph. ADR 0001 already rules that out, and the benchmarks above show a cost with no gain on fact lookup. |
| Nougat | Released 2023; absent from the leaderboard read. Not evaluated further. |
| Marker | Lowest of the tools cited above on that leaderboard. Its vendor reports higher scores for newer modes on its own benchmark, and its weights carry a licence limiting commercial use (https://pypi.org/project/marker-pdf/, 2.2.1). Could join the bake-off. |

## Consequences

- **A two-stage bake-off comes first** (widened 2026-12-14 at Hector's request to cover every option that meets the requirements).
  - *Stage 1, reading.* About ten hard pages from papers on file (dense equations, a table, a figure, an algorithm box). Candidates: `pdftotext` as the baseline, PaddleOCR-VL-1.6, MinerU2.5-Pro, Docling with Granite Docling V2, Marker, and a general vision model reading the page image. Each equation and table cell is scored by hand against the page.
  - *Stage 2, searching.* One question set of about 25 questions whose answers are first verified on the page: fact lookup, an equation or parameter, a table value, a link across papers, and a question asked in the wrong words. Candidates, all over the same parsed files: keyword search with the Teacher reading files (today's method), vector search with a local embedding model, keyword and vector combined, PaperQA2, RAG-Anything, LightRAG, and the hand-kept graph. Scored on: answer correct, cites the right page, and number of statements the page does not support.
  - It needs a machine that can download model weights: RunPod or Hector's 8 GB card. The cloud container used for this ADR cannot reach Hugging Face.
  - Rules 4 and 5 above are the expected outcome, not a fixed one. If stage 2 shows an indexed or automatic method doing better on these papers without unsupported statements, this ADR is amended.
- Parsing is a one-off job per paper. Nothing has to stay running.
- Reading a paper gains a step: checking what is copied against the page. That is the cost of the no-guessing rule.
- Existing notes written from the text files (CKKS, TFHE, Li-Micciancio) carry unchecked equations and should be rechecked first.
- Two-way door. The evidence layer is files; it can be re-parsed with a better model, or indexed with embeddings later, without touching the graph.

## Not decided here

- Which parsing model. Decided by the bake-off and recorded as an amendment.
- Whether the evidence layer lives in the repo or in project files beside the PDFs, which are not in the repo today.
- Whether any paper on file has author LaTeX source on arXiv, which would be an exact reading. Not checked.
- The exact ontology change for page citations. Left to the Teacher thread.

## Not verified

- No parsing model was run. The choice of candidates rests on published and vendor-reported benchmarks.
- No cited benchmark is specific to cryptography papers.
- Graphics memory needs for PaddleOCR-VL-1.6 and Granite Docling V2 were not stated on the pages read. The MinerU page states 8 GB or more for its GPU setup.
- Granite Docling V2's scores (formula 94.6) come from IBM's own report on re-annotated ground truth, which its authors say is not comparable with other published results (arXiv:2611.37727).

## Amendment 1 (2026-12-14): bake-off results

The two-stage bake-off was run on RunPod on 2026-12-14. Method, scores and limits are in [docs/research/bakeoff-2026-12/](../research/bakeoff-2026-12/README.md). One scorer, ten pages, 25 questions, one run: small, and enough to choose between options this far apart. This amendment is Proposed with the rest of the ADR.

**A1. The parsing model is MinerU2.5-Pro.** It carried 172 of 182 hand-checked equations and table cells correctly (95%), against 160 for PaddleOCR-VL 1.8, 154 for PaddleOCR-VL 1.6, 150 for a general vision model (Qwen3-VL-8B), 129 for Docling with Granite Docling V2, 79 for Marker and 58 for `pdftotext` [ours]. It parsed all 1,319 pages in under eight minutes on one rented GPU with no failed page. The parsed pages are in project files at `bakeoff/stage2/parsed/` and can serve as the first evidence layer.

**A2. The text layer stays beside it, and rule 3 stands.** Every vision reader, MinerU included, changed the CKKS rounding bracket ⌊·⌉ on 2016/421 p. 11; only the reader that uses the PDF text layer kept it. In stage 2 that reader error reached the answers: three candidates gave the rescaling formula with a plain floor. One item in twenty wrong, and not visibly wrong, is the case rules 1 and 3 exist for.

**A3. Rule 4 stands: no automatic graph extraction.** LightRAG scored 12 of 25 with 11 unsupported statements, the most of any candidate, including invented formulas. RAG-Anything, run with its table pass on the same index, scored 14, also with 11 unsupported statements, including a table value read from the wrong row (its equation and image passes were not run). Building the index took about two GPU-hours for 45 papers. Keyword search with the model reading pages scored 16 with 5 unsupported statements and needed no index. The ADR asked for a method that does better without unsupported statements; neither graph method did.

**A4. Rule 5 is revised.** Its trigger was "revisit when keyword search misses a passage that reading later finds". That happened in the test: searches using embeddings found four answers that the keyword agent missed (questions T5, W2, W3, E3), while scoring lower overall (vector alone 10, keyword and vector combined 12.5, PaperQA2 13.5, RAG-Anything 14). Proposed wording:

> 5. **Keyword search and reading first; an embedding index only as a second finder.** The Teacher searches the evidence layer by keyword and reads the pages. An embedding index over the same per-page files may be kept to find passages that keyword search misses. What it finds is a pointer: the page is still read, checked against the image and cited under rules 1 and 2. No answer is taken from retrieved snippets alone.

The embedding index took minutes to build and no generative model. Whether to build it now or wait is Hector's call; nothing else in this ADR depends on it.

**A5. The hand-kept graph is a map, as designed.** Asked these questions alone it scored 7.5 of 25, right where a checked reading note existed and "not found" elsewhere. This is the case for the evidence layer, and it is no case against the graph.

**A6. PaperQA2 is not adopted.** It was second on correctness (13.5) and wrote the most text, with 9 unsupported statements inside it. Its model-written evidence summaries are where the errors entered.

**Still not verified after the bake-off**

- Every stage 2 answer came from a 14B local model, the same for all candidates. The Teacher is a stronger model. Method ranking is the finding; absolute scores are not.
- RAG-Anything's equation and image passes were not run (cost).
- No second scorer.
- MinerU's ten misses on ten pages say nothing certain about the other 1,309 pages. Rule 1 does that work.

## Amendment 2 (2026-12-15): closeout round

The caveats listed under Amendment 1 were tested in a confirming round. Plan, with the rule for each decision written before the run: [closeout-plan.md](../research/bakeoff-2026-12/closeout-plan.md). Results: [closeout-results.md](../research/bakeoff-2026-12/closeout-results.md). This amendment is Proposed with the rest of the ADR.

**B1. A1 stands: the parsing model is MinerU2.5-Pro.** On 30 new pages from 25 papers not used before, two scorers working blind and separately (99.5% agreement) put it at 92% of 390 items on hard pages and 88% of 184 on ordinary pages, against 86% and 78% for PaddleOCR-VL 1.8 and 27% and 40% for the text layer [ours]. The first round's 95% on ten pages was a little generous; about nine items in ten is the figure to carry.

**B2. A2 stands, and is sharpened.** MinerU's misses come in recognisable kinds: text inside figures is not transcribed, algorithm boxes come out as flat text, the nearest-integer bracket and ⊡ are still wrong, and a digit can change in a long constant. The text layer cannot check mathematics item by item, and it did catch every changed long constant. ADR 0003 turns this into automatic flags on each page. A second vision reader as a cross-check was measured and not adopted: more false alarms than hits.

**B3. A4 is settled: rule 5 as reworded, and no embedding index for now.** With Claude as the answering model, keyword search and reading answered 50 of 50 questions, the 25 from the first round and 25 new ones written by separate sessions, with one unsupported statement. Answering from retrieved passages scored 28 of 50 for vector search and for keyword plus vector. Keyword search left nothing for a vector search to find. The reworded rule 5 stays as the rule; the index it permits is not built until the trigger in ADR 0003 ("When to look again") fires.

**B4. The small-model caveat is closed.** The first round's ranking held and its absolute scores did not: the same method went from 16 of 25 with a 14B local model to 25 of 25 with Claude on the same questions.

**B5. A reader error still reached a strong-model answer once in 50** (a square root drawn over too much of a formula). Rule 1 is not relaxed by any of this.

**B6. Models.** A cheap Claude model may be used to find pages. The strong model reads and answers. Measured: cheap model alone 48 of 50 with a false "the paper does not say" and a copied reader error; cheap finder with strong reader 50 of 50. Details and token costs are in ADR 0003.

**B7. Rule 4 stands and is closed: no automatic graph.** RAG-Anything was rerun with its equation pass, which reached 1,286 of 2,047 tables and equations (30 of 45 papers) before the spending ceiling stopped it. On the 50 questions it scored 26 with its own 14B model, with 50 unsupported statements, and 30 with Claude answering from the material it retrieved, against 50 for keyword search and reading. Questions on papers the pass had covered did no better than the rest (53% against 61%). By the rule written before the run, rule 4 is not revisited until a new tool or a much larger library gives a reason.

**Cost of the closeout round.** $9.44 of RunPod credit against an approved ceiling of $10 (balance $16.82 before, $7.38 after; pod deleted). Both rounds together: $17.20.

**Still not verified after the closeout round**

- RAG-Anything's equation pass covered 63% of its items and its image pass was not run. Its graph was built by a 14B model.

- The answering model, the question writers and both scorers were all Claude. Scoring was blind to which method wrote which answer. No person has scored a sample.
- The 50 questions no longer separate the best methods from each other. They name their papers, which favours keyword search.
- Nothing here tests scanned papers, or a library much larger than 45 papers.

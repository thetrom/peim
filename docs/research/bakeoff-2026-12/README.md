# PDF bake-off, December 2026: which reader, which search

Run on 2026-12-14 for ADR 0002. Everything here was measured in this run unless a line says otherwise. One person (Claude) scored everything by hand, once. Treat differences of one or two points as noise.

## The short version

1. **Reading.** MinerU2.5-Pro copied 172 of 182 equations and table cells correctly from ten hard pages (95%). The text files the Teacher reads today (`pdftotext`) got 58 (32%). No reader was perfect, and the mistakes look plausible.
2. **Searching.** On 25 questions with answers checked on the page, plain keyword search with a model reading the pages scored highest (16 of 25) and made few unsupported statements. The two methods that build a graph automatically (LightRAG, RAG-Anything) scored 12 and 14, made the most unsupported statements (11 each, against 5), and took about two GPU-hours to index what MinerU parsed in eight minutes.
3. **The hand-kept graph** answered few of these questions (7.5 of 25). It holds 26 reading notes and a graph of sources, not the contents of 45 papers. Where it had a note, it was right. It is a map, and it cannot replace reading the pages.
4. **What it means for ADR 0002.** Parse with MinerU2.5-Pro. Keep the text layer beside it. Keep rule 4 (no automatic graph). Rule 5 changes: the searches that use embeddings found four answers the keyword agent missed (T5, W2, W3, E3), which is the trigger rule 5 set for revisiting. The amendment proposes a small embedding index as a second finder, never as a source. The amendment is at the end of the ADR.

All answers came from a small local model (Qwen3-14B), the same one for every candidate, as the ADR required. The real Teacher is a much stronger model. The ranking between methods is the result; the absolute scores are not.

## Stage 1: reading

Ten pages from papers on file, chosen for dense equations, tables, an algorithm box and a figure (list in `/mnt/project-files/bakeoff/stage1/README.md`). 182 items were scored: 1 if the equation, symbol or table cell was carried correctly, 0 if wrong, garbled or missing. Item-by-item scores are in [stage1-scores.md](stage1-scores.md).

| Reader | Correct of 182 | Share | Time per page |
| --- | --- | --- | --- |
| MinerU2.5-Pro (1.2B) | 172 | 95% | 0.35 s (vLLM server, all 1,319 pages) |
| PaddleOCR-VL 1.8 | 160 | 88% | 1 to 3 s |
| PaddleOCR-VL 1.6 | 154 | 85% | 1 to 3 s |
| Qwen3-VL-8B (the general vision model) | 150 | 82% | 30 to 70 s |
| Docling with Granite Docling V2 | 129 | 71% | 14 to 40 s |
| Marker 2.2.1 | 79 | 43% | 2 to 5 s |
| `pdftotext` (today's files) | 58 | 32% | instant |

PaddleOCR-VL 1.8 was added because it had been released since the ADR named 1.6.

What went wrong, by reader:

- **MinerU2.5-Pro.** Ten misses: the CKKS rounding bracket ⌊·⌉ written as a floor on four items, ⊡ written as □, `q·2^ϑ` written as `q²ϑ`, U′ written as ∪, a grey dot in a survey table, and the text inside one figure.
- **Every vision reader** lost the CKKS rounding bracket on 2016/421 p. 11. Only Marker kept it, because Marker reads the PDF's own text layer.
- **Granite Docling V2** looped until it hit its length limit on the Algorithm 4 page of 2021/729 and returned nothing usable. It also writes table cells as plain text, so 2^13 became `213`, the same fault as `pdftotext`.
- **Qwen3-VL-8B** looped on 2016/421 p. 11 and returned nothing. Elsewhere it "repaired" a typo that is in the paper, swapped s′ for S′, and turned every overbar into a hat.
- **PaddleOCR-VL** (both versions) wrote "BitDecrypt" where the paper says "BitRecrypt". Version 1.6 quietly fixed the paper's grammar.
- **Marker** wrote `3.54` for 3·54 and `984` for 2^84, and left out a block of equations.
- **`pdftotext`** flattens superscripts and primes and interleaves the two columns of 2024/1881 p. 6.

These are the plausible-but-wrong errors the ADR warned about. A 95% reader still gets one item in twenty wrong, and the wrong ones do not look wrong.

## Stage 2: searching

### Set-up

- **Corpus.** All 45 PDFs (1,319 pages) parsed with MinerU2.5-Pro. Took 462 seconds on one L40S, no failed pages. Output: `/mnt/project-files/bakeoff/stage2/parsed/<paper>/pNNN.md`.
- **Questions.** 25, in [`tools/bakeoff/stage2/questions.json`](../../../tools/bakeoff/stage2/questions.json): six fact lookups, five equations or parameters, five table values, four links across papers, five asked in the wrong words. Each answer was checked on the rendered page before the run.
- **Answering model.** Qwen3-14B with thinking switched off, for every candidate. Embeddings: Qwen3-Embedding-0.6B.
- **Scoring**, by hand, per answer: correct (1, 0.5 for half, 0); cites a page where the answer really is (1 or 0); number of statements about the question that are wrong or not on the page. "Not found" scores 0 with no unsupported statement. Per-answer scores and reasons: [stage2-scores.md](stage2-scores.md).

### Result

| Candidate | Correct of 25 | Cites the right page | Unsupported statements | "Not found" |
| --- | --- | --- | --- | --- |
| Keyword search + reading | 16 | 16 | 5 | 5 |
| RAG-Anything (tables only) | 14 | 13 | 11 | 4 |
| PaperQA2 | 13.5 | 14 | 9 | 7 |
| Keyword + vector | 12.5 | 11 | 5 | 8 |
| LightRAG | 12 | 11 | 11 | 4 |
| Vector search | 10 | 10 | 4 | 11 |
| Hand-kept graph | 7.5 | 3 | 4 | 13 |

By question type, and every answer's score with the reason, are in [stage2-scores.md](stage2-scores.md).

### What each one did

- **Keyword search with a model reading pages.** The model gets a ranked keyword search, an exact-match search and a "read this page" tool. Best score, and it nearly always cited the right page because it had read it. Its misses were search misses: it read p. 12 of the CKKS paper and stopped one page short of the answer on p. 11; it read pp. 4 to 13 of the AES paper and stopped before p. 14. A first version with exact-match search only failed badly, because this small model typed whole phrases as if into a web search. That is a weakness of the stand-in model, and the scores above are from the second version.
- **Vector search.** Returned "not found" or nothing useful for 11 of 25. It is poor at questions that name a specific table or lemma.
- **Keyword and vector combined.** Better than either alone on retrieval. It found the SIS-distinguisher sentence, the FFT counts and the naive recryption cost, all of which the keyword agent or the vector search missed.
- **PaperQA2.** Second-best score, and the only one to get the logistic-function polynomial. It also wrote the most padding, and inside the padding the most errors of the non-graph methods: "0.69 ms" for 0.69 s; "no later paper gives a fix", citing the paper that gives the fix.
- **LightRAG.** Twelve of 25, and the most unsupported statements. When it lacked the passage it made one up: an "O(n log q)" bound for the FV lemma, "hybrid dual attack" for the SIS-distinguisher, an evaluation-key formula without the P·s² term. It ignored the instruction to be brief. Building its index took about two hours of wall time and over three million generated tokens for 45 papers, and produced 20,504 entities and 27,920 relations.
- **RAG-Anything.** Fourteen of 25, second on correctness, with as many unsupported statements as LightRAG (11). It ran on a copy of the LightRAG index plus its own pass over the 190 tables; its pass over the 1,857 equations was not run, because at the measured rate it needed about 2.5 more GPU-hours. The table pass did not show on the table questions (3 of 5, the same as LightRAG). Its two extra points came on other questions, and the likeliest cause is that it was given the answer rules inside the question, which made it shorter and made it cite pages. Its errors are the confident kind: 2^294 for 2^444 (the row above in the table), "72000 classical products" for 48000 FFTs, "100 bits" as the maximum for both bootstrapping papers. Version 1.4.4 also froze once in its own reply parser and had to be patched.
- **Hand-kept graph.** 7.5 of 25. It answered from reading notes where a note existed (the CKKS x^1024 table row, the 1 GB to 24 MB key size, the differential-privacy fix) and said "not found" otherwise. It usually has no page number to cite. This is the expected result for a curated map, and it is the reason the evidence layer exists.

### Three findings that cut across candidates

1. **Reader errors flow into answers.** MinerU wrote the CKKS rescaling formula as `⌊ (q_ℓ′/q_ℓ)·c ]`, a half-kept rounding bracket. Three candidates then answered with a plain floor. The reading note in the hand-kept graph, which was checked against the page image, has the bracket right.
2. **The right paper, the wrong version.** Asked for the first TFHE paper's bootstrapping time (52 ms), vector and hybrid search both answered 13 ms, which is the journal version's number, with a real citation. Nothing in the answer looks wrong.
3. **"The paper does not say" is often false.** Every retrieval candidate at least once asserted that a paper does not contain something it does contain. A missed search reads as a fact about the paper.

## Cost and time

- RunPod spend: stage 1 $1.27; stage 2 $6.49; total $7.76 (balance $24.61 before, $16.85 after). Ceiling was $10.
- Parsing all 45 papers: 8 minutes of one GPU. Building the LightRAG index: about 2 hours of wall time, most of it on one GPU. Two extra pods were added for 67 minutes to speed it up and did not help, because LightRAG's own bookkeeping was the limit.
- Keyword, vector, hybrid and PaperQA2 needed no index beyond embeddings (a few minutes).

## Limits of this test

- One scorer, one pass, no second opinion.
- Ten pages and 25 questions. Small.
- The answering model is a 14B local model. A stronger model would search better and invent less, for every candidate. The keyword agent depends most on the model, so its lead here is probably an underestimate.
- Each candidate ran once with near-default settings. LightRAG ran with gleaning off, fewer re-summaries of common entities, and its retrieved context capped at 16,000 tokens to fit the model. Its file storage was throttled because it rewrote the whole index after every page.
- RAG-Anything ran on top of the LightRAG text index with its table pass only. Its equation pass (1,857 equations) and image pass were not run.
- PaperQA2 was given the same page chunks as the vector candidate, not its own PDF parsing.
- Questions were written by the same person who scored them, from pages already known from stage 1. Seven of the ten stage 1 pages are answer pages.
- No published benchmark is specific to cryptography papers, so there is nothing external to compare these numbers with.

## Files

| What | Where |
| --- | --- |
| RunPod helper, stage 1 and stage 2 scripts | `tools/bakeoff/` |
| Stage 1 pages, reader outputs, scores | `/mnt/project-files/bakeoff/stage1/` |
| All 45 papers parsed by MinerU, per page | `/mnt/project-files/bakeoff/stage2/parsed/` |
| Every candidate's 25 answers | `/mnt/project-files/bakeoff/stage2/answers/` |
| Stage 2 hand scores | `/mnt/project-files/bakeoff/stage2/scores/scores.py`, [stage2-scores.md](stage2-scores.md) |

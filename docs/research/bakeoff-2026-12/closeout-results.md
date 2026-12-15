# Closeout round: results

Run on 2026-12-15, following [closeout-plan.md](closeout-plan.md). Everything here was measured in this round unless a line says otherwise. T4 (RAG-Anything with its equation pass) finished last and was stopped at the spending ceiling; its section is near the end.

## The short version

1. **MinerU2.5-Pro is confirmed as the reader.** On 30 pages nobody had looked at, from 25 papers not used in the first round, it copied about 92% of items correctly on the hard pages and 88% on ordinary pages. The runner-up, PaddleOCR-VL 1.8, got 86% and 78%. The PDF text layer got 27% and 40%. Two scorers working separately agreed on 99.5% of their marks.
2. **Keyword search with Claude reading the pages answered all 50 questions correctly.** The small model in the first round got 16 of 25 with the same method. The first round's caveat was right: the method was held back by the answering model, not by the search.
3. **Passing retrieved passages to the model did much worse**, with the same strong model: 28 of 50, for both vector search and keyword-plus-vector. It was honest about it. Nearly every miss was a "not found" where the passage had not been retrieved, not an invented answer.
4. **A cheap model is nearly as good at finding and not as safe at answering.** Claude's cheap model doing the whole job scored 48 of 50. Its two real misses were a false "the paper does not say" and a rounding symbol copied as a floor. A cheap model finding pages and the strong model reading them scored 50 of 50.
5. **A question costs tens of thousands of tokens, not millions.** About 45,000 for one question in a fresh session, and about 15,000 for each further question in the same session.
6. **Two cheap automatic checks are worth building in; a second reader is not, for now.**
7. **The automatic graph did not come close.** RAG-Anything, with its equation pass run over 30 of the 45 papers before the spending ceiling stopped it, scored 26 of 50 with its own small model and 30 of 50 with Claude answering from what it retrieved. Keyword search and reading scored 50. Rule 4 (no automatic graph) is closed.

## T1. Reader confirmation on new pages

- **Pages.** 20 hard pages and 10 ordinary ones, drawn by [`draw.py`](../../../tools/bakeoff/closeout/draw.py) with a fixed random seed from the 36 papers stage 1 did not use. Hard pages were drawn from each paper's three pages with the most equation, table and algorithm blocks in MinerU's own output, at most two per paper. Ordinary pages were drawn at random from the rest. This is a slightly different rule from the plan's wording (which did not say "per paper"); it was fixed in code before any output was read.
- **Items.** 574, listed from the page images alone by sessions that were not shown any reader's output, and committed before scoring. Ordinary pages with little mathematics were filled up with exact-wording items, to catch silent rewriting.
- **Scoring.** Two scorers, each a separate set of Claude sessions, each given the three outputs as A, B, C in an order that changed from page to page. They agreed on 1,713 of 1,722 marks (99.5%). Neither rejected any checklist item.

| Reader | Hard pages (390 items) | Ordinary pages (184 items) | Time per page |
| --- | --- | --- | --- |
| MinerU2.5-Pro | 357 and 358 (92%) | 162 and 161 (88%) | 0.35 s [measured in round one] |
| PaddleOCR-VL 1.8 | 335 and 336 (86%) | 143 and 143 (78%) | 1 to 2 s |
| PDF text layer (`pdftotext`) | 106 and 106 (27%) | 74 and 74 (40%) | instant |

The two numbers in a cell are the two scorers.

**Applying the rule written in the plan:** MinerU is at or above 90% on the hard pages, and its lead over PaddleOCR-VL (about 6 points) is more than ten times the scorers' disagreement. No reader looped or returned an empty page. MinerU is confirmed.

**What MinerU got wrong** (58 items by either scorer). The first round's 95% was on ten pages; this is the more trustworthy number, and it is lower.

| Kind of miss | Items | Example |
| --- | --- | --- |
| Text inside a figure not transcribed at all | 8 | 2020/1203 p. 42, the plot titles and axis labels. PaddleOCR-VL missed the same ones. |
| Pseudo-code box written as plain text, so subscripts and superscripts come out flat | 6 | 2024/127 p. 6: `r0 := C(S[i1].m0, ...)` |
| Subscript attached to the wrong symbol | about 8 | 2011/277 p. 24: r with subscript "B_I, out" written as B with subscript "I,out" |
| Nearest-integer bracket ⌊·⌉ written as something else | 5 | 2012/078 p. 16, 2014/816 p. 5, 2020/1203 p. 13. The same fault as in round one. PaddleOCR-VL also gets it wrong, differently. |
| ⊡ written as an empty box □ | 5 | 2014/094 p. 10. Same fault as round one. |
| A digit changed or dropped in a long constant | 3 | 2018/931 p. 21: `7fffffffe90001` written `7fffffff90001` |
| Other (a lost overline, a lost bold, a word changed, a table header cell) | about 23 | "of M a n×n matrix" written "of M and n×n matrix" |

Two of these matter for the pipeline. Figure text is simply absent, so a figure has to be read from the page image. And algorithm boxes need the same care as `pdftotext` output.

## T2. Can a wrong reading be caught without a person looking?

Worked from the T1 marks, counting an item as a MinerU miss if either scorer marked it wrong.

**A second reader as a cross-check.** Of MinerU's 58 misses, PaddleOCR-VL had the item right on 28, so comparing the two would have shown a difference there. On the other 30 both were wrong: on about 13 they were wrong in different ways (a difference would still show), and on about 17 they made the same mistake or both left the item out (nothing would show). So a comparison could flag at most about 41 of 58 misses (71%). Against that, PaddleOCR-VL was wrong on 67 items that MinerU had right, each of which would raise a false flag: more false alarms than real ones. In round one the picture was worse: PaddleOCR-VL had only 1 of MinerU's 10 misses right.

**The text layer as a cross-check, item by item.** No use for mathematics. It had the item right on 6 of MinerU's 58 misses and wrong on 342 of the 516 items MinerU had right.

**The text layer for long literals.** A narrower check works. Take every run of four or more letters and digits in the text layer and report those that do not appear anywhere in MinerU's output for the page. Over the 30 pages this reported 46 strings. Among them were all three long constants MinerU had changed (`0x20000000000b0001`, `7fffffffe90001`, `7fffffffa50001`) and a label from the untranscribed figure. Most of the rest were flattened mathematics from the text layer (`log2`, `ct01`), which is noise, but it is 1.5 strings a page and takes no model.

**Decision (applied to ADR 0003).**

- No second reader is stored in the first version. It would catch more, at the price of more false alarms than hits, and rule 1 of ADR 0002 already requires looking at the image before anything is recorded.
- The check stage reports text-layer strings missing from the transcription.
- The check stage marks each page with the weaknesses now known: has a figure (its text is not transcribed), has an algorithm box (scripts may be flat), contains floor or ceiling brackets (may be a nearest-integer bracket), contains □ (may be ⊡). These come from MinerU's own block types and a text search, and tell the Teacher where to look at the image first.

## T3. Search, with Claude answering

- **Questions.** The original 25 plus 25 new ones written by five separate sessions from 28 papers the first set did not use, each answer checked on the page image by its writer, committed before any answering. Five of the new ones ask for something that is not in the library.
- **Answering.** Each method had only its own tool. Keyword methods got ranked search, exact-match search and "read this page" over the MinerU pages, the same three tools as round one. Passage methods got the eight passages retrieved for the question (the same retrieval as round one; 197 of 200 retrieved passages for the original questions were identical) and nothing else.
- **Models.** "Strong" is Claude Fable 5.2, the model the project's threads run on. "Cheap" is Claude's Haiku model.
- **Scoring.** Two scorers, separate sessions, answers labelled A to F in an order that changed per question, each told to view the reference page image. They gave the same correctness mark on every one of the 255 answers.

| Method | Correct of 50 | Cites a right page | Unsupported statements | Original 25 | New 25 |
| --- | --- | --- | --- | --- | --- |
| Keyword search + reading, strong model | 50 | 50 | 1 | 25 | 25 |
| Cheap model finds pages, strong model reads them | 50 | 50 | 1 | 25 | 25 |
| Keyword search + reading, cheap model | 48 | 48 | 2 | 23.5 | 24.5 |
| Keyword + vector passages, strong model | 28 | 35 and 34 | see below | 13 | 15 |
| Vector passages, strong model | 28 | 29 and 31 | see below | 12 | 16 |

All five methods said "not found" on all five not-in-the-library questions, and none invented a value.

**Keyword first, vector only when keyword finds nothing** (the wording proposed in Amendment 1, A4) could not be told apart from plain keyword search: keyword search found the answer to every question that has one, so the vector tool was only reached on the five questions with no answer, where it changed nothing.

**The passage methods' misses are honest.** Of the answers they got wrong or half wrong, nearly all say "not found in the library" for something that is in the library, because the page was not among the eight passages. The scorers counted those as unsupported statements (19 to 27 per method, depending on the scorer), which is a fair reading of the rule but a different thing from inventing a number. The round-one finding stands in a milder form: a missed search still reads as a fact about the library.

**What went wrong for the methods that scored 48 to 50:**

- Cheap model, F2: "The paper does not say how much the bootstrapping key shrank." The abstract says 1 GB to 24 MB.
- Cheap model, W1: wrote the rescaling step with a floor where the page has the nearest-integer bracket. This is MinerU's known bracket fault flowing into an answer. The strong model, reading the same transcription, got it right.
- Strong model, X4: copied a formula from the transcription with the square root covering too much (8√(qn·2^(κ/2)) for 8√(qn)·2^(κ/2)), and noted the other form as an alternative. A reader error reached a strong-model answer. Rule 1 of ADR 0002 exists for this.
- Finder plus reader, one not-in-library question: a correct "not given", with a quotation cited to the page after the one it is on.

**Applying the rules written in the plan.**

- Keyword search with reading is best or tied, with the fewest unsupported statements. Rules 4 and 5 of ADR 0002 stand as amended.
- The plan said the embedding index is built now only if keyword-then-vector beats keyword alone by more than the scorers disagree. It did not beat it at all. The index is not part of the first version. The one built for this test is kept in project files in case it is wanted.

**How far to trust this.** 50 of 50 means the question set is now too easy to separate the top three methods: it can say they are all at least as good as 48, and no more. The questions name their paper, which helps keyword search. The answerer, the question writers and both scorers are all Claude; the scoring was blind to method but not independent of the model family. A person spot-checking a sample would be the remaining independent check.

## Tokens per question

As reported by the session tool for each helper session (its total for the session; a large part of a short session is fixed start-up cost).

| What | Strong-model tokens | Cheap-model tokens |
| --- | --- | --- |
| One question in a fresh session, keyword search + reading (20 sessions) | about 45,000 (38,000 to 54,000) | |
| Per question when five are asked in one session, keyword search + reading | about 15,500 | |
| Same, cheap model alone | | about 17,600 |
| Same, cheap finder then strong reader | about 12,000 | about 17,300 |
| Per question, answering from eight retrieved passages (ten per session) | about 9,300 | |

So a million tokens is roughly 20 fresh questions or 60 follow-up questions. The finder-plus-reader arrangement saves about a fifth of the strong model's tokens per question and adds a cheap-model session; its larger benefit is that the searching happens outside the Teacher's own conversation, which then holds only the pages that mattered.

This whole round used roughly nine million tokens of helper sessions: listing page items, writing questions, answering 255 times, and scoring twice.

## T4. RAG-Anything with its equation pass

- **What ran.** The LightRAG text index was rebuilt over all 1,319 pages (2 hours 31 minutes on one L40S, Qwen3-14B as the extraction model, as in the first round). RAG-Anything 1.4.4 then ran its table and equation passes on top of it, in which the model writes a description of each table and equation and adds it to the graph.
- **The pass did not finish.** It was about three times slower than the plan's estimate. One Python process was the limit (the graph's own merging and bookkeeping), with the GPU nearly idle, so a bigger or second GPU would not have helped. It was stopped when the spend approached the $10 ceiling, after 8 hours 3 minutes on this pod in total. By then it had logged 1,286 of 2,047 tables and equations as inserted, covering 30 of the 45 papers in date order (2009 to 2022-1167). The last saved state of the index was 26 minutes before the stop, so the index that answered may hold slightly fewer.
- **Answering.** Twice, as planned: by RAG-Anything itself with Qwen3-14B (its "mix" query mode), and by Claude Fable 5.2 given, for each question, exactly the material RAG-Anything retrieved for it (entities, relations and text chunks, about 60 KB per question) and nothing else, with the same instructions as the passage methods in T3.
- **Scoring.** Same rubric and the same two-blind-scorer method as T3, in new sessions. The scorers gave the same correctness mark on 99 of 100 answers.

| Method | Correct of 50 | Cites a right page | Unsupported statements | Original 25 | New 25 |
| --- | --- | --- | --- | --- | --- |
| Keyword search + reading, strong model (from T3) | 50 | 50 | 1 | 25 | 25 |
| RAG-Anything retrieval, Claude answers | 30 | 30 | 10 and 17 | 14.5 | 15.5 |
| RAG-Anything, its own answers (Qwen3-14B) | 26 and 26.5 | 29 | 50 | 12 and 12.5 | 14 |

What the numbers say:

- **Retrieval is the weak part, not the answering model.** With Claude answering, 17 of the 20 lost points were answers of "not found" where the page that holds the answer had not been retrieved. That is the same failure as the vector passages in T3 (28 of 50), at about four times the reading cost: roughly 32,000 tokens per question against 9,300.
- **The equation pass did not help where it ran.** On the 31 answerable questions whose papers were inside the 30 covered by the pass, Claude scored 16.5 (53%). On the 14 whose papers were not covered, 8.5 (61%). A complete pass would be unlikely to move the result, and could not close a 20-point gap.
- **With its own model it states things the pages do not say.** 50 unsupported statements in 50 answers, by both scorers' counts. Example: asked for the FHEW gate time, it answered "less than 0.1 seconds" and cited the CKKS paper; the page says 0.69 seconds. Claude on the same material made far fewer (10 and 17), most of them a "not found" for something the library does hold.
- **Not-in-the-library questions.** Claude said "not found" on all five. RAG-Anything's own model gave a value on one.

**Decision, by the rule written in the plan.** RAG-Anything did not beat keyword search on correct answers and made more unsupported statements. Rule 4 of ADR 0002 stays and is closed. It is not revisited until a new tool or a much larger library gives a reason.

**Limits of this test.** The equation pass covered 63% of the items. RAG-Anything's image pass was not run (MinerU output had the figures as page regions, not separate image files). The graph was built by a 14B model; a stronger extraction model might build a better graph, at a cost of many millions of tokens or many GPU-hours per rebuild, and the library has to be re-indexed whenever papers are added. The plan said the index would be saved to project files; it was not, because the 1 GB index could not be downloaded through the pod's command interface before the ceiling. The answers, the retrieved material for every question and the logs are saved.

## Cost

RunPod balance was $16.82 before the round and $7.38 after the pod was deleted (15:33 UTC, confirmed by an empty pod list): **$9.44**, inside the approved $10 ceiling. The estimate was $6 to $7.50. T1 to T3 used about $0.60 of it. The rest was T4: one L40S at $1.09 an hour for about eight hours, of which 2.5 hours rebuilt the text index and 5.5 hours ran the equation pass.

T4's Claude answering and scoring used about 2.5 million more helper-session tokens (1.6 million to answer from 60 KB of retrieved material per question, 0.9 million to score).

## Files

| What | Where |
| --- | --- |
| Page draw, item lists, new questions | `tools/bakeoff/closeout/` |
| Page images, reader outputs, both scorers' marks, the key to the blind labels | `/mnt/project-files/bakeoff/closeout/t1/`, `keys/` |
| All answers, both scorers' marks, session instructions, tool-call logs, token counts | `/mnt/project-files/bakeoff/closeout/t3/` |
| RAG-Anything answers, the material it retrieved per question, run logs, the script | `/mnt/project-files/bakeoff/closeout/t4/` (scores in `t3/scores/u1`, `u2`; key in `keys/t4_key.json`) |
| The search tool the sessions used, tally scripts | `/mnt/project-files/bakeoff/closeout/tools/` |
| Embedding index built for the test (3,842 passages, Qwen3-Embedding-0.6B) | `/mnt/project-files/bakeoff/closeout/embeddings-qwen3-embedding-0.6b.pkl` |

## Things that went wrong in the run

- Three cheap-model helper sessions used tools they were told not to: one posted a placeholder message in the project thread (edited at once to say it was an error), one sent an internal message, one made an empty call to the document tool. None touched the answers. Later sessions were told explicitly to use only file and shell tools.
- From the 21st question on, answering sessions took five questions each (ten for the passage methods) to save tokens, each question under its own logged session name. The first 20 keyword answers by the strong model were one question per session.
- T4's equation pass ran about three times slower than estimated and was stopped at the ceiling at 63% of its items. A decision card went to Hector when this became clear; with no answer by the cut-off, the option announced as the default (stop at the ceiling) was taken.
- PaddleOCR-VL needed a second install (its layout model needs the Paddle runtime as well as the vLLM server), which cost about ten minutes of pod time.

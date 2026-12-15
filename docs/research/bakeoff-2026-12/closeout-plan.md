# Closing out the PDF bake-off: test plan

Written 2026-12-15 for Hector's question: do the caveats on the bake-off mean more testing, or a different approach? Status: proposed. Nothing here has been run, and no RunPod credit is spent until Hector says so.

Figures marked [measured] come from the first run ([README.md](README.md)). Figures marked [estimate] are our own arithmetic from those measurements.

## The answer in short

**More testing, not a different approach.** The caveats are all of one kind: they say the test was small and had one judge. None says the method was wrong. And the gaps it found were wide: the best reader got 95% and today's text files 32%; the automatic-graph methods made twice the unsupported statements of plain search. A confirming round can shrink or widen those gaps. It would take a surprising result to reverse them.

So the plan is a confirming round of four tests, each aimed at one caveat, each with a rule written down now for what result would change the decision. Then the bake-off is closed and the pipeline in [ADR 0003](../../adr/0003-incremental-ingestion-pipeline.md) gets built.

One more reason this can be closed with confidence: the pipeline is designed so that the reader can be swapped later and every paper re-read for well under a dollar. Picking MinerU today is a two-way door.

## Each caveat and the test that answers it

| Caveat from the first run | What it puts in doubt | Test |
| --- | --- | --- |
| One scorer, one pass | Every number | T1 and T3 use two scorers who do not see which candidate wrote what |
| Ten pages, all picked by eye for being hard, from nine papers | Whether MinerU's 95% holds on other papers and on ordinary pages | T1 |
| A 95% reader is still wrong one time in twenty, and not visibly | Whether mistakes can be caught automatically | T2 |
| A small answering model (14B) | Whether keyword search still leads when the real Teacher model does the reading | T3 |
| Questions written by the scorer, mostly about pages already used in stage 1 | Whether the question set favoured anything | T3 |
| RAG-Anything's equation pass was skipped | Whether an automatic graph with its full machinery would do better | T4 |

## T1. Reader confirmation on pages nobody has looked at

- **Pages.** 30 new pages from at least ten papers that were not in stage 1. Twenty hard ones, chosen by rule and not by eye: a random draw from the pages where MinerU's own output reports the most equation and table blocks. Ten drawn at random from all remaining pages, to measure how the readers do on ordinary pages.
- **Readers.** MinerU2.5-Pro (already parsed, costs nothing), PaddleOCR-VL 1.8 (the runner-up), and the PDF text layer.
- **Scoring.** The list of items to check on each page is fixed from the page image before any output is opened. Two scorers work separately, with the outputs labelled A, B, C in shuffled order. The second scorer also re-scores the original 182 items. Where the two disagree, the page image decides, and the rate of disagreement is reported.
- **What would change the decision.**
  - MinerU at or above 90% on the hard pages and ahead of PaddleOCR-VL by more than the scorers disagree with each other: MinerU is confirmed.
  - PaddleOCR-VL ahead, or the two within scorer disagreement: the choice is reopened between those two, decided by T2 (which one's errors are easier to catch).
  - Any reader looping or returning an empty page: counted as a failure of that page, and the pipeline's loop check (ADR 0003) is tested against it.
- **Cost.** One GPU for about 40 minutes for PaddleOCR-VL: about $0.75 [estimate; stage 1 ran five readers in 70 minutes for $1.27, measured].

## T2. Can a wrong reading be caught without a person looking?

Costs nothing: it uses outputs already on file plus T1's.

- Take every item MinerU got wrong (ten known, plus whatever T1 finds) and a sample of items it got right.
- For each, ask two questions. Does the PDF text layer disagree with MinerU at that spot? Does PaddleOCR-VL disagree with MinerU at that spot?
- Report, for each of the two checks: the share of real errors it flags, and how often it flags something that was right.
- **What it decides.** Whether ADR 0003 stores a second reader's transcription beside MinerU's, and whether the page record can carry an automatic "look at the image here" flag. If neither check catches most errors, rule 1 of ADR 0002 (compare with the page image before recording) stays a human-or-Teacher step with no shortcut, which is how it stands today.

Known going in: on the CKKS rounding bracket every vision reader made the same mistake, so a second vision reader would not have caught it, and the text layer would [measured].

## T3. Search again, with the model the Teacher really is

- **Answering model.** The same class of model the Teacher runs on, in a fresh session for every question, with no access to the knowledge graph, the notes or earlier answers. It gets only the search tools of the candidate under test.
- **Candidates.** (a) Keyword search and reading pages. (b) Vector search. (c) Keyword and vector combined. (d) Keyword first, vector only when keyword finds nothing, which is the wording proposed in Amendment 1, A4.
- **Questions.** The original 25, plus 25 new ones written by a separate session from papers and pages not used in stage 1, each answer verified on the page image before any candidate runs. Five of the new ones ask for something that is in none of the papers, to measure how often a candidate invents an answer or wrongly says "the paper does not say".
- **Scoring.** As before (correct, cites the right page, unsupported statements), by two scorers who see answers without candidate names.
- **What would change the decision.**
  - (a) or (d) best or tied on correct answers, with no more unsupported statements than the others: ADR 0002 rules 4 and 5 stand as amended, and T3 settles whether the embedding index is built now (if (d) beats (a) by more than scorer disagreement) or left out.
  - (b) or (c) clearly best: rule 5 is rewritten to put the embedding index first, and ADR 0003's index stage changes to match. The stored files do not change.
- **Cost.** No RunPod credit if the small embedding model runs on the thread's own machine (not yet tried); otherwise a few minutes of one GPU, under $0.50 [estimate]. It does use Claude usage on Hector's plan: four candidates on 50 questions is 200 short sessions, plus scoring. That is the real cost of this test and it needs Hector's go-ahead because project threads do not start helper sessions unasked.

## T4. RAG-Anything with its equation pass

The one candidate that did not get its full run.

- **What runs.** Rebuild the LightRAG index (the first one was on a pod that has been deleted), then RAG-Anything's table and equation passes over it. This time the index is saved to project files. Answers are produced twice: with the same 14B model as the first run, so the numbers line up, and with the T3 answering model.
- **What would change the decision.** Rule 4 (no automatic graph) is dropped only if RAG-Anything beats keyword search on correct answers and makes no more unsupported statements, on the 50 questions. Otherwise rule 4 is closed and not revisited until a new tool or a much larger corpus gives a reason.
- **My expectation, stated before the run.** It will not change the decision. Its extra pass has a model write a description of each equation, which adds model-written text between the page and the answer, and that is where unsupported statements came from in the first run. The reason to run it anyway is that Hector asked for every option to be covered, and a skipped pass is the kind of gap that gets reopened later.
- **Cost.** About 2 GPU-hours to rebuild the index [measured last time] plus about 2.5 for the equation pass [estimate made during the first run from its measured rate], plus set-up and answering: about 5 hours at $1.09, so $5 to $6. It runs last, and stops if the spend reaches the ceiling.

## Optional, costs nothing: T5. Does MinerU run on Hector's own card?

The model is 1.2 billion parameters and its page offers smaller packaged builds (Hugging Face model page, stored copy of 2026-12-09). ADR 0002 noted the MinerU page asks for 8 GB or more, which is what Hector's card has. If the same 30 pages from T1 come out the same on that card, new papers can be parsed at home with no rented GPU. If not, parsing stays a short RunPod job, which is cheap either way. Needs a session on Hector's PC, with his approval.

## Cost

| Test | RunPod | Other |
| --- | --- | --- |
| T1 reader confirmation | about $0.75 | scoring time |
| T2 error catching | $0 | |
| T3 search with a strong model | $0 to $0.50 | about 200 short Claude sessions |
| T4 RAG-Anything equation pass | $5 to $6 | |
| T5 local card (optional) | $0 | a session on Hector's PC |
| **Total** | **about $6 to $7.50** | |

Balance is $16.85 [measured at the end of the first run]. Proposed ceiling: $10, with a check-in before anything would pass it, as last time. Without T4 the whole round costs about a dollar.

## Order of work

1. Draw the T1 pages and write the 25 new questions. Verify every answer on the page image. Commit both before anything runs.
2. T1 and T3 embeddings on one short pod. Delete the pod.
3. T2 from the files.
4. T3 answering and blind scoring.
5. T4 on its own pod. Delete the pod.
6. Write the results as Amendment 2 to ADR 0002 and update ADR 0003 where a test decided something.

## When the bake-off is closed

- T1 to T4 have run and their results are in the repo with the item-by-item scores.
- Each "what would change the decision" rule above has been applied as written.
- ADR 0002 and ADR 0003 are accepted by Hector, or amended and then accepted.
- The 55 pages and 50 questions are kept as a fixed test set. Any future reader or search method has to beat the current one on it before it is adopted (ADR 0003, "Changing the reader").

## What this round still will not prove

- That MinerU is right on any particular page. A confirmed 95% is still one in twenty. Checking against the page image before recording stays the rule.
- Anything about scanned papers or papers with no text layer. None is on file today.
- How search behaves at ten or a hundred times this size. ADR 0003 names the point at which to test again.

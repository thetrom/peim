# ADR 0003: A paper library that grows: the ingestion pipeline

- **Status:** Proposed 2026-12-15. Not in force until Hector accepts it. Builds on ADR 0002 (the three layers and its rules) and changes none of it. Points marked "open until closeout" are settled by the tests in [the closeout plan](../research/bakeoff-2026-12/closeout-plan.md).
- **Decided by:** Claude, at Hector's request ("come up with an architecture and pipeline so that we can have this solid base", "I'll download more PDFs in the future").

Figures marked [measured] were measured in the December bake-off ([research note](../research/bakeoff-2026-12/README.md)). Figures and design choices marked [ours] are our own reasoning or arithmetic and have not been tested.

## Context

ADR 0002 says what is kept for each paper: the PDF and its page images (source layer), the text layer and a structured transcription per page (evidence layer), and the hand-kept graph and notes on top (knowledge layer). The bake-off chose the transcription model and the way of searching. Neither says how a paper gets from Hector's downloads folder into those layers, or what happens to the papers already there when something improves.

What exists today was made by hand, once: 45 PDFs in project files, one text file per paper, and a set of parsed pages left over from the bake-off. Fifty-two more papers are on the download list and the list will keep growing.

Three things the bake-off measured shape this design:

1. **Reading is cheap, so re-reading everything is the upgrade path.** MinerU2.5-Pro parsed all 1,319 pages in 462 seconds on one rented GPU with no failed page [measured]. At $1.09 an hour that is about 15 cents of GPU time; with set-up, well under a dollar for the whole library [ours]. Ten times as many papers would be about 80 minutes [ours].
2. **Automatic indexes were expensive and no better.** The graph index took about two GPU-hours and three million generated tokens for the same papers and scored lower with more unsupported statements [measured].
3. **Three kinds of mistake appeared that storage can help prevent** [measured]: a reader error flowing into answers (the CKKS rounding bracket); the right paper in the wrong version (52 ms in the conference paper answered as 13 ms from the journal version); and a missed search reported as "the paper does not say".

## Decision

### 1. Who does what: a small model on a GPU reads, Claude answers

| Job | Done by | How often |
| --- | --- | --- |
| Turn page images into text, equations and tables | MinerU2.5-Pro, a 1.2-billion-parameter model, on a GPU (a RunPod machine rented for minutes, or Hector's own card if test T5 passes) | Once per paper, and once more for every paper when the reader is upgraded |
| Search, read pages, check against the image, answer, write notes | Claude, in the Teacher's threads, using the search and read tools below | Every question |
| Hash, render, extract the text layer, check, index | Ordinary code, no model | Every ingest |

The small local answering model in the bake-off was a stand-in so that all seven candidates could be compared on equal terms. It is not part of the pipeline. Nothing in the pipeline calls a paid model API: the reader runs on open weights (Apache 2.0 on its model page, stored copy of 2026-12-09), and the answering model is the one Hector already talks to.

Claude is deliberately not the reader. A general vision model was the fourth-best reader in stage 1, was the slowest by two orders of magnitude, and "repaired" a typo that is in the paper [measured, for Qwen3-VL-8B; Claude was not tested as a bulk reader]. Claude looking at one page image remains the checking step of ADR 0002 rule 1.

### 2. One library folder, with files as the source of truth

The library lives in project files, which every thread can read and which outlives any thread. The repo holds the code, the manifest and the test set. PDFs and page images are too large for git and are not ours to publish.

```
/mnt/project-files/library/
  inbox/                         Hector drops PDFs here. Nothing else is needed from him.
  quarantine/                    Files that could not be ingested, each with a reason.
  sources/<paper>/source.pdf     The authority. Never modified.
  sources/<paper>/pages/p001.png Page images at 200 dpi. Can be re-made from the PDF.
  evidence/<paper>/textlayer/p001.txt
  evidence/<paper>/<reader>/p001.md, p001.json
  index/                         Search indexes. Can be re-made from evidence/.
repo: knowledge/library/manifest.jsonl   One line per paper version. Small, reviewed in git.
repo: tools/library/                      The pipeline code.
repo: tools/library/testset/              The fixed pages and questions from the bake-off.
```

`<paper>` is the short name already in use (`2016-421` for ePrint 2016/421). `<reader>` names the reader and its version, for example `mineru2.5-pro-2605`, so two readers' outputs sit side by side and never overwrite each other.

Only `source.pdf` cannot be re-made. Everything else is derived from it by a recorded step. Hector's own downloads folder is the second copy of the PDFs; the pipeline does not delete from it.

### 3. Identity: a paper is its bytes

- Each PDF is identified by the SHA-256 hash of its file. The same file dropped twice is recognised and skipped, whatever it is called.
- The same paper in a different file (a revised ePrint version, or the journal version of a conference paper) is a **new version**. It is stored beside the old one as `<paper>.v2`, the old one is kept, and the manifest links them. Search results show which version a page comes from. This is the answer to the 52 ms and 13 ms mix-up.
- A manifest line records: paper name, version, file hash, page count, whether the PDF has a text layer, date added, original file name, and for each derived layer the tool, its version and settings, the date, and the count of pages that passed, failed or were flagged.

### 4. Stages, each safe to run again

`python tools/library/ingest.py` walks the inbox. Each stage writes its output, then records itself in the manifest. A stage whose output and recorded version already match is skipped, so the command can be stopped and run again at any time, and running it on an empty inbox does nothing.

| Stage | Does | Needs |
| --- | --- | --- |
| 1. Intake | Hash; skip exact duplicates; check the file opens; count pages; detect a missing text layer; name it; move it to `sources/`. Anything that fails goes to `quarantine/` with the reason. | CPU |
| 2. Render | One image per page at 200 dpi, the setting the bake-off scored. | CPU |
| 3. Text layer | `pdftotext -layout`, one file per page. | CPU |
| 4. Read | MinerU2.5-Pro over the page images: Markdown with LaTeX equations and tables, plus its block-level JSON with positions on the page. A page that errors is recorded and retried once; it never stops the batch. | GPU, minutes |
| 5. Check | No model. Page counts agree across layers; no empty page; no runaway repetition (two readers looped in stage 1, MinerU did not [measured]); pages where the text layer and the transcription disagree are flagged for rule 3 of ADR 0002. | CPU |
| 6. Index | Add the new pages to the search index. | CPU |
| 7. Report | A short list for the Teacher thread: what arrived, what was flagged, what is a new version of something already cited. | CPU |

Stage 4 talks to a MinerU server at an address given in a setting. Whether that server is a RunPod machine started for the batch and deleted after it, or Hector's own card, is a setting and not a design change. For a RunPod batch the pipeline starts the machine, waits, parses, copies the results back, deletes the machine and confirms the deletion, using the helper already in `tools/bakeoff/rp.py`. Expected cost for a batch of ten papers: under 50 cents, nearly all of it machine start-up [ours].

**Open until closeout (T2):** exactly how stage 5 compares the text layer with the transcription, and whether a second reader's transcription is stored as a third witness. The text layer flattens exponents (2^13 becomes 213), so a naive comparison would flag every equation. T2 measures which comparison catches real errors.

### 5. Changing the reader

Readers will improve; PaddleOCR-VL went from 1.6 to 1.8 between the ADR and the bake-off. The procedure:

1. Run the new reader on the fixed test set (the hand-scored pages from the bake-off and closeout). It is adopted only if it scores higher than the current reader there.
2. Re-read the whole library into a new `<reader>` folder. The old folder stays.
3. Switch the manifest's "current reader" and rebuild the index.
4. Delete the old folder only at the upgrade after that.

Notes and graph entries cite the paper, its version and the **page of the PDF**, never a line of a transcription. So a re-read never breaks a citation, and anything already checked against the page image stays checked.

### 6. Search and answering

The Teacher gets four tools over the library:

- **search**: ranked keyword search across all pages, returning paper, version, page and a matching line.
- **find**: exact text match, for symbols, lemma numbers and parameter names.
- **read page**: the transcription of a page, with its flags.
- **view page**: the page image, which is the authority.

Answers come from pages that were read, and cite them. This is the method that scored highest and made the fewest unsupported statements in stage 2 [measured, with a small model].

Two rules for the Teacher follow from the bake-off and are proposed for `teacher/CHARTER.md` once this is accepted:

- "Not found by search" and "the paper does not say" are different claims. The second needs the paper to have been read.
- An answer names the version of the paper it comes from.

The keyword index is one SQLite file using its built-in full-text search: no server, part of Python, and pages can be added one batch at a time [ours; the bake-off used an in-memory ranked keyword search, not SQLite]. The index is disposable. Deleting it and rebuilding from `evidence/` gives the same result.

**Open until closeout (T3):** whether an embedding index is built beside the keyword index, and whether it is consulted first, second or not at all. If it is built, it is one more disposable file in `index/`, made with a small open embedding model, and what it returns is a pointer to a page that still has to be read (ADR 0002, Amendment 1, A4).

**Open until closeout (T4):** rule 4 of ADR 0002. As proposed here, no model-written graph, summary or description is stored anywhere in the library.

### 7. Moving the 45 papers already on file

The parsed pages from the bake-off become the first evidence layer; they were made with the chosen reader and do not need re-reading. The migration renders the page images, splits the text layer by page, computes hashes, writes the manifest and builds the index. No GPU. `papers/pdf/` and `papers/text/` stay where they are until the Teacher thread has switched to the library, then are removed.

## Why this shape

- **Files and a manifest, not a database or a service.** Nothing has to stay running, every thread can read it, and Hector can open any page's transcription and image side by side. ADR 0002 already chose files for the evidence layer as a two-way door.
- **Keep everything needed to redo any step.** The one decision that would be expensive to reverse is throwing away the original or the record of how a file was made. Everything else is cheap to redo [measured: eight minutes].
- **Re-read everything on upgrade, not only new papers.** A library read by two different readers has two different error patterns and no way to tell which page has which. At 15 cents of GPU time there is no reason to accept that.
- **No model between the page and the answer except the reader.** Each model-written layer in the bake-off (graph entities, evidence summaries, equation descriptions) was a place where unsupported statements entered [measured].
- **It scales past where we expect to go.** The published comparison cited in ADR 0002 found keyword search and file reading holding level with indexed methods at 1,144 documents (Wang et al., arXiv:2607.26497v1). The full reading list is about 190 sources. See "When to look again".

## Alternatives considered

| Alternative | Why not |
| --- | --- |
| Adopt PaperQA2 or RAG-Anything as the whole pipeline | Both bundle ingestion, storage and answering. Both scored below keyword search with more unsupported statements [measured, small model, RAG-Anything without its equation pass; T4 completes that]. Both keep their own storage format, which would make the library theirs and not ours. Either can still be pointed at `evidence/` later as an extra tool. |
| Have Claude read every page image as the reader | See Decision 1. Slower, costs usage on every page of every paper, and general vision models rewrite. |
| Answer with a model on RunPod | Would need a GPU running whenever Hector asks a question, and a weaker model than the one he already uses. |
| Parse only new papers when the reader changes | Leaves a mixed library. Re-reading costs cents. |
| Put PDFs and page images in the repo | Page images are roughly half a megabyte each [measured on the ten stage 1 pages], so over 600 MB today [ours]. Redistribution rights for the PDFs are unclear. |
| A vector database or hosted search service | Something to keep running and pay for, for 1,319 pages. An embedding index, if T3 calls for one, fits in a file. |
| Watch the inbox continuously | Needs a process that stays up. A command run when papers arrive, or a scheduled thread, does the same with nothing left running. Can be added later. |

## Consequences

- Hector's part is: put PDFs in the inbox (or point a thread at his downloads folder) and ask for an ingest. A report comes back.
- A new piece of code to build and keep: `tools/library/`, about seven small stages. It goes through a pull request, with the migration of the 45 papers as its first real run and a small dry run as its acceptance test: three new papers, one of them dropped twice, one a revised version of a paper already on file.
- The Teacher thread changes what it reads: `library/evidence/` instead of `papers/text/`. Existing notes written from the old text files still need the recheck ADR 0002 called for.
- The bake-off's test set becomes permanent and has to be kept honest: pages and questions are added to it, never quietly removed.
- Project files hold the only working copy of the library. If that storage were lost, the PDFs in Hector's folder plus the manifest and code in the repo are enough to rebuild all of it.

## When to look again

- The reader: whenever a new reader is released that claims better formula or table scores, by the procedure in Decision 5.
- Search: when the Teacher records that reading found a passage that search had missed, or when the library passes about 1,000 papers, whichever comes first. Re-run the fixed question set against the alternatives then.
- Scanned papers: the first time intake reports a PDF with no text layer. Rule 3 of ADR 0002 loses one of its two witnesses for that paper, and that case has not been tested.

## Not decided here

- The three points marked "open until closeout".
- Where the reader runs day to day (RunPod or Hector's card). Decided by T5 and by Hector's preference; the design is the same either way.
- How titles, authors and years get into the manifest. The working agreement rules out writing them from memory. Proposed: taken from the knowledge graph when the paper is already listed there, otherwise left empty for the Teacher thread to fill from the paper's own first page.
- Changes to the ontology for page and version citations. Left to the Teacher thread, as in ADR 0002.

## Not verified

- No part of this pipeline has been built or run. The stage timings are the bake-off's, which rendered and parsed the same 45 papers by script.
- That MinerU2.5-Pro runs on an 8 GB card with the same output (test T5).
- The licence of the MinerU helper package the bake-off scripts use (`mineru-vl-utils`). The model page read states Apache 2.0 for the model and gives no licence for the package.
- SQLite full-text search on pages full of LaTeX. The exact-match tool exists because ranked keyword search is expected to be weak on symbols [ours].
- Behaviour above a few thousand pages.

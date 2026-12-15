# ADR 0003: A paper library that grows: the ingestion pipeline

- **Status:** Proposed 2026-12-15, revised the same day with the closeout results. Not in force until Hector accepts it. Builds on ADR 0002 (the three layers and its rules) and changes none of it. Points that were "open until closeout" now carry the result of the test that settled them ([closeout results](../research/bakeoff-2026-12/closeout-results.md)).
- **Decided by:** Claude, at Hector's request ("come up with an architecture and pipeline so that we can have this solid base", "I'll download more PDFs in the future").

Figures marked [measured] were measured in the December bake-off ([research note](../research/bakeoff-2026-12/README.md)) or its closeout round. Figures and design choices marked [ours] are our own reasoning or arithmetic and have not been tested.

## Context

ADR 0002 says what is kept for each paper: the PDF and its page images (source layer), the text layer and a structured transcription per page (evidence layer), and the hand-kept graph and notes on top (knowledge layer). The bake-off chose the transcription model and the way of searching. Neither says how a paper gets from Hector's downloads folder into those layers, or what happens to the papers already there when something improves.

What exists today was made by hand, once: 45 PDFs in project files, one text file per paper, and a set of parsed pages left over from the bake-off. Fifty-two more papers are on the download list and the list will keep growing.

Three things the bake-off measured shape this design:

1. **Reading is cheap, so re-reading everything is the upgrade path.** MinerU2.5-Pro parsed all 1,319 pages in 462 seconds on one rented GPU with no failed page [measured]. At $1.09 an hour that is about 15 cents of GPU time; with set-up, well under a dollar for the whole library [ours]. Ten times as many papers would be about 80 minutes [ours].
2. **Automatic indexes were expensive and no better.** The graph index took about two GPU-hours and three million generated tokens for the same papers and scored lower with more unsupported statements [measured].
3. **Three kinds of mistake appeared that storage can help prevent** [measured]: a reader error flowing into answers (the CKKS rounding bracket); the right paper in the wrong version (52 ms in the conference paper answered as 13 ms from the journal version); and a missed search reported as "the paper does not say".

## The whole pipeline on one page

```mermaid
flowchart TD
    H[Hector drops PDFs in the inbox] --> I[1 Intake: hash, skip duplicates, spot new versions]
    I --> R[2 Render page images]
    I --> T[3 Extract the PDF text layer]
    R --> M[4 Read: MinerU on a GPU, minutes, once per paper]
    M --> C[5 Check: no model. Flags pages to look at]
    T --> C
    C --> X[6 Add pages to the keyword index]
    X --> P[7 Report to the Teacher thread]
    subgraph Library on disk
      S[(Source: PDF + page images)]
      E[(Evidence: text layer + MinerU pages + flags)]
      K[(Keyword index, rebuildable)]
    end
    R --> S
    M --> E
    T --> E
    X --> K
    Q[Hector asks the Teacher a question] --> A[Claude searches by keyword, reads pages]
    K --> A
    E --> A
    A --> V[Before anything is recorded: compare with the page image]
    S --> V
    V --> N[Answer or note, citing paper, version and page]
```

In words. **Adding papers** is a batch job that uses no Claude tokens: ordinary code plus a small open reading model on a GPU for a few minutes. **Asking questions** uses Claude and no GPU: Claude searches the stored pages by keyword, reads the ones it needs, and checks what it copies against the page image. The two halves meet only at the files on disk.

## Decision

### 1. Who does what: a small model on a GPU reads, Claude answers

| Job | Done by | How often |
| --- | --- | --- |
| Turn page images into text, equations and tables | MinerU2.5-Pro, a 1.2-billion-parameter model, on a GPU (a RunPod machine rented for minutes, or Hector's own card if test T5 passes) | Once per paper, and once more for every paper when the reader is upgraded |
| Search, read pages, check against the image, answer, write notes | Claude, in the Teacher's threads, using the search and read tools below | Every question |
| Hash, render, extract the text layer, check, index | Ordinary code, no model | Every ingest |

The small local answering model in the first round was a stand-in so that all seven candidates could be compared on equal terms. It is not part of the pipeline. In the closeout round Claude, given the same three search tools, answered 50 of 50 questions correctly where the stand-in had managed 16 of 25 [measured]. Nothing in the pipeline calls a paid model API: the reader runs on open weights (Apache 2.0 on its model page, stored copy of 2026-12-09), and the answering model is the one Hector already talks to.

Claude is deliberately not the reader. A general vision model was the fourth-best reader in stage 1, was the slowest by two orders of magnitude, and "repaired" a typo that is in the paper [measured, for Qwen3-VL-8B; Claude was not tested as a bulk reader]. Claude looking at one page image remains the checking step of ADR 0002 rule 1.

**Which Claude model does what** [measured in the closeout round, 50 questions]:

| Arrangement | Correct | Tokens per question | Use |
| --- | --- | --- | --- |
| The strong model searches and reads | 50 | about 45,000 for a first question, about 15,500 for each further one in the same thread | The default. Simplest, and nothing is handed between models. |
| A cheap model finds pages, the strong model reads them | 50 | about 12,000 strong plus about 17,000 cheap | Optional. Use it in a long Teacher conversation, so that the searching stays out of the Teacher's own context and only the pages that mattered come back. The token saving on the strong model is modest. |
| A cheap model searches, reads and answers | 48 | about 17,600 cheap | Not for anything that will be recorded. Its misses were a false "the paper does not say" and a rounding symbol copied wrongly from the transcription. Acceptable for "which papers mention X" look-ups. |

The rule that follows: **a cheap model may find; the strong model reads and answers; nothing is recorded without the page-image check.** No Claude model of either size is used for ingestion.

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
| 5. Check | No model. Page counts agree across layers; no empty page; no runaway repetition (two readers looped in stage 1, MinerU did not [measured]); flags as described under "What the check stage flags". | CPU |
| 6. Index | Add the new pages to the search index. | CPU |
| 7. Report | A short list for the Teacher thread: what arrived, what was flagged, what is a new version of something already cited. | CPU |

Stage 4 talks to a MinerU server at an address given in a setting. Whether that server is a RunPod machine started for the batch and deleted after it, or Hector's own card, is a setting and not a design change. For a RunPod batch the pipeline starts the machine, waits, parses, copies the results back, deletes the machine and confirms the deletion, using the helper already in `tools/bakeoff/rp.py`. Expected cost for a batch of ten papers: under 50 cents, nearly all of it machine start-up [ours].

**What the check stage flags** (settled by T2). On 30 new pages MinerU got about 9% of hard-page items wrong [measured], in a few recognisable ways. The check stage writes these flags into each page's record, and the read-page tool shows them:

- *Strings in the text layer that are missing from the transcription* (runs of four or more letters and digits). This caught all three long constants in which MinerU had changed or dropped a digit, at a cost of about 1.5 reported strings per page, most of them noise [measured].
- *Has a figure.* MinerU does not transcribe text inside figures [measured: 8 of 8 items on one page]. Read the figure from the page image.
- *Has an algorithm box.* MinerU writes these as plain text, so subscripts and superscripts can come out flat [measured: 6 items on one page].
- *Contains a floor or ceiling bracket.* It may be a nearest-integer bracket ⌊·⌉ on the page; every vision reader tested gets this wrong [measured in both rounds].
- *Contains □.* It may be ⊡ on the page [measured in both rounds].

A second reader's transcription is **not** stored in the first version. Comparing MinerU with the runner-up could have flagged at most 71% of MinerU's misses, with more false alarms than real ones (67 against 41) [measured]. The folder layout leaves room to add one later.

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

**No embedding index in the first version** (settled by T3). With Claude answering, keyword search and reading found the answer to every one of the 45 questions that had one, so a vector search as a second finder had nothing to add; answering from retrieved passages scored 28 of 50 [measured]. If an embedding index is wanted later it is one more disposable file in `index/`, and what it returns is a pointer to a page that still has to be read (ADR 0002, Amendment 1, A4). The trigger for looking again is under "When to look again".

**Rule 4 of ADR 0002 is closed (closeout T4):** no model-written graph, summary or description is stored anywhere in the library. RAG-Anything with its equation pass scored 30 of 50 with Claude answering, against 50 for keyword search and reading.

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
| Adopt PaperQA2 or RAG-Anything as the whole pipeline | Both bundle ingestion, storage and answering. Both scored below keyword search with more unsupported statements [measured: PaperQA2 with a small model; RAG-Anything with its equation pass over 30 of 45 papers scored 26 of 50 with a small model and 30 of 50 with Claude answering]. Both keep their own storage format, which would make the library theirs and not ours. Either can still be pointed at `evidence/` later as an extra tool. |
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
- Where the reader runs day to day (RunPod or Hector's own 8 GB card). The design is the same either way. Not measured on the 8 GB card. A rough guess is 20 to 60 minutes for today's 1,319 pages with the vLLM server under WSL, against 8 minutes on the rented 48 GB card [guess, unmeasured]. For a batch of a few new papers either is a few minutes. The test is to run the 30 closeout pages on the card, time them, and compare the output with the RunPod output file by file; it needs a session on Hector's PC and can be done whenever he wants.
- How titles, authors and years get into the manifest. The working agreement rules out writing them from memory. Proposed: taken from the knowledge graph when the paper is already listed there, otherwise left empty for the Teacher thread to fill from the paper's own first page.
- Changes to the ontology for page and version citations. Left to the Teacher thread, as in ADR 0002.

## Not verified

- No part of this pipeline has been built or run. The stage timings are the bake-off's, which rendered and parsed the same 45 papers by script.
- That MinerU2.5-Pro runs on an 8 GB card with the same output, and how fast.
- That the flags in the check stage are worth their noise in daily use. They were chosen from 68 known misses on 40 pages.
- The licence of the MinerU helper package the bake-off scripts use (`mineru-vl-utils`). The model page read states Apache 2.0 for the model and gives no licence for the package.
- SQLite full-text search on pages full of LaTeX. The exact-match tool exists because ranked keyword search is expected to be weak on symbols [ours].
- Behaviour above a few thousand pages.

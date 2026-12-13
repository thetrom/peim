# ADR 0001: Keep the knowledge base as a small knowledge graph with an ontology

- **Status:** Accepted 2026-12-13. Hector can veto.
- **Decided by:** Claude, at Hector's request ("invest in a knowledge graph and ontology system so we are properly grounded").

## Context

The first knowledge base was sixteen paper notes and a hand-written table. Hector judged it far too narrow: the Teacher must be an expert on the whole of homomorphic encryption and its use across privacy-enhancing technologies. Widening it to 190 sources raised three problems a flat list cannot solve.

1. **Grounding has levels.** A paper read in full, a paper known from its abstract, and a paper known only by its title are different kinds of knowledge. The working agreement says no guessing. The Teacher has to be able to say which level any claim rests on.
2. **The field is a web, not a list.** TFHE builds on FHEW, which builds on GSW. CKKS bootstrapping is used by NEXUS. The Li-Micciancio attack is repaired by a differential-privacy paper. Those links are the expertise.
3. **Words drift.** Papers say CGGI, TFHE, DM, FHEW, HEAAN, CKKS, semi-honest, passive. The glossary fixes our words; something has to tie the papers' words to them.

## Decision

Keep three hand-edited files in `knowledge/graph/` as the single source of truth, and generate the human-readable indexes from them.

| File | Holds |
| --- | --- |
| `ontology.yaml` | The allowed kinds of node, the four grounding levels, the layers, and the twelve kinds of link between papers and concepts. |
| `concepts.yaml` | One entry per concept: a plain-language explanation, the sources it rests on, other names for it, its glossary term if it has one, and broader or related concepts. |
| `papers.yaml` | One entry per source: citation, link, layer, tier (survey, landmark, recent), grounding level, a one-line contribution, and typed links to concepts and to other papers. |

`tools/build_knowledge.py` checks the files against the ontology and writes `knowledge/INDEX.md` (every source, by layer) and `knowledge/CONCEPTS.md` (every concept, with the papers linked to it). It refuses to build if a link points at something that does not exist, if a paper marked `note` has no note file, or if a link between two papers does not say where it came from. `python tools/build_knowledge.py about <id>` prints everything known about one concept or paper.

Rules that follow:

- A source enters the graph only after its own page, or a catalogue entry for it, has been read. Its grounding level records which.
- A paper note is written only when a source is read beyond its abstract. The graph entry is the abstract-level record.
- A link between two papers carries a basis: the abstract says so, a survey says so, or it is our own reading.
- The narrative documents (`FIELD-MAP.md`, `SYLLABUS.md`) are written by hand and cite the graph's grounding levels as tags.

## Why this shape

- **Typed concept links follow an existing standard.** `broader` and `related` between concepts are taken from SKOS, the W3C recommendation for thesauri and taxonomies, where `skos:broader` asserts that one concept is more general than another and `skos:related` asserts an associative link (W3C, "SKOS Simple Knowledge Organization System Reference", Recommendation, 18 August 2009, https://www.w3.org/TR/skos-reference/; first 100,000 characters read).
- **Typed links between papers are an established idea.** CiTO, the Citation Typing Ontology, exists to say why one paper cites another (Shotton, "CiTO, the Citation Typing Ontology", Journal of Biomedical Semantics, 2010, https://pmc.ncbi.nlm.nih.gov/articles/PMC2903725; seen in a search listing only, not read). Our relation names are our own and are not mapped to CiTO's.
- **Research knowledge as a graph is an established idea.** The Open Research Knowledge Graph argues that research communication "still depends entirely on documents", which makes it hard for software to process (Jaradeh et al., arXiv:1901.10816, 2019; abstract read).
- **Graphs address a known weakness of language models, and have a known cost.** Language models "often fall short at capturing and accessing factual knowledge"; knowledge graphs store facts explicitly and make results more interpretable; but they "are hard to build and constantly change" (Pan et al., "Unifying Large Language Models and Knowledge Graphs: A Roadmap", arXiv:2306.08302, IEEE TKDE 2024 by its DOI; abstract read). That cost is why this one is kept small and hand-checked.

## Alternatives considered

| Alternative | Why not now |
| --- | --- |
| Keep the flat table in `knowledge/README.md` | Cannot express links or grounding levels, and does not scale past a few dozen rows. |
| A graph database (Neo4j or similar) | Needs a running service, and its contents would not be readable or reviewable in the repo. The working agreement says everything lives in the repo. |
| RDF or OWL with a triple store | The standard way, and the most expressive. Too heavy for 190 nodes kept by hand, and unreadable for Hector. The YAML uses the same ideas (typed nodes, typed edges, SKOS relations) and could be exported to RDF later. |
| Have a model extract the graph automatically from papers | Automatic extraction guesses. The rule here is that a person or a Teacher session reads the source and records what it read. |
| A hosted tool (ORKG, Zotero, Obsidian) | Splits the knowledge across two homes. Could be fed from the YAML later. |

## Consequences

- Adding a source is a deliberate act: an entry in `papers.yaml`, a rebuild, and a note if it was read in depth.
- The Teacher can answer "how do you know?" for any claim by its grounding level.
- The graph will be wrong in places. Links marked `ours` are the likeliest. When a paper is read properly, its links are corrected and their basis upgraded.
- Two-way door. The YAML can be converted to another format with a short script if this outgrows files.

## Not decided here

Embedding-based search over the notes, automatic refresh from arXiv or ePrint, and any visual browser for the graph. Revisit when the hand-kept version hurts.

"""Writes docs/research/bakeoff-2026-12/stage2-scores.md from the hand scores (scores.py in project files)."""
import sys, json, os
sys.path.insert(0, os.environ.get("S2_SCORES", "/mnt/project-files/bakeoff/stage2/scores"))
from scores import S
HERE = os.path.dirname(os.path.abspath(__file__))
Q = json.load(open(os.path.join(HERE, "questions.json")))
NAMES = {"keyword": "Keyword search + reading", "vector": "Vector search", "hybrid": "Keyword + vector", "paperqa2": "PaperQA2",
         "lightrag": "LightRAG", "raganything": "RAG-Anything (tables only)", "graph": "Hand-kept graph"}
C = [c for c in NAMES if all(c in S[q["id"]] for q in Q)]
def summary():
    rows = ["| Candidate | Correct of 25 | Cites the right page | Unsupported statements | \"Not found\" |", "| --- | --- | --- | --- | --- |"]
    for c in sorted(C, key=lambda c: -sum(S[q][c][0] for q in S)):
        v = [S[q["id"]][c] for q in Q]
        rows.append(f"| {NAMES[c]} | {sum(x[0] for x in v):g} | {sum(x[1] for x in v)} | {sum(x[2] for x in v)} | {sum(1 for x in v if x[0] == 0 and x[2] == 0)} |")
    return "\n".join(rows)
if __name__ == "__main__":
    out = ["# Stage 2 hand scores", "", "Scored by hand on 2026-12-14, one scorer, one pass. Per answer: correct (1, 0.5, 0) / cites a page where the answer is (1, 0) / wrong or unsupported statements. The last column of the summary counts answers scored 0 with nothing unsupported, which are mostly plain \"not found\".", "", summary(), ""]
    kinds = {}
    for q in Q: kinds.setdefault(q["kind"], []).append(q["id"])
    out += ["## Correct by question type", "", "| Candidate | " + " | ".join(f"{k} ({len(v)})" for k, v in kinds.items()) + " |", "| --- |" + " --- |" * len(kinds)]
    for c in C: out.append(f"| {NAMES[c]} | " + " | ".join(f"{sum(S[i][c][0] for i in v):g}" for v in kinds.values()) + " |")
    out += ["", "## Per question", ""]
    for q in Q:
        out += [f"### {q['id']} ({q['kind']})", "", f"**Question.** {q['q']}", "", f"**Checked answer.** {q['a']} Source: " + ", ".join(f"{p} p. {n}" for p, n in q["src"]) + ".", "", "| Candidate | Correct | Page | Unsupported | Note |", "| --- | --- | --- | --- | --- |"]
        for c in C:
            a, b, u, n = S[q["id"]][c]; out.append(f"| {NAMES[c]} | {a:g} | {b} | {u} | {n} |")
        out.append("")
    open(os.path.join(HERE, "../../../docs/research/bakeoff-2026-12/stage2-scores.md"), "w").write("\n".join(out))
    print(summary())

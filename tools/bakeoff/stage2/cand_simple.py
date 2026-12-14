"""Candidates: vector search, hybrid (BM25 + vector), and the two file-reading agents (parsed pages, hand-kept graph).
Usage: cand_simple.py vector|hybrid|keyword|graph"""
import sys, os, re, json, glob, asyncio, pickle
import numpy as np
from rank_bm25 import BM25Okapi
import common as C

K = 8
def tok(s): return re.findall(r"[a-z0-9]+", s.lower())

async def build_index():
    cache = "/tmp/s2/chunks.pkl"
    if os.path.exists(cache): return pickle.load(open(cache, "rb"))
    ch = C.chunks(C.pages()); print(len(ch), "chunks", flush=True)
    parts = [ch[i:i + 256] for i in range(0, len(ch), 256)]
    embs = await asyncio.gather(*[C.embed([c[3] for c in p]) for p in parts])
    E = np.array([e for p in embs for e in p], dtype=np.float32); E /= np.linalg.norm(E, axis=1, keepdims=True)
    pickle.dump((ch, E), open(cache, "wb")); return ch, E

async def retrieval(mode):
    ch, E = await build_index(); bm = BM25Okapi([tok(c[3]) for c in ch])
    async def fn(q):
        qe = np.array((await C.embed([q], query=True))[0], dtype=np.float32); qe /= np.linalg.norm(qe)
        vrank = list(np.argsort(-(E @ qe))[:50])
        if mode == "vector": top = vrank[:K]
        else:
            brank = list(np.argsort(-bm.get_scores(tok(q)))[:50]); s = {}
            for r in (vrank, brank):
                for i, j in enumerate(r): s[j] = s.get(j, 0) + 1 / (60 + i)
            top = sorted(s, key=lambda j: -s[j])[:K]
        ans = await C.answer_from(q, [(ch[j][0], ch[j][3]) for j in top])
        return {"answer": ans, "retrieved": [ch[j][0] for j in top]}
    await C.run_all(mode, fn)

AGENT = (C.RULES + "\n\nYou have no sources yet. You work in steps. In each step reply with one JSON object and nothing else:\n"
         '{"tool":"search","words":"<a few keywords>"} ranks the documents by how well they match the keywords (BM25) and shows the ten best with one matching line each;\n'
         '{"tool":"grep","pattern":"<Python regular expression, case-insensitive>"} lists lines that match exactly, with the document they are in;\n'
         '{"tool":"read","doc":"<document id exactly as listed>"} returns that document;\n'
         '{"tool":"answer","text":"<final answer with citations>"} ends.\n'
         "Search results only show one line: always read a document before you answer from it, and read the neighbouring page if the answer may continue there. "
         "If a search does not show what you need, change the keywords. You have at most 12 steps.")

async def agent(docs, listing, q, bm=None, ids=None):
    msgs = [{"role": "system", "content": AGENT + "\n\n" + listing}, {"role": "user", "content": "Question: " + q}]; trace = []
    for step in range(12):
        while sum(len(m["content"]) for m in msgs) > 50000:  # stay inside the model's context: drop the oldest tool output
            k = next(i for i, m in enumerate(msgs[2:], 2) if m["role"] == "user" and len(m["content"]) > 200)
            msgs[k]["content"] = msgs[k]["content"][:150] + " ...[earlier output dropped to save space]"
        raw = await C.chat(msgs, max_tokens=700, json_mode=True); msgs.append({"role": "assistant", "content": raw})
        try: a = json.loads(raw)
        except Exception: msgs.append({"role": "user", "content": "That was not valid JSON. Reply with one JSON object."}); continue
        t = a.get("tool")
        if t == "answer": return {"answer": str(a.get("text", "")), "trace": trace}
        if t == "search":
            w = str(a.get("words", a.get("pattern", ""))); trace.append("search " + w); qt = tok(w); sc = bm.get_scores(qt); hits = []
            for j in np.argsort(-sc)[:10]:
                if sc[j] <= 0: break
                best = max(docs[ids[j]].splitlines() or [""], key=lambda l: len(set(tok(l)) & set(qt)) * 1000 - len(l) / 1000)
                hits.append(f"{ids[j]}: {best[:260]}")
            obs = "\n".join(hits) or "No document matches these keywords."
        elif t == "grep":
            pat = str(a.get("pattern", "")); trace.append("grep " + pat)
            try: rx = re.compile(pat, re.I)
            except re.error as e: msgs.append({"role": "user", "content": f"Bad pattern: {e}"}); continue
            hits = []; per = {}
            for d, txt in docs.items():
                for line in txt.splitlines():
                    if rx.search(line):
                        per[d] = per.get(d, 0) + 1
                        if per[d] <= 2: m = rx.search(line); s = max(0, m.start() - 110); hits.append(f"{d}: ...{line[s:m.end() + 110]}...")
            head = f"{sum(per.values())} matching lines in {len(per)} documents."
            if len(hits) > 30: head += " Showing the first 30; narrow the pattern to see others."
            obs = head + "\n" + "\n".join(hits[:30])
        elif t == "read":
            d = str(a.get("doc", "")).strip().strip("[]"); trace.append("read " + d)
            obs = docs.get(d)
            obs = f"=== [{d}] ===\n{obs[:9000]}" if obs else "No such document. Use an id exactly as it appears in search results."
        else: obs = 'Unknown tool. Use "search", "grep", "read" or "answer".'
        if step == 10: obs += "\n\nYou have one step left: answer now."
        msgs.append({"role": "user", "content": obs})
    return {"answer": "", "trace": trace, "error": "no answer after 12 steps"}

def bm_of(docs):
    ids = list(docs); return BM25Okapi([tok(docs[i]) for i in ids]), ids

async def keyword():
    pg = C.pages(); docs = {f"{p} p.{n}": t for (p, n), t in pg.items()}
    listing = "The documents are the pages of 45 papers. A document id is the paper id and a page, for example '2016-421 p.12'. Papers:\n" + \
              "\n".join(f"{p}: {t}" for p, t in C.titles(pg).items())
    bm, ids = bm_of(docs)
    await C.run_all("keyword", lambda q: agent(docs, listing, q, bm, ids))

async def graph():
    root = os.environ.get("S2_KNOWLEDGE", os.path.join(C.HERE, "../../../knowledge")); docs = {}
    for f in sorted(glob.glob(root + "/graph/*.yaml") + glob.glob(root + "/notes/*.md") + glob.glob(root + "/*.md")):
        if os.path.basename(f).startswith("_"): continue
        lines = open(f).read().splitlines(); rel = os.path.relpath(f, root)
        for i in range(0, len(lines), 150): docs[f"{rel}:{i + 1}"] = "\n".join(lines[i:i + 150])
    listing = ("The documents are the project's hand-kept knowledge files: a YAML graph of papers and concepts, and reading notes. "
               "A document id is a file and its first line, for example 'graph/papers.yaml:151'. Cite the paper and the page if the notes record one; "
               "otherwise cite the knowledge file.\nFiles: " + ", ".join(sorted({d.split(':')[0] for d in docs})))
    bm, ids = bm_of(docs)
    await C.run_all("graph", lambda q: agent(docs, listing, q, bm, ids))

if __name__ == "__main__":
    m = sys.argv[1]
    asyncio.run({"vector": lambda: retrieval("vector"), "hybrid": lambda: retrieval("hybrid"), "keyword": keyword, "graph": graph}[m]())

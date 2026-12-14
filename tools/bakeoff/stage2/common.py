"""Shared pieces for the stage 2 candidates: the parsed corpus, the model client, the answer prompt."""
import os, glob, json, re, asyncio
from openai import AsyncOpenAI
BASE = os.environ.get("S2_BASE", "http://127.0.0.1:9000/v1"); KEY = "local"
PARSED = os.environ.get("S2_PARSED", "/mnt/project-files/bakeoff/stage2/parsed")
OUT = os.environ.get("S2_OUT", "/mnt/project-files/bakeoff/stage2/answers")
HERE = os.path.dirname(os.path.abspath(__file__))
client = AsyncOpenAI(base_url=BASE, api_key=KEY, timeout=600, max_retries=3)

RULES = ("You answer questions about cryptography papers using only the sources you are given or retrieve. "
         "Be brief: at most five sentences. Give numbers and formulas exactly as the source writes them. "
         "After each claim cite the paper id and page in the form [2016-421 p.12]. "
         "If the sources do not contain the answer, say 'Not found in the sources.' Do not use outside knowledge.")

def questions(): return json.load(open(os.path.join(HERE, "questions.json")))

def pages():
    """{(paper, page): markdown}"""
    d = {}
    for f in sorted(glob.glob(PARSED + "/*/p*.md")):
        d[(f.split("/")[-2], int(os.path.basename(f)[1:-3]))] = open(f).read()
    return d

def titles(pg):
    t = {}
    for (paper, n), txt in sorted(pg.items()):
        if n == 1:
            lines = [l.strip("# ").strip() for l in txt.splitlines() if l.strip()]
            t[paper] = " ".join(lines[:2])[:110] if lines else paper
    return t

def chunks(pg, size=1800):
    """Split each page at paragraph breaks into pieces of about `size` characters. Returns [(id, paper, page, text)]."""
    out = []
    for (paper, n), txt in sorted(pg.items()):
        paras = [p for p in re.split(r"\n\s*\n", txt) if p.strip()]; cur = ""; k = 0
        for p in paras + [None]:
            if p is None or (cur and len(cur) + len(p) > size):
                if cur.strip():
                    out.append((f"{paper} p.{n}" + ("" if k == 0 else f" ({chr(97 + k)})"), paper, n, cur.strip())); k += 1
                cur = ""
            if p is not None:
                while len(p) > 2 * size:  # very long table or paragraph
                    out.append((f"{paper} p.{n}" + ("" if k == 0 else f" ({chr(97 + k)})"), paper, n, p[:2 * size])); k += 1; p = p[2 * size:]
                cur += p + "\n\n"
    return out

async def chat(messages, max_tokens=900, json_mode=False, temperature=0.0):
    kw = {"response_format": {"type": "json_object"}} if json_mode else {}
    r = await client.chat.completions.create(model="qwen", messages=messages, max_tokens=max_tokens, temperature=temperature, **kw)
    return r.choices[0].message.content or ""

async def embed(texts, query=False):
    if query: texts = ["Instruct: Given a question about cryptography papers, retrieve passages that answer it\nQuery: " + t for t in texts]
    out = []
    for i in range(0, len(texts), 32):
        r = await client.embeddings.create(model="embed", input=texts[i:i + 32]); out += [d.embedding for d in r.data]
    return out

async def answer_from(question, passages):
    """passages: [(label, text)]. One call, the same prompt for every retrieval candidate."""
    src = "\n\n".join(f"=== Source [{lab}] ===\n{txt}" for lab, txt in passages)
    return await chat([{"role": "system", "content": RULES}, {"role": "user", "content": f"{src}\n\nQuestion: {question}"}])

def save(name, results):
    os.makedirs(OUT, exist_ok=True); json.dump(results, open(f"{OUT}/{name}.json", "w"), ensure_ascii=False, indent=1)
    print("saved", name, len(results), flush=True)

async def run_all(name, fn, conc=5):
    """fn(question_text) -> {"answer": str, ...}. Runs the 25 questions and saves them."""
    sem = asyncio.Semaphore(int(os.environ.get("S2_CONC", conc))); res = {}
    async def one(q):
        async with sem:
            try: res[q["id"]] = await fn(q["q"])
            except Exception as e: res[q["id"]] = {"answer": "", "error": repr(e)[:500]}
            print(name, q["id"], "ok" if res[q["id"]].get("answer") else "EMPTY " + res[q["id"]].get("error", ""), flush=True)
    only = os.environ.get("S2_ONLY")  # comma list of question ids: rerun just these and merge into the saved file
    qs = [q for q in questions() if not only or q["id"] in only.split(",")]
    await asyncio.gather(*[one(q) for q in qs])
    if only: res = {**json.load(open(f"{OUT}/{name}.json")), **res}
    save(name, {q["id"]: res[q["id"]] for q in questions()})

"""Candidates: LightRAG and RAG-Anything, each building its own graph index with the same answering and embedding models.
Usage: cand_lightrag.py lightrag index|ask   or   cand_lightrag.py raganything index|ask"""
import os, sys, json, glob, asyncio
os.environ["LLM_TIMEOUT"] = "1200"; os.environ["OPENAI_API_KEY"] = "local"; os.environ["OPENAI_API_BASE"] = os.environ["OPENAI_BASE_URL"] = "http://127.0.0.1:9000/v1"
import numpy as np
import common as C
from lightrag import LightRAG, QueryParam
from lightrag.llm.openai import openai_complete_if_cache
from lightrag.utils import EmbeddingFunc
from lightrag.kg.shared_storage import initialize_pipeline_status

async def llm(prompt, system_prompt=None, history_messages=[], **kw):
    kw.pop("keyword_extraction", None); kw.pop("hashing_kv", None)
    return await openai_complete_if_cache("qwen", prompt, system_prompt=system_prompt, history_messages=history_messages,
                                          base_url=C.BASE, api_key="local", **kw)
async def emb(texts): return np.array(await C.embed(list(texts)), dtype=np.float32)
EMB = EmbeddingFunc(embedding_dim=1024, max_token_size=8000, func=emb)
# the answering model is served with a 24,000-token context, so the retrieved context is capped below LightRAG's default 30,000
QP = dict(max_total_tokens=16000, max_entity_tokens=4000, max_relation_tokens=5000)
USER = "Be brief: at most five sentences. Give numbers and formulas exactly as the source writes them. After each claim cite the paper id and page in the form [2016-421 p.12]. If the sources do not contain the answer, say 'Not found in the sources.'"

# LightRAG's default file storage rewrites every index file (tens of MB of JSON) after each document. With 1,318 page
# documents that single-threaded rewriting became the bottleneck, so saves are limited to one per SAVE_EVERY seconds
# per store while indexing, with a full save at the end. Retrieval behaviour is unchanged.
import time
SAVE_EVERY = float(os.environ.get("LR_SAVE_EVERY", "240")); THROTTLE = {"on": False}; _last = {}
def _throttle(cls):
    orig = cls.index_done_callback
    async def cb(self, *a, **k):
        if THROTTLE["on"] and time.time() - _last.get(id(self), 0) < SAVE_EVERY: return True
        _last[id(self)] = time.time(); return await orig(self, *a, **k)
    cls.index_done_callback = cb
from lightrag.kg.nano_vector_db_impl import NanoVectorDBStorage
from lightrag.kg.networkx_impl import NetworkXStorage
from lightrag.kg.json_kv_impl import JsonKVStorage
from lightrag.kg.json_doc_status_impl import JsonDocStatusStorage
for _c in (NanoVectorDBStorage, NetworkXStorage, JsonKVStorage, JsonDocStatusStorage): _throttle(_c)

async def make(wd):
    rag = LightRAG(working_dir=wd, llm_model_func=llm, embedding_func=EMB, llm_model_max_async=int(os.environ.get("LR_ASYNC", "72")), embedding_func_max_async=32, embedding_batch_num=64, entity_extract_max_gleaning=0, force_llm_summary_on_merge=40,
                   max_parallel_insert=int(os.environ.get("LR_DOCS", "48")), enable_llm_cache=True)
    await rag.initialize_storages(); await initialize_pipeline_status(); return rag

async def lightrag(op):
    rag = await make("/tmp/s2/lightrag")
    if op == "index":
        pg = C.pages(); keys = sorted(pg)
        texts = [f"[{p} p.{n}]\n{pg[(p, n)]}" for p, n in keys if pg[(p, n)].strip()]
        names = [f"{p} p.{n}" for p, n in keys if pg[(p, n)].strip()]
        THROTTLE["on"] = True; _last.update({id(st): time.time() for st in vars(rag).values() if hasattr(st, "index_done_callback")})
        await rag.ainsert(texts, ids=names, file_paths=names)
        THROTTLE["on"] = False; await rag._insert_done(); print("INDEXDONE", flush=True); return
    async def fn(q):
        a = await rag.aquery(q, param=QueryParam(mode="mix", user_prompt=USER, **QP)); return {"answer": a}
    await C.run_all("lightrag", fn, conc=4)

def content_list(paper):
    """Turn MinerU's per-page blocks into RAG-Anything's content list (text, table and equation items with page numbers)."""
    cl = []
    for f in sorted(glob.glob(f"{C.PARSED}/{paper}/p*.json")):
        n = int(os.path.basename(f)[1:-5]); cl.append({"type": "text", "text": f"[{paper} p.{n}]", "page_idx": n - 1})
        for b in json.load(open(f)):
            t, c = b.get("type"), (b.get("content") or "")
            if not c.strip() or t in ("header", "footer", "page_number"): continue
            if t == "table": cl.append({"type": "table", "table_body": c, "table_caption": [f"Table on {paper} p.{n}"], "table_footnote": [], "page_idx": n - 1})
            elif t == "equation": cl.append({"type": "equation", "latex": c, "text": f"Equation on {paper} p.{n}", "page_idx": n - 1})
            else: cl.append({"type": "text", "text": c, "page_idx": n - 1})
    return cl

async def raganything(op):
    """RAG-Anything on top of a copy of the LightRAG text index (cp -r lightrag raganything first): it adds what RAG-Anything
    adds, an LLM description and graph entities for every table and equation. Images are left out (text-only answering model).
    The pages are already parsed, so its own parser check is bypassed."""
    from raganything import RAGAnything, RAGAnythingConfig
    EQ = os.environ.get("RA_EQUATIONS", "0") == "1"  # the equation pass (1,857 items) did not fit the budget; see the research note
    cfg = RAGAnythingConfig(working_dir="/tmp/s2/raganything", enable_image_processing=False, enable_table_processing=True, enable_equation_processing=EQ)
    lr = await make("/tmp/s2/raganything")
    rag = RAGAnything(config=cfg, lightrag=lr, llm_model_func=llm, embedding_func=EMB)
    type(rag.doc_parser).check_installation = lambda self: True
    # RAG-Anything 1.4.4's last-resort JSON parser uses a regex that can backtrack without end on a model reply
    # (it hung the table pass at 100% CPU). Same fields, linear-time pattern.
    import re, raganything.modalprocessors as MP
    def safe_fields(self, response):
        def f(key):
            m = re.search(r'"%s":\s*"((?:[^"\\]|\\.)*)"' % key, response, re.DOTALL); return m.group(1) if m else ""
        d = f("detailed_description") or response[:3000]
        return {"detailed_description": d, "entity_info": {"entity_name": f("entity_name") or f"entity_{MP.compute_mdhash_id(response)}",
                "entity_type": f("entity_type") or "unknown", "summary": f("summary") or d[:100]}}
    MP.BaseModalProcessor._extract_fields_with_regex = safe_fields
    if op == "index":
        papers = sorted(os.path.basename(d) for d in glob.glob(C.PARSED + "/*"))
        sem = asyncio.Semaphore(int(os.environ.get("RA_PAR", "6")))
        async def one(p):
            async with sem:
                cl = [c for c in content_list(p) if c["type"] == "table" or (EQ and c["type"] == "equation")]
                if not cl: return
                try: await rag.insert_content_list(content_list=cl, file_path=f"{p}.pdf", doc_id=f"mm-{p}"); print("inserted", p, len(cl), flush=True)
                except Exception as e: print("INSERTERR", p, repr(e)[:300], flush=True)
        THROTTLE["on"] = True
        await asyncio.gather(*[one(p) for p in papers])
        THROTTLE["on"] = False; await lr._insert_done(); print("INDEXDONE", flush=True); return
    async def fn(q):
        a = await rag.aquery(q + "\n\n" + USER, mode="mix", **QP); return {"answer": a}
    await C.run_all("raganything", fn, conc=4)

if __name__ == "__main__":
    asyncio.run({"lightrag": lightrag, "raganything": raganything}[sys.argv[1]](sys.argv[2]))

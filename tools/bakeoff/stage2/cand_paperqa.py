"""Candidate: PaperQA2 (paper-qa) over the same page chunks, same answering and embedding models through the local router."""
import os, asyncio, pickle
os.environ["OPENAI_API_KEY"] = "local"; os.environ["OPENAI_API_BASE"] = os.environ["OPENAI_BASE_URL"] = "http://127.0.0.1:9000/v1"
import common as C
from paperqa import Docs, Settings, Doc, Text

def settings():
    cfg = {"model_list": [{"model_name": "openai/qwen", "litellm_params": {"model": "openai/qwen", "api_base": C.BASE, "api_key": "local", "temperature": 0, "max_tokens": 1200}}]}
    s = Settings(llm="openai/qwen", llm_config=cfg, summary_llm="openai/qwen", summary_llm_config=cfg, embedding="openai/embed",
                 embedding_config={"kwargs": {"api_base": C.BASE, "api_key": "local"}})
    s.answer.evidence_k = 10; s.answer.answer_max_sources = 5; s.answer.max_concurrent_requests = 5
    s.parsing.use_doc_details = False
    s.prompts.system = C.RULES  # same rules as the other candidates; PaperQA2's own evidence and answer prompts are kept
    return s

async def main():
    s = settings(); cache = "/tmp/s2/paperqa_docs.pkl"
    if os.path.exists(cache): docs = pickle.load(open(cache, "rb"))
    else:
        docs = Docs(); ch = C.chunks(C.pages()); by = {}
        for cid, paper, n, txt in ch: by.setdefault(paper, []).append((cid, txt))
        emb = s.get_embedding_model()
        for paper, items in by.items():
            doc = Doc(docname=paper, citation=f"ePrint {paper}", dockey=paper)
            texts = [Text(text=t, name=cid, doc=doc) for cid, t in items]
            vecs = await C.embed([t for _, t in items])
            for t, v in zip(texts, vecs): t.embedding = v
            await docs.aadd_texts(texts=texts, doc=doc, settings=s, embedding_model=emb)
            print("added", paper, len(texts), flush=True)
        pickle.dump(docs, open(cache, "wb"))
    async def fn(q):
        # the query must be embedded the same way as for the vector candidate
        sess = await docs.aquery(q, settings=s)
        return {"answer": sess.answer, "formatted": sess.formatted_answer, "contexts": [c.text.name for c in sess.contexts]}
    await C.run_all("paperqa2", fn, conc=3)
asyncio.run(main())

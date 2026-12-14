"""Local router: one OpenAI-style base URL (http://127.0.0.1:9000/v1) in front of the pod's two vLLM servers.
Chat goes to port 8000 (answering model, thinking switched off), embeddings to port 8002. Counts tokens.
Env: POD (pod id), POD_KEY (the vLLM api key)."""
import os, json, asyncio, aiohttp
from aiohttp import web
POD, KEY = os.environ["POD"], os.environ["POD_KEY"]
EMB = f"https://{POD}-8002.proxy.runpod.net/v1"
UPFILE = os.environ.get("UPSTREAMS", "/tmp/s2/upstreams.json")  # {"<pod id>": <parallel requests>}; re-read on every request
INFL = {}

async def acquire():
    """Pick the chat pod with the most spare capacity; wait if all are full."""
    while True:
        try: u = json.load(open(UPFILE))
        except Exception: u = {POD: 24}
        free = [(INFL.get(p, 0) / c, p) for p, c in u.items() if INFL.get(p, 0) < c]
        if free:
            p = min(free)[1]; INFL[p] = INFL.get(p, 0) + 1; return p
        await asyncio.sleep(0.05)
STAT = {"chat_calls": 0, "prompt_tokens": 0, "completion_tokens": 0, "emb_calls": 0}
esem = asyncio.Semaphore(32)

async def fwd(req, kind, path):
    body = await req.json()
    if kind == "chat":
        body["model"] = "qwen"; body.setdefault("chat_template_kwargs", {})["enable_thinking"] = False
        body.pop("stream_options", None); body.pop("stream", None)
        if body.get("max_tokens") is None and body.get("max_completion_tokens") is None: body["max_tokens"] = 3000
    else:
        body["model"] = "embed"; body.pop("dimensions", None)
        if isinstance(body.get("input"), list): body["input"] = [(x if isinstance(x, str) else str(x))[:12000] for x in body["input"]]
    for attempt in range(6):
        pod = await acquire() if kind == "chat" else None
        url = (f"https://{pod}-8000.proxy.runpod.net/v1" if pod else EMB) + path
        try:
            if not pod: await esem.acquire()
            if pod:  # stream from the pod and reassemble: the RunPod proxy cuts any response that takes over 100 s to start
                body["stream"] = True; body["stream_options"] = {"include_usage": True}
            async with req.app["s"].post(url, json=body, headers={"Authorization": "Bearer " + KEY},
                                         timeout=aiohttp.ClientTimeout(total=1500, sock_read=150)) as r:
                if r.status != 200:
                    raw = await r.read(); print("UPSTREAM", pod, r.status, raw[:200], flush=True)
                    if r.status >= 500 and attempt < 5: await asyncio.sleep(2 * (attempt + 1)); continue
                    return web.Response(body=raw, status=r.status, content_type="application/json")
                if not pod:
                    raw = await r.read(); STAT["emb_calls"] += 1
                    return web.Response(body=raw, status=200, content_type="application/json")
                text = []; fin = None; usage = {}; rid = "x"
                async for line in r.content:
                    line = line.decode("utf-8", "replace").strip()
                    if not line.startswith("data:") or line == "data: [DONE]": continue
                    d = json.loads(line[5:]); rid = d.get("id", rid)
                    if d.get("usage"): usage = d["usage"]
                    for ch in d.get("choices") or []:
                        if (ch.get("delta") or {}).get("content"): text.append(ch["delta"]["content"])
                        if ch.get("finish_reason"): fin = ch["finish_reason"]
                if fin is None: raise RuntimeError("stream ended early")
                STAT["chat_calls"] += 1; STAT["prompt_tokens"] += usage.get("prompt_tokens", 0); STAT["completion_tokens"] += usage.get("completion_tokens", 0)
                STAT[pod] = STAT.get(pod, 0) + 1
                return web.json_response({"id": rid, "object": "chat.completion", "created": 0, "model": "qwen", "usage": usage,
                                          "choices": [{"index": 0, "message": {"role": "assistant", "content": "".join(text)}, "finish_reason": fin}]})
        except Exception as e:
            print("RETRY", pod, repr(e)[:200], flush=True); await asyncio.sleep(2 * (attempt + 1))
        finally:
            if pod: INFL[pod] -= 1
            else: esem.release()
    return web.json_response({"error": "upstream failed"}, status=502)

async def chat(req): return await fwd(req, "chat", "/chat/completions")
async def emb(req): return await fwd(req, "emb", "/embeddings")
async def stat(req): return web.json_response(STAT)
async def models(req): return web.json_response({"object": "list", "data": [{"id": "qwen", "object": "model"}, {"id": "embed", "object": "model"}]})
async def start(app): app["s"] = aiohttp.ClientSession(connector=aiohttp.TCPConnector(limit=200), trust_env=True)
app = web.Application(client_max_size=64 * 2**20); app.on_startup.append(start)
app.add_routes([web.post("/v1/chat/completions", chat), web.post("/v1/embeddings", emb), web.get("/stat", stat), web.get("/v1/models", models)])
web.run_app(app, host="127.0.0.1", port=9000, print=None)

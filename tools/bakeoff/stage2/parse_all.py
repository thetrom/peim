"""Parse every rendered page with MinerU2.5-Pro through its vLLM server. Writes parsed/<paper>/pNNN.md and .json."""
import glob, os, json, time, asyncio, sys
from PIL import Image
from mineru_vl_utils import MinerUClient
from mineru_vl_utils.post_process import json2md
client = MinerUClient(backend="http-client", model_name="mineru", server_url="http://127.0.0.1:8011",
                      image_analysis=False, max_concurrency=64, use_tqdm=False, isolate_block_errors=True)
pages = sorted(glob.glob("/workspace/pages/*/*.png"))
def out(p):
    paper = p.split("/")[-2]; n = int(os.path.basename(p)[2:-4])
    return f"/workspace/parsed/{paper}/p{n:03d}"
todo = [p for p in pages if not os.path.exists(out(p) + ".md")]
print(len(pages), "pages,", len(todo), "to do", flush=True)
sem = asyncio.Semaphore(24); done = 0; t0 = time.time()
async def one(p):
    global done
    async with sem:
        o = out(p); os.makedirs(os.path.dirname(o), exist_ok=True)
        try:
            cl = await asyncio.wait_for(client.aio_two_step_extract(Image.open(p)), 900)
            json.dump(cl, open(o + ".json", "w"), ensure_ascii=False, default=str)
            open(o + ".md", "w").write(json2md(cl))
        except Exception as e:
            open(o + ".err", "w").write(repr(e)); print("ERR", p, repr(e)[:200], flush=True)
        done += 1
        if done % 25 == 0: print(done, round(time.time() - t0), "s", flush=True)
async def main():
    await asyncio.gather(*[one(p) for p in todo])
asyncio.run(main()); print("PARSEDONE", round(time.time() - t0), flush=True)

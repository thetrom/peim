import glob, os, time, json
from transformers import AutoProcessor, Qwen2VLForConditionalGeneration
from PIL import Image
from mineru_vl_utils import MinerUClient
from mineru_vl_utils.post_process import json2md
M = "opendatalab/MinerU2.5-Pro-2605-1.2B"
model = Qwen2VLForConditionalGeneration.from_pretrained(M, dtype="auto", device_map="auto")
proc = AutoProcessor.from_pretrained(M, use_fast=True)
client = MinerUClient(backend="transformers", model=model, processor=proc, image_analysis=False)
os.makedirs("/workspace/out/mineru", exist_ok=True); T = {}
for p in sorted(glob.glob("/workspace/s1/pages/*.png")):
    b = os.path.basename(p)[:-4]; t = time.time()
    cl = client.two_step_extract(Image.open(p))
    json.dump(cl, open(f"/workspace/out/mineru/{b}.json", "w"), ensure_ascii=False, indent=1, default=str)
    open(f"/workspace/out/mineru/{b}.md", "w").write(json2md(cl))
    T[b] = round(time.time() - t, 1); print(b, T[b], flush=True)
json.dump(T, open("/workspace/out/mineru/times.json", "w")); print("READERDONE")

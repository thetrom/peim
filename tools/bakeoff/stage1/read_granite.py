import glob, os, time, json, torch
from PIL import Image
from transformers import AutoModelForImageTextToText, AutoProcessor
from docling_core.transforms.deserializer.doclang import DocLangDocDeserializer
M = "ibm-granite/granite-docling-v2-2b"
proc = AutoProcessor.from_pretrained(M)
model = AutoModelForImageTextToText.from_pretrained(M, dtype=torch.bfloat16, device_map="cuda")
os.makedirs("/workspace/out/granite", exist_ok=True); T = {}
for p in sorted(glob.glob("/workspace/s1/pages/*.png")):
    b = os.path.basename(p)[:-4]; t = time.time()
    msgs = [{"role": "user", "content": [{"type": "image", "image": Image.open(p).convert("RGB")}, {"type": "text", "text": "<doclang>"}]}]
    inp = proc.apply_chat_template(msgs, add_generation_prompt=True, tokenize=True, return_dict=True, return_tensors="pt").to(model.device, dtype=torch.bfloat16)
    out = model.generate(**inp, max_new_tokens=16384, do_sample=False)
    dl = proc.decode(out[0, inp["input_ids"].shape[1]:], skip_special_tokens=False).removesuffix(proc.tokenizer.eos_token)
    open(f"/workspace/out/granite/{b}.doclang", "w").write(dl)
    try:
        open(f"/workspace/out/granite/{b}.md", "w").write(DocLangDocDeserializer().deserialize_str(dl).export_to_markdown())
    except Exception as e:
        print("export failed", b, repr(e)[:300])
    T[b] = round(time.time() - t, 1); print(b, T[b], flush=True)
json.dump(T, open("/workspace/out/granite/times.json", "w")); print("READERDONE")

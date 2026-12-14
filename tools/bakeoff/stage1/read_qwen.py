import glob, os, time, json, torch
from PIL import Image
from transformers import Qwen3VLForConditionalGeneration, AutoProcessor
M = "Qwen/Qwen3-VL-8B-Instruct"
PROMPT = ("Transcribe this page of a cryptography paper to Markdown, exactly as printed. "
          "Write every equation and mathematical symbol in LaTeX ($...$ inline, $$...$$ display). "
          "Write tables as Markdown or HTML tables with every cell. Keep algorithm boxes line by line. "
          "Do not correct, summarise, explain or leave anything out.")
model = Qwen3VLForConditionalGeneration.from_pretrained(M, dtype=torch.bfloat16, device_map="auto")
proc = AutoProcessor.from_pretrained(M)
os.makedirs("/workspace/out/qwen", exist_ok=True); T = {}
for p in sorted(glob.glob("/workspace/s1/pages/*.png")):
    b = os.path.basename(p)[:-4]; t = time.time()
    msgs = [{"role": "user", "content": [{"type": "image", "image": Image.open(p).convert("RGB")}, {"type": "text", "text": PROMPT}]}]
    inp = proc.apply_chat_template(msgs, tokenize=True, add_generation_prompt=True, return_dict=True, return_tensors="pt").to(model.device)
    out = model.generate(**inp, max_new_tokens=8192, do_sample=False)
    open(f"/workspace/out/qwen/{b}.md", "w").write(proc.decode(out[0, inp["input_ids"].shape[1]:], skip_special_tokens=True))
    T[b] = round(time.time() - t, 1); print(b, T[b], flush=True)
json.dump(T, open("/workspace/out/qwen/times.json", "w")); print("READERDONE")

import glob, os, time, json
from paddleocr import PaddleOCRVL
pipe = PaddleOCRVL(pipeline_version="v1.8", vl_rec_backend="vllm-server", vl_rec_server_url="http://127.0.0.1:8080/v1")
os.makedirs("/workspace/out/paddle18", exist_ok=True); T = {}
for p in sorted(glob.glob("/workspace/s1/pages/*.png")):
    b = os.path.basename(p)[:-4]; t = time.time()
    for res in pipe.predict(p):
        res.save_to_markdown(save_path=f"/workspace/out/paddle18/{b}")
        res.save_to_json(save_path=f"/workspace/out/paddle18/{b}")
    T[b] = round(time.time() - t, 1); print(b, T[b], flush=True)
json.dump(T, open("/workspace/out/paddle18/times.json", "w")); print("READERDONE")

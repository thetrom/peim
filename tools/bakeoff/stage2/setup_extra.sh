#!/bin/bash
# Extra answering-model pod: install vLLM, fetch Qwen3-14B, serve it on port 8000. Run: nohup bash setup_extra.sh > setup_extra.log 2>&1 &
unset HF_HUB_ENABLE_HF_TRANSFER
cd /workspace
uv venv /workspace/v-vllm --python 3.12 -q
VIRTUAL_ENV=/workspace/v-vllm uv pip install -q vllm huggingface_hub
source /workspace/v-vllm/bin/activate
python -c "from huggingface_hub import snapshot_download as s; s('Qwen/Qwen3-14B', local_dir='/workspace/m/qwen14')" > /dev/null 2>&1
export VLLM_USE_FLASHINFER_SAMPLER=0
nohup vllm serve /workspace/m/qwen14 --served-model-name qwen --host 0.0.0.0 --port 8000 --api-key "$(cat /workspace/apikey)" \
  --max-model-len 24000 --gpu-memory-utilization 0.95 --kv-cache-memory-bytes 13000000000 \
  --default-chat-template-kwargs '{"enable_thinking": false}' > vllm-llm.log 2>&1 &
echo $! > llm.pid; echo SERVING

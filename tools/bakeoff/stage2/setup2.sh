#!/bin/bash
# Stage 2 setup on the pod. Run: nohup bash setup2.sh > setup2.log 2>&1 &
unset HF_HUB_ENABLE_HF_TRANSFER
cd /workspace
( apt-get update -qq && apt-get install -y -qq poppler-utils > /dev/null; echo "DONE apt $?" ) > setup-apt.log 2>&1 &
( uv venv /workspace/v-vllm --python 3.12 -q
  VIRTUAL_ENV=/workspace/v-vllm uv pip install -q vllm "mineru-vl-utils[vllm]" modelscope huggingface_hub pillow
  echo "DONE vllm $?" ) > setup-vllm.log 2>&1 &
wait
source /workspace/v-vllm/bin/activate
( modelscope download --model Qwen/Qwen3-32B-AWQ --local_dir /workspace/m/qwen32 > /dev/null 2>&1; echo "DONE qwen32 $?" ) > setup-w1.log 2>&1 &
( python -c "from huggingface_hub import snapshot_download as s; s('opendatalab/MinerU2.5-Pro-2605-1.2B', local_dir='/workspace/m/mineru'); s('Qwen/Qwen3-Embedding-0.6B', local_dir='/workspace/m/embed')"; echo "DONE small $?" ) > setup-w2.log 2>&1 &
wait
tail -n 3 setup-*.log
echo ALLDONE

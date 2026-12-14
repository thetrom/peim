#!/bin/bash
# Renders every page and starts the MinerU vLLM server on port 8001.
cd /workspace; source v-vllm/bin/activate
mkdir -p pages
ls pdf/*.pdf | xargs -P 32 -I{} bash -c 'b=$(basename {} .pdf); mkdir -p pages/$b; pdftoppm -r 200 -png {} pages/$b/p' &
nohup vllm serve /workspace/m/mineru --served-model-name mineru --host 127.0.0.1 --port 8001 \
  --gpu-memory-utilization 0.4 --logits-processors mineru_vl_utils:MinerULogitsProcessor > vllm-mineru.log 2>&1 &
wait %1
echo "PAGES $(find pages -name '*.png' | wc -l)"

#!/bin/bash
# serve.sh mineru|llm|embed  : start one vLLM server (logs in /workspace/vllm-<name>.log, pid in <name>.pid)
cd /workspace; source v-vllm/bin/activate
export VLLM_USE_FLASHINFER_SAMPLER=0
case $1 in
 mineru) nohup vllm serve /workspace/m/mineru --served-model-name mineru --host 127.0.0.1 --port 8011 \
   --kv-cache-memory-bytes 8000000000 --logits-processors mineru_vl_utils:MinerULogitsProcessor > vllm-mineru.log 2>&1 & ;;
 llm) nohup vllm serve /workspace/m/${LLM_DIR:-qwen14} --served-model-name qwen --host 0.0.0.0 --port 8000 --api-key "$(cat /workspace/apikey)" \
   --max-model-len 24000 --gpu-memory-utilization 0.90 --kv-cache-memory-bytes 10500000000 \
   --default-chat-template-kwargs '{"enable_thinking": false}' > vllm-llm.log 2>&1 & ;;
 embed) nohup vllm serve /workspace/m/embed --served-model-name embed --host 0.0.0.0 --port 8002 --api-key "$(cat /workspace/apikey)" \
   --runner pooling --max-model-len 8192 --gpu-memory-utilization 0.08 --kv-cache-memory-bytes 1500000000 > vllm-embed.log 2>&1 & ;;
esac
echo $! > $1.pid; echo started $1 $(cat $1.pid)

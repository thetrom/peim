#!/bin/bash
# PaddleOCR-VL through its vLLM server (the plain Paddle backend made no progress in 10 minutes on the L40S).
unset HF_HUB_ENABLE_HF_TRANSFER
python -m venv /workspace/v-pvllm
source /workspace/v-pvllm/bin/activate   # the installer shells out to `paddlex`, which must be on PATH
pip install -q -U 'paddleocr[doc-parser]>=3.6.0'
paddleocr install_genai_server_deps vllm
echo DEPSDONE $?
paddleocr genai_server --model_name PaddleOCR-VL-1.6-0.9B --backend vllm --host 127.0.0.1 --port 8080

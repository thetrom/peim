#!/bin/bash
# Stage 1 setup on the pod. Run: nohup bash setup.sh > setup.log 2>&1 &
unset HF_HUB_ENABLE_HF_TRANSFER
cd /workspace
apt-get update -qq && apt-get install -y -qq poppler-utils > /dev/null
mkdir -p s1/pages out
for f in s1/pdf/*.pdf; do b=$(basename $f .pdf); pdftoppm -r 200 -png -singlefile $f s1/pages/$b; done
echo "PAGES $(ls s1/pages | wc -l)"

( python -m venv /workspace/v-paddle
  /workspace/v-paddle/bin/pip install -q paddlepaddle-gpu==3.2.1 -i https://www.paddlepaddle.org.cn/packages/stable/cu126/
  /workspace/v-paddle/bin/pip install -q -U "paddleocr[doc-parser]>=3.6.0"
  echo "DONE paddle $?" ) > setup-paddle.log 2>&1 &

( python -m venv /workspace/v-mineru --system-site-packages
  /workspace/v-mineru/bin/pip install -q "mineru-vl-utils[transformers]"
  echo "DONE mineru $?" ) > setup-mineru.log 2>&1 &

( python -m venv /workspace/v-granite --system-site-packages
  /workspace/v-granite/bin/pip install -q "transformers>=5.23.0" torchvision pillow docling-core accelerate
  echo "DONE granite $?" ) > setup-granite.log 2>&1 &

( python -m venv /workspace/v-marker
  /workspace/v-marker/bin/pip install -q marker-pdf
  echo "DONE marker $?" ) > setup-marker.log 2>&1 &

( hf download opendatalab/MinerU2.5-Pro-2605-1.2B > /dev/null
  hf download ibm-granite/granite-docling-v2-2b > /dev/null
  hf download Qwen/Qwen3-VL-8B-Instruct > /dev/null
  echo "DONE weights $?" ) > setup-weights.log 2>&1 &
wait
tail -n 3 setup-*.log
echo ALLDONE

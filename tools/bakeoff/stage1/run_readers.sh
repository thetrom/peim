#!/bin/bash
# Runs the five readers one after another. nohup bash run_readers.sh > run.log 2>&1 &
unset HF_HUB_ENABLE_HF_TRANSFER
cd /workspace
/workspace/v-mineru/bin/python read_mineru.py  > log-mineru.txt 2>&1;  echo "mineru exit $?"
/workspace/v-granite/bin/python read_granite.py > log-granite.txt 2>&1; echo "granite exit $?"
/workspace/v-granite/bin/python read_qwen.py   > log-qwen.txt 2>&1;    echo "qwen exit $?"
/workspace/v-paddle/bin/python read_paddle.py  > log-paddle.txt 2>&1;  echo "paddle exit $?"
t=$(date +%s)
for f in s1/pdf/*.pdf; do /workspace/v-marker/bin/marker_single $f --output_dir /workspace/out/marker --output_format markdown; done > log-marker.txt 2>&1
echo "marker exit $? secs $(( $(date +%s) - t ))"
echo RUNDONE

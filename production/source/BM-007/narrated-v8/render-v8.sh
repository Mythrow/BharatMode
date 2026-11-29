#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p segments
base=${1:-/mnt/data/BM-007-narrated-preview-V7.mp4}
out=${2:-/mnt/data/BM-007-narrated-preview-V8.mp4}
cd src
pids=()
for k in 0 1 2 3; do a=$((k*740)); b=$((a+740)); python build_v5.py "$a" "$b" "../segments/v8-$k.mp4" > "../segments/v8-$k.log" 2>&1 & pids+=("$!"); done
for p in "${pids[@]}"; do wait "$p"; done
cd ..
for k in 0 1 2 3; do echo "file '$PWD/segments/v8-$k.mp4'"; done > segments/v8-concat.txt
ffmpeg -v error -y -f concat -safe 0 -i segments/v8-concat.txt -i "$base" -map 0:v:0 -map 1:a:0 -c copy -movflags +faststart "$out"

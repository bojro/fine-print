#!/bin/bash
# Rebuild fineprint-demo.mp4 in one command.
#   ./render.sh                      uses ../fineprint/results/results.json if present, else results_for_video.json
#   ./render.sh path/to/results.json force a specific data file
set -euo pipefail
cd "$(dirname "$0")"
exec python3 build.py "$@"

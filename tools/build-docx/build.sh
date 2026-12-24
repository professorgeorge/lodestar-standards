#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python3 build.py --docx "${1:-Lodestar-Standards.docx}"

#!/usr/bin/env bash
set -euo pipefail
: "${LIBERTY:?Set LIBERTY}"
: "${TECH_LEF:?Set TECH_LEF}"
: "${CELL_LEF:?Set CELL_LEF}"
: "${SITE:?Set SITE}"
command -v yosys >/dev/null || { echo "yosys not found"; exit 2; }
command -v openroad >/dev/null || { echo "openroad not found"; exit 2; }
mkdir -p ../../results ../../reports
yosys -s synth.ys | tee ../../reports/yosys.log
openroad -exit pnr.tcl | tee ../../reports/openroad.log
python3 ../../tools/qor_summary.py

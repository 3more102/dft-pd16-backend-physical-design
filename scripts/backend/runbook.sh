#!/usr/bin/env bash
set -euo pipefail
cat <<'TXT'
DFT-PD16 backend runbook
  00  import/link scan netlist + SDC
  10  floorplan + power intent
  20  placement/congestion optimization
  25  physical scan reorder + balance audit
  30  CTS in functional/test contexts
  40  global+detailed routing
  50  route optimization + extracted timing
  60  MCMM / IR-EM / DRC-LVS signoff
  70  stream-out + checksum manifest

Use scripts/synopsys/05_icc2_pnr.tcl as the compact executable starter,
then archive reports/results at each checkpoint in your licensed environment.
TXT

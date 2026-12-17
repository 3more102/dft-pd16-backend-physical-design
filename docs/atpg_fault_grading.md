# ATPG fault grading and normalized coverage pipeline

`tools/fault_grading.py` consumes normalized `fault_id,model,status` CSV data with DETECTED, POSSIBLY_DETECTED, UNTESTABLE, UNTESTED and ABORTED states.

It reports transparent project ratios: `detected/total` and `detected/(total-untestable)`. These are not relabeled as vendor-specific TestMAX/TetraMAX coverage metrics.

Fault IDs are trimmed and unique within each normalized model. Identical
repeated grades count once; conflicting states for the same model/ID are
rejected instead of skewing the totals. A fault ID may recur in a different
model independently.

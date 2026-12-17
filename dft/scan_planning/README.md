# Physical scan planning

Use `tools/scan_stitch_planner.py` only as a pre-stitch/review aid. The inserted scan chain database from the DFT/P&R tools remains authoritative.

The planner distributes cells across chains continuously as it visits clock
domains, so requested chain lengths differ by at most one cell. Clock-domain
groups remain contiguous within each chain, and every boundary is flagged for
lockup review. This balances cell counts, not physical scan timing or wirelength.

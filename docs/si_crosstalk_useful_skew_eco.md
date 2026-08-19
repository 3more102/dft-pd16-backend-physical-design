# SI/crosstalk, useful-skew review and timing ECO closure

Post-route loop: coupled extraction -> SI-aware setup/hold -> victim/aggressor review -> routing/cell ECO -> re-extraction -> MCMM re-signoff.

Useful skew is treated as a controlled optimization only. Any intentional skew change must be rechecked across setup, hold, scan shift, capture and all active corners.

`tools/timing_eco_planner.py` produces a reviewable normalized ECO action plan; it never edits the design.

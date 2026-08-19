# At-speed Capture / OCC Abstraction

`rtl/occ_capture_sequencer.sv` models the control intent for two functional-clock capture opportunities after scan shift. It outputs a capture enable; it does **not** synthesize a glitch-sensitive clock mux/gate. A production OCC must use characterized library clock cells and the DFT/CTS methodology of the target technology.

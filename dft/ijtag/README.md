# IJTAG / IEEE 1687-inspired Network

`rtl/ijtag_sib.sv` and `rtl/ijtag_network.sv` demonstrate Segment Insertion Bits and variable-length instrument access for two status instruments. This is intentionally described as **IEEE 1687-inspired**, not as a complete standards-compliant ICL/PDL flow.

Production expansion: generate ICL descriptions, PDL procedures, retarget patterns through the TAP, verify reset accessibility, and connect MBIST/BISR/temperature/voltage instruments.

# Scan Compression RTL Demonstrator

`rtl/scan_compression_demo.sv` expands four external scan inputs into sixteen internal stimulus channels and XOR-compacts sixteen responses into four outputs. It is deliberately simple and deterministic. It is **not** a substitute for TestMAX/EDT-style compression because it lacks ATPG-aware X-masking, diagnostic observability, generated chain topology, and physical optimization.

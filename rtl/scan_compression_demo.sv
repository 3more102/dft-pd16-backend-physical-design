module scan_compression_demo (
    input  logic [3:0]  ext_scan_in,
    output logic [15:0] int_scan_in,
    input  logic [15:0] int_scan_out,
    output logic [3:0]  ext_scan_out
);
    // Deterministic XOR fanout/compaction demo only. Industrial compression
    // requires ATPG-aware X-handling, chain balancing and tool-generated logic.
    integer i;
    always_comb begin
        for (i = 0; i < 16; i = i + 1)
            int_scan_in[i] = ext_scan_in[i % 4] ^ ext_scan_in[(i + 1) % 4];
        ext_scan_out[0] = ^int_scan_out[3:0];
        ext_scan_out[1] = ^int_scan_out[7:4];
        ext_scan_out[2] = ^int_scan_out[11:8];
        ext_scan_out[3] = ^int_scan_out[15:12];
    end
endmodule

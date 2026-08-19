module scan_domain_bridge_demo (
    input  logic scan_clk_a,
    input  logic scan_clk_b,
    input  logic scan_enable,
    input  logic scan_in,
    output logic scan_out
);
    logic bridge_q;

    // Demonstrates a lockup element when a scan chain crosses clock domains.
    // It is not a substitute for DFT-tool-generated stitching and library cells.
    scan_lockup_latch u_lockup (
        .scan_clk(scan_clk_a),
        .scan_enable(scan_enable),
        .scan_in(scan_in),
        .scan_out(bridge_q)
    );

    always_ff @(posedge scan_clk_b) begin
        if (scan_enable)
            scan_out <= bridge_q;
    end
endmodule

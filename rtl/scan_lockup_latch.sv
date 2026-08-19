module scan_lockup_latch (
    input  logic scan_clk,
    input  logic scan_enable,
    input  logic scan_in,
    output logic scan_out
);
    // Technology-neutral negative-level lockup latch model.
    // In a production flow this intent should be mapped to a characterized
    // lockup-latch cell from the target standard-cell library.
    always_latch begin
        if (!scan_clk && scan_enable)
            scan_out <= scan_in;
    end
endmodule

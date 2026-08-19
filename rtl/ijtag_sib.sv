module ijtag_sib (
    input  logic tck,
    input  logic trst_n,
    input  logic capture,
    input  logic shift,
    input  logic update,
    input  logic si,
    output logic so,
    output logic segment_open
);
    logic shift_bit;
    always_ff @(posedge tck or negedge trst_n) begin
        if (!trst_n) begin
            shift_bit    <= 1'b0;
            segment_open <= 1'b0;
        end else begin
            if (capture)
                shift_bit <= segment_open;
            else if (shift)
                shift_bit <= si;
            if (update)
                segment_open <= shift_bit;
        end
    end
    assign so = shift_bit;
endmodule

module ieee1500_wrapper_demo #(
    parameter int WIR_W = 4,
    parameter int WBR_W = 32
) (
    input  logic             wrck,
    input  logic             wrst_n,
    input  logic             select_wir,
    input  logic             capture_wr,
    input  logic             shift_wr,
    input  logic             update_wr,
    input  logic             wsi,
    output logic             wso,
    input  logic [WBR_W-1:0] core_capture,
    output logic [WBR_W-1:0] wrapper_update,
    output logic             wrapper_extest,
    output logic             wrapper_intest,
    output logic             wrapper_sample
);
    // IEEE-1500-inspired educational wrapper. It demonstrates a Wrapper
    // Instruction Register (WIR), Wrapper Boundary Register (WBR) and bypass
    // behavior but is not claimed as a compliance-certified IEEE 1500 core.
    localparam logic [WIR_W-1:0] WIR_EXTEST = 'd0;
    localparam logic [WIR_W-1:0] WIR_INTEST = 'd1;
    localparam logic [WIR_W-1:0] WIR_SAMPLE = 'd2;
    localparam logic [WIR_W-1:0] WIR_BYPASS = {WIR_W{1'b1}};

    logic [WIR_W-1:0] wir_shift, wir_latched;
    logic [WBR_W-1:0] wbr_shift;
    wire [WBR_W:0] wbr_shift_chain = {wsi, wbr_shift};
    logic bypass_bit;

    assign wrapper_extest = (wir_latched == WIR_EXTEST);
    assign wrapper_intest = (wir_latched == WIR_INTEST);
    assign wrapper_sample = (wir_latched == WIR_SAMPLE);

    always_ff @(posedge wrck or negedge wrst_n) begin
        if (!wrst_n) begin
            wir_shift      <= WIR_BYPASS;
            wir_latched    <= WIR_BYPASS;
            wbr_shift      <= '0;
            wrapper_update <= '0;
            bypass_bit     <= 1'b0;
        end else begin
            if (select_wir) begin
                if (capture_wr)
                    wir_shift <= {{(WIR_W-2){1'b0}}, 2'b01};
                else if (shift_wr)
                    wir_shift <= {wsi, wir_shift[WIR_W-1:1]};
                if (update_wr)
                    wir_latched <= wir_shift;
            end else begin
                if (wir_latched == WIR_BYPASS) begin
                    if (capture_wr)
                        bypass_bit <= 1'b0;
                    else if (shift_wr)
                        bypass_bit <= wsi;
                end else begin
                    if (capture_wr)
                        wbr_shift <= core_capture;
                    else if (shift_wr)
                        wbr_shift <= wbr_shift_chain[WBR_W:1];
                    if (update_wr)
                        wrapper_update <= wbr_shift;
                end
            end
        end
    end

    always_comb begin
        if (select_wir)
            wso = wir_shift[0];
        else if (wir_latched == WIR_BYPASS)
            wso = bypass_bit;
        else
            wso = wbr_shift[0];
    end
endmodule

module bisr_controller_v2 #(
    parameter int ADDR_W = 6
) (
    input  logic              clk,
    input  logic              rst_n,
    input  logic              clear_repair,
    input  logic              mbist_done,
    input  logic              mbist_fail,
    input  logic [ADDR_W-1:0] mbist_fail_addr,
    output logic              repair_valid,
    output logic [ADDR_W-1:0] bad_row,
    output logic              repair_exhausted
);
    // One-spare-row redundancy analysis model. The first failing logical row
    // receives the spare. Any subsequent failing MBIST pass means the single
    // available repair resource is exhausted.
    always_ff @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            repair_valid     <= 1'b0;
            bad_row          <= '0;
            repair_exhausted <= 1'b0;
        end else if (clear_repair) begin
            repair_valid     <= 1'b0;
            bad_row          <= '0;
            repair_exhausted <= 1'b0;
        end else if (mbist_done && mbist_fail) begin
            if (!repair_valid) begin
                repair_valid <= 1'b1;
                bad_row      <= mbist_fail_addr;
            end else begin
                repair_exhausted <= 1'b1;
            end
        end
    end
endmodule

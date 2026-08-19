module bisr_controller #(
    parameter int ADDR_W = 6,
    parameter logic [ADDR_W:0] SPARE_ROW = (1 << ADDR_W)
) (
    input  logic              clk,
    input  logic              rst_n,
    input  logic              clear_repair,
    input  logic              mbist_done,
    input  logic              mbist_fail,
    input  logic [ADDR_W-1:0] mbist_fail_addr,
    output logic              repair_valid,
    output logic [ADDR_W-1:0] bad_row,
    output logic [ADDR_W:0]   spare_row,
    output logic              repair_unavailable
);
    assign spare_row = SPARE_ROW;
    always_ff @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            repair_valid       <= 1'b0;
            bad_row            <= '0;
            repair_unavailable <= 1'b0;
        end else if (clear_repair) begin
            repair_valid       <= 1'b0;
            bad_row            <= '0;
            repair_unavailable <= 1'b0;
        end else if (mbist_done && mbist_fail) begin
            if (!repair_valid) begin
                repair_valid <= 1'b1;
                bad_row      <= mbist_fail_addr;
            end else begin
                repair_unavailable <= 1'b1;
            end
        end
    end
endmodule

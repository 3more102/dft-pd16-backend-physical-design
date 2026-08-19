module bisr_fuse_shadow #(
    parameter int ADDR_W = 6
) (
    input  logic              clk,
    input  logic              rst_n,
    input  logic              load_shadow,
    input  logic              fuse_valid_in,
    input  logic [ADDR_W-1:0] fuse_bad_row_in,
    input  logic              fuse_parity_in,
    output logic              repair_valid,
    output logic [ADDR_W-1:0] bad_row,
    output logic              fuse_data_error
);
    logic calculated_parity;
    assign calculated_parity = ^{fuse_valid_in, fuse_bad_row_in};

    // Volatile shadow of an external OTP/eFuse/NVM macro. This module does not
    // model persistence; it models safe loading and parity checking only.
    always_ff @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            repair_valid    <= 1'b0;
            bad_row         <= '0;
            fuse_data_error <= 1'b0;
        end else if (load_shadow) begin
            if (calculated_parity == fuse_parity_in) begin
                repair_valid    <= fuse_valid_in;
                bad_row         <= fuse_bad_row_in;
                fuse_data_error <= 1'b0;
            end else begin
                repair_valid    <= 1'b0;
                bad_row         <= '0;
                fuse_data_error <= 1'b1;
            end
        end
    end
endmodule

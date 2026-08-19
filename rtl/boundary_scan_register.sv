module boundary_scan_register #(
    parameter int WIDTH = 16
) (
    input  logic             tck,
    input  logic             trst_n,
    input  logic             capture_dr,
    input  logic             shift_dr,
    input  logic             update_dr,
    input  logic             tdi,
    output logic             tdo,
    input  logic [WIDTH-1:0] capture_data,
    output logic [WIDTH-1:0] update_data
);
    logic [WIDTH-1:0] shift_reg;

    always_ff @(posedge tck or negedge trst_n) begin
        if (!trst_n) begin
            shift_reg  <= '0;
            update_data <= '0;
        end else begin
            if (capture_dr)
                shift_reg <= capture_data;
            else if (shift_dr)
                shift_reg <= {tdi, shift_reg[WIDTH-1:1]};

            if (update_dr)
                update_data <= shift_reg;
        end
    end

    assign tdo = shift_reg[0];
endmodule

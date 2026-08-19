module bisr_address_remap #(
    parameter int ADDR_W = 6
) (
    input  logic              repair_valid,
    input  logic [ADDR_W-1:0] bad_row,
    input  logic [ADDR_W:0]   spare_row,
    input  logic [ADDR_W-1:0] logical_addr,
    output logic [ADDR_W:0]   physical_addr,
    output logic              spare_alias_access
);
    always_comb begin
        physical_addr = {1'b0, logical_addr};
        spare_alias_access = 1'b0;
        if (repair_valid && (logical_addr == bad_row))
            physical_addr = spare_row;
    end
endmodule

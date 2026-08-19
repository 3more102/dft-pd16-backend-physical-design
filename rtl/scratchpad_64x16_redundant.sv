module scratchpad_64x16_redundant (
    input  logic        clk,
    input  logic        en,
    input  logic        we,
    input  logic [5:0]  logical_addr,
    input  logic [15:0] wdata,
    output logic [15:0] rdata,
    input  logic        repair_valid,
    input  logic [5:0]  bad_row,
    output logic [6:0]  physical_addr_mon
);
    // 64 architected rows + one physical spare row.
    logic [15:0] mem [0:64];
    logic [6:0] physical_addr;

    always_comb begin
        if (repair_valid && (logical_addr == bad_row))
            physical_addr = 7'd64;
        else
            physical_addr = {1'b0, logical_addr};
    end

    assign physical_addr_mon = physical_addr;

    always_ff @(posedge clk) begin
        if (en) begin
            if (we)
                mem[physical_addr] <= wdata;
            rdata <= mem[physical_addr];
        end
    end
endmodule

module regfile16x16 (
    input  logic        clk,
    input  logic        rst_n,
    input  logic        we,
    input  logic [3:0]  waddr,
    input  logic [15:0] wdata,
    input  logic [3:0]  raddr_a,
    input  logic [3:0]  raddr_b,
    output logic [15:0] rdata_a,
    output logic [15:0] rdata_b,
    output logic [255:0] observe_flat
);
    logic [15:0] regs [0:15];
    integer i;

    always_ff @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            for (i = 0; i < 16; i = i + 1)
                regs[i] <= 16'h0000;
        end else if (we && (waddr != 4'h0)) begin
            regs[waddr] <= wdata;
        end
    end

    assign rdata_a = (raddr_a == 4'h0) ? 16'h0000 : regs[raddr_a];
    assign rdata_b = (raddr_b == 4'h0) ? 16'h0000 : regs[raddr_b];

    genvar g;
    generate
        for (g = 0; g < 16; g = g + 1) begin : FLAT
            assign observe_flat[g*16 +: 16] = regs[g];
        end
    endgenerate
endmodule

module lfsr16 (
    input  logic        clk,
    input  logic        rst_n,
    input  logic        enable,
    input  logic        seed_load,
    input  logic [15:0] seed,
    output logic [15:0] value
);
    logic feedback;
    assign feedback = value[15] ^ value[13] ^ value[12] ^ value[10];

    always_ff @(posedge clk or negedge rst_n) begin
        if (!rst_n)
            value <= 16'h1;
        else if (seed_load)
            value <= (seed == 16'h0) ? 16'h1 : seed;
        else if (enable)
            value <= {value[14:0], feedback};
    end
endmodule

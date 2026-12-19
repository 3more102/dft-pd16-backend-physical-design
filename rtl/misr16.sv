module misr16 (
    input  logic        clk,
    input  logic        rst_n,
    input  logic        enable,
    input  logic        clear,
    input  logic [15:0] data_in,
    output logic [15:0] signature
);
    logic fb;
    always_comb fb = signature[15] ^ data_in[15];

    always_ff @(posedge clk or negedge rst_n) begin
        if (!rst_n)
            signature <= 16'h0000;
        else if (clear)
            signature <= 16'h0000;
        else if (enable) begin
            signature[15:1] <= signature[14:0] ^ data_in[14:0];
            signature[0]    <= fb ^ data_in[0];
        end
    end
endmodule

module alu16 (
    input  logic [15:0] a,
    input  logic [15:0] b,
    input  logic [3:0]  op,
    output logic [15:0] y,
    output logic        zero,
    output logic        carry,
    output logic        overflow
);
    logic [16:0] tmp;
    logic signed [15:0] sa, sb, sy;

    always_comb begin
        tmp      = 17'h0;
        y        = 16'h0;
        carry    = 1'b0;
        overflow = 1'b0;
        sa = $signed(a);
        sb = $signed(b);

        unique case (op)
            4'h0: begin // ADD
                tmp = {1'b0,a} + {1'b0,b};
                y = tmp[15:0]; carry = tmp[16];
                sy = $signed(y);
                overflow = (~(sa[15] ^ sb[15])) & (sy[15] ^ sa[15]);
            end
            4'h1: begin // SUB
                tmp = {1'b0,a} + {1'b0,~b} + 17'd1;
                y = tmp[15:0]; carry = tmp[16];
                sy = $signed(y);
                overflow = (sa[15] ^ sb[15]) & (sy[15] ^ sa[15]);
            end
            4'h2: y = a & b;
            4'h3: y = a | b;
            4'h4: y = a ^ b;
            4'h5: y = a << b[3:0];
            4'h6: y = a >> b[3:0];
            4'h7: y = $signed(a) >>> b[3:0];
            4'h8: y = ($signed(a) < $signed(b)) ? 16'h0001 : 16'h0000;
            4'h9: y = (a < b) ? 16'h0001 : 16'h0000;
            4'hA: y = b;
            4'hB: y = ~a;
            default: y = 16'h0000;
        endcase
        zero = (y == 16'h0000);
    end
endmodule

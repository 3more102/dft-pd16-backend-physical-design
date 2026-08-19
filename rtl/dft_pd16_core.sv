module dft_pd16_core (
    input  logic        clk,
    input  logic        rst_n,
    input  logic        start,
    input  logic [3:0]  opcode,
    input  logic [3:0]  src_a,
    input  logic [3:0]  src_b,
    input  logic [3:0]  dst,
    input  logic [15:0] imm,
    output logic        busy,
    output logic        done,
    output logic [15:0] result,
    output logic [255:0] observe_rf
);
    typedef enum logic [1:0] {IDLE, EXEC, WRITEBACK, DONE} state_t;
    state_t state;

    logic [15:0] a, b, alu_y;
    logic zero, carry, overflow;
    logic rf_we;
    logic [3:0] rf_waddr;
    logic [15:0] rf_wdata;

    regfile16x16 u_rf (
        .clk(clk), .rst_n(rst_n), .we(rf_we),
        .waddr(rf_waddr), .wdata(rf_wdata),
        .raddr_a(src_a), .raddr_b(src_b),
        .rdata_a(a), .rdata_b(b), .observe_flat(observe_rf)
    );

    alu16 u_alu (
        .a(a), .b((opcode == 4'hA) ? imm : b), .op(opcode),
        .y(alu_y), .zero(zero), .carry(carry), .overflow(overflow)
    );

    always_comb begin
        rf_we    = 1'b0;
        rf_waddr = dst;
        rf_wdata = alu_y;
        busy     = (state != IDLE) && (state != DONE);
        done     = (state == DONE);
        result   = alu_y;
        if (state == WRITEBACK)
            rf_we = 1'b1;
    end

    always_ff @(posedge clk or negedge rst_n) begin
        if (!rst_n)
            state <= IDLE;
        else begin
            unique case (state)
                IDLE:      if (start) state <= EXEC;
                EXEC:                 state <= WRITEBACK;
                WRITEBACK:            state <= DONE;
                DONE:                 state <= IDLE;
                default:              state <= IDLE;
            endcase
        end
    end
endmodule

module mbist_controller #(
    parameter int ADDR_W = 6,
    parameter int DATA_W = 16
) (
    input  logic                  clk,
    input  logic                  rst_n,
    input  logic                  start,
    output logic                  busy,
    output logic                  done,
    output logic                  fail,
    output logic [ADDR_W-1:0]     fail_addr,
    output logic [DATA_W-1:0]     fail_expected,
    output logic [DATA_W-1:0]     fail_observed,

    output logic                  mem_en,
    output logic                  mem_we,
    output logic [ADDR_W-1:0]     mem_addr,
    output logic [DATA_W-1:0]     mem_wdata,
    input  logic [DATA_W-1:0]     mem_rdata
);
    // Compact March-style destructive memory test:
    // {↑(w0); ↑(r0,w1); ↓(r1,w0); ↓(r0)}.
    // Explicit request/check states account for the synchronous-read SRAM model.
    typedef enum logic [3:0] {
        IDLE,
        W0_UP,
        R0_UP_REQ,
        R0_UP_CHECK_W1,
        R1_DN_REQ,
        R1_DN_CHECK_W0,
        R0_DN_REQ,
        R0_DN_CHECK,
        FINISH
    } state_t;

    localparam logic [DATA_W-1:0] ZERO_WORD = '0;
    localparam logic [DATA_W-1:0] ONE_WORD  = {DATA_W{1'b1}};
    localparam logic [ADDR_W-1:0] LAST_ADDR = {ADDR_W{1'b1}};

    state_t state;
    logic [ADDR_W-1:0] addr;

    assign busy = (state != IDLE) && (state != FINISH);
    assign done = (state == FINISH);

    always_comb begin
        mem_en    = 1'b0;
        mem_we    = 1'b0;
        mem_addr  = addr;
        mem_wdata = ZERO_WORD;

        unique case (state)
            W0_UP: begin
                mem_en    = 1'b1;
                mem_we    = 1'b1;
                mem_wdata = ZERO_WORD;
            end
            R0_UP_REQ: begin
                mem_en = 1'b1;
                mem_we = 1'b0;
            end
            R0_UP_CHECK_W1: begin
                mem_en    = 1'b1;
                mem_we    = 1'b1;
                mem_wdata = ONE_WORD;
            end
            R1_DN_REQ: begin
                mem_en = 1'b1;
                mem_we = 1'b0;
            end
            R1_DN_CHECK_W0: begin
                mem_en    = 1'b1;
                mem_we    = 1'b1;
                mem_wdata = ZERO_WORD;
            end
            R0_DN_REQ: begin
                mem_en = 1'b1;
                mem_we = 1'b0;
            end
            default: ;
        endcase
    end

    task automatic capture_failure(input logic [DATA_W-1:0] expected);
        begin
            if (!fail && (mem_rdata !== expected)) begin
                fail          <= 1'b1;
                fail_addr     <= addr;
                fail_expected <= expected;
                fail_observed <= mem_rdata;
            end
        end
    endtask

    always_ff @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            state         <= IDLE;
            addr          <= '0;
            fail          <= 1'b0;
            fail_addr     <= '0;
            fail_expected <= '0;
            fail_observed <= '0;
        end else begin
            unique case (state)
                IDLE: begin
                    addr <= '0;
                    if (start) begin
                        fail          <= 1'b0;
                        fail_addr     <= '0;
                        fail_expected <= '0;
                        fail_observed <= '0;
                        state         <= W0_UP;
                    end
                end

                W0_UP: begin
                    if (addr == LAST_ADDR) begin
                        addr  <= '0;
                        state <= R0_UP_REQ;
                    end else begin
                        addr <= addr + 1'b1;
                    end
                end

                R0_UP_REQ: state <= R0_UP_CHECK_W1;

                R0_UP_CHECK_W1: begin
                    capture_failure(ZERO_WORD);
                    if (addr == LAST_ADDR) begin
                        addr  <= LAST_ADDR;
                        state <= R1_DN_REQ;
                    end else begin
                        addr  <= addr + 1'b1;
                        state <= R0_UP_REQ;
                    end
                end

                R1_DN_REQ: state <= R1_DN_CHECK_W0;

                R1_DN_CHECK_W0: begin
                    capture_failure(ONE_WORD);
                    if (addr == '0) begin
                        addr  <= LAST_ADDR;
                        state <= R0_DN_REQ;
                    end else begin
                        addr  <= addr - 1'b1;
                        state <= R1_DN_REQ;
                    end
                end

                R0_DN_REQ: state <= R0_DN_CHECK;

                R0_DN_CHECK: begin
                    capture_failure(ZERO_WORD);
                    if (addr == '0) begin
                        state <= FINISH;
                    end else begin
                        addr  <= addr - 1'b1;
                        state <= R0_DN_REQ;
                    end
                end

                FINISH: state <= IDLE;
                default: state <= IDLE;
            endcase
        end
    end
endmodule

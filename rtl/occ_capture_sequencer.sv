module occ_capture_sequencer (
    input  logic clk,
    input  logic rst_n,
    input  logic test_mode,
    input  logic scan_enable,
    input  logic arm,
    output logic capture_enable,
    output logic done
);
    typedef enum logic [1:0] {IDLE, CAP1, CAP2, FINISH} state_t;
    state_t state;
    always_ff @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            state <= IDLE;
            capture_enable <= 1'b0;
            done <= 1'b0;
        end else begin
            capture_enable <= 1'b0;
            done <= 1'b0;
            unique case (state)
                IDLE: if (test_mode && !scan_enable && arm) state <= CAP1;
                CAP1: begin capture_enable <= 1'b1; state <= CAP2; end
                CAP2: begin capture_enable <= 1'b1; state <= FINISH; end
                FINISH: begin done <= 1'b1; state <= IDLE; end
                default: state <= IDLE;
            endcase
        end
    end
endmodule

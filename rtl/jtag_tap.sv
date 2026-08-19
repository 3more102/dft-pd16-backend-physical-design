module jtag_tap #(
    parameter logic [31:0] IDCODE_VALUE = 32'h4450_1601,
    parameter int BSR_WIDTH = 16
) (
    input  logic        tck,
    input  logic        trst_n,
    input  logic        tms,
    input  logic        tdi,
    output logic        tdo,

    input  logic [31:0] user_status,
    output logic [31:0] user_control,
    output logic        user_update_pulse,
    output logic [3:0]  instruction,

    // Boundary-scan hooks. EXTEST uses boundary_update as the driven pattern;
    // SAMPLE/PRELOAD captures boundary_capture and can preload boundary_update.
    input  logic [BSR_WIDTH-1:0] boundary_capture,
    output logic [BSR_WIDTH-1:0] boundary_update,
    output logic                  boundary_update_pulse,
    output logic                  boundary_extest,
    output logic                  boundary_sample
);
    typedef enum logic [3:0] {
        TEST_LOGIC_RESET, RUN_TEST_IDLE,
        SELECT_DR_SCAN, CAPTURE_DR, SHIFT_DR, EXIT1_DR, PAUSE_DR, EXIT2_DR, UPDATE_DR,
        SELECT_IR_SCAN, CAPTURE_IR, SHIFT_IR, EXIT1_IR, PAUSE_IR, EXIT2_IR, UPDATE_IR
    } tap_state_t;

    // Common IEEE 1149.1 instruction choices for an educational 4-bit IR.
    localparam logic [3:0] IR_EXTEST = 4'h0;
    localparam logic [3:0] IR_IDCODE = 4'h1;
    localparam logic [3:0] IR_USER1  = 4'h2;
    localparam logic [3:0] IR_SAMPLE = 4'h3; // SAMPLE/PRELOAD
    localparam logic [3:0] IR_BYPASS = 4'hF;

    tap_state_t state, next_state;
    logic [3:0] ir_shift;
    logic [3:0] ir_latched;
    logic [31:0] dr_shift;
    logic bypass_bit;

    logic bsr_capture, bsr_shift, bsr_update;
    logic bsr_tdo;

    assign instruction     = ir_latched;
    assign boundary_extest = (ir_latched == IR_EXTEST);
    assign boundary_sample = (ir_latched == IR_SAMPLE);
    assign bsr_capture = (state == CAPTURE_DR) &&
                         ((ir_latched == IR_EXTEST) || (ir_latched == IR_SAMPLE));
    assign bsr_shift = (state == SHIFT_DR) &&
                       ((ir_latched == IR_EXTEST) || (ir_latched == IR_SAMPLE));
    assign bsr_update = (state == UPDATE_DR) &&
                        ((ir_latched == IR_EXTEST) || (ir_latched == IR_SAMPLE));
    assign boundary_update_pulse = bsr_update;

    boundary_scan_register #(.WIDTH(BSR_WIDTH)) u_bsr (
        .tck(tck), .trst_n(trst_n),
        .capture_dr(bsr_capture), .shift_dr(bsr_shift), .update_dr(bsr_update),
        .tdi(tdi), .tdo(bsr_tdo),
        .capture_data(boundary_capture), .update_data(boundary_update)
    );

    always_comb begin
        next_state = state;
        unique case (state)
            TEST_LOGIC_RESET: next_state = tms ? TEST_LOGIC_RESET : RUN_TEST_IDLE;
            RUN_TEST_IDLE:    next_state = tms ? SELECT_DR_SCAN   : RUN_TEST_IDLE;
            SELECT_DR_SCAN:   next_state = tms ? SELECT_IR_SCAN   : CAPTURE_DR;
            CAPTURE_DR:       next_state = tms ? EXIT1_DR         : SHIFT_DR;
            SHIFT_DR:         next_state = tms ? EXIT1_DR         : SHIFT_DR;
            EXIT1_DR:         next_state = tms ? UPDATE_DR        : PAUSE_DR;
            PAUSE_DR:         next_state = tms ? EXIT2_DR         : PAUSE_DR;
            EXIT2_DR:         next_state = tms ? UPDATE_DR        : SHIFT_DR;
            UPDATE_DR:        next_state = tms ? SELECT_DR_SCAN   : RUN_TEST_IDLE;
            SELECT_IR_SCAN:   next_state = tms ? TEST_LOGIC_RESET : CAPTURE_IR;
            CAPTURE_IR:       next_state = tms ? EXIT1_IR         : SHIFT_IR;
            SHIFT_IR:         next_state = tms ? EXIT1_IR         : SHIFT_IR;
            EXIT1_IR:         next_state = tms ? UPDATE_IR        : PAUSE_IR;
            PAUSE_IR:         next_state = tms ? EXIT2_IR         : PAUSE_IR;
            EXIT2_IR:         next_state = tms ? UPDATE_IR        : SHIFT_IR;
            UPDATE_IR:        next_state = tms ? SELECT_DR_SCAN   : RUN_TEST_IDLE;
            default:          next_state = TEST_LOGIC_RESET;
        endcase
    end

    always_ff @(posedge tck or negedge trst_n) begin
        if (!trst_n) begin
            state             <= TEST_LOGIC_RESET;
            ir_shift          <= IR_IDCODE;
            ir_latched        <= IR_IDCODE;
            dr_shift          <= IDCODE_VALUE;
            bypass_bit        <= 1'b0;
            user_control      <= '0;
            user_update_pulse <= 1'b0;
        end else begin
            state             <= next_state;
            user_update_pulse <= 1'b0;

            unique case (state)
                TEST_LOGIC_RESET: ir_latched <= IR_IDCODE;
                CAPTURE_IR:       ir_shift <= 4'b0001;
                SHIFT_IR:         ir_shift <= {tdi, ir_shift[3:1]};
                UPDATE_IR:        ir_latched <= ir_shift;

                CAPTURE_DR: begin
                    unique case (ir_latched)
                        IR_IDCODE: dr_shift <= IDCODE_VALUE;
                        IR_USER1:  dr_shift <= user_status;
                        IR_EXTEST, IR_SAMPLE: ; // handled by dedicated BSR
                        default:   bypass_bit <= 1'b0;
                    endcase
                end

                SHIFT_DR: begin
                    unique case (ir_latched)
                        IR_IDCODE, IR_USER1: dr_shift <= {tdi, dr_shift[31:1]};
                        IR_EXTEST, IR_SAMPLE: ; // handled by dedicated BSR
                        default:             bypass_bit <= tdi;
                    endcase
                end

                UPDATE_DR: begin
                    if (ir_latched == IR_USER1) begin
                        user_control      <= dr_shift;
                        user_update_pulse <= 1'b1;
                    end
                end
                default: ;
            endcase
        end
    end

    always_comb begin
        if (state == SHIFT_IR)
            tdo = ir_shift[0];
        else if (state == SHIFT_DR) begin
            unique case (ir_latched)
                IR_IDCODE, IR_USER1: tdo = dr_shift[0];
                IR_EXTEST, IR_SAMPLE: tdo = bsr_tdo;
                default:              tdo = bypass_bit;
            endcase
        end else
            tdo = 1'b0;
    end
endmodule

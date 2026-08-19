module dft_pd16_top (
    input  logic        clk,
    input  logic        rst_n,

    // Functional interface
    input  logic        start,
    input  logic [3:0]  opcode,
    input  logic [3:0]  src_a,
    input  logic [3:0]  src_b,
    input  logic [3:0]  dst,
    input  logic [15:0] imm,
    output logic        busy,
    output logic        done,
    output logic [15:0] result,

    // DFT intent ports. Industrial flow inserts actual scan cells/chains.
    input  logic        test_mode,
    input  logic        scan_enable,
    input  logic [3:0]  scan_in,
    output logic [3:0]  scan_out,

    // Lightweight LBIST demonstrator
    input  logic        lbist_enable,
    input  logic        lbist_seed_load,
    input  logic [15:0] lbist_seed,
    input  logic        lbist_clear_signature,
    output logic [15:0] lbist_signature
);
    logic [255:0] rf_observe;
    logic [15:0] lfsr_value;
    logic [15:0] core_result;

    // During LBIST demonstration, LFSR drives the operand/control fields.
    logic core_start;
    logic [3:0] core_opcode, core_src_a, core_src_b, core_dst;
    logic [15:0] core_imm;

    assign core_start  = lbist_enable ? 1'b1             : start;
    assign core_opcode = lbist_enable ? lfsr_value[3:0]  : opcode;
    assign core_src_a  = lbist_enable ? lfsr_value[7:4]  : src_a;
    assign core_src_b  = lbist_enable ? lfsr_value[11:8] : src_b;
    assign core_dst    = lbist_enable ? lfsr_value[15:12]: dst;
    assign core_imm    = lbist_enable ? {lfsr_value[7:0], lfsr_value[15:8]} : imm;

    dft_pd16_core u_core (
        .clk(clk), .rst_n(rst_n), .start(core_start),
        .opcode(core_opcode), .src_a(core_src_a), .src_b(core_src_b),
        .dst(core_dst), .imm(core_imm),
        .busy(busy), .done(done), .result(core_result), .observe_rf(rf_observe)
    );

    lfsr16 u_lfsr (
        .clk(clk), .rst_n(rst_n), .enable(lbist_enable),
        .seed_load(lbist_seed_load), .seed(lbist_seed), .value(lfsr_value)
    );

    misr16 u_misr (
        .clk(clk), .rst_n(rst_n), .enable(lbist_enable),
        .clear(lbist_clear_signature), .data_in(core_result),
        .signature(lbist_signature)
    );

    assign result = core_result;

    // These are controllability/observability placeholders at RTL.
    // Post-DFT netlist scan_out comes from inserted scan chains.
    assign scan_out[0] = test_mode & scan_enable ? rf_observe[63]  : 1'b0;
    assign scan_out[1] = test_mode & scan_enable ? rf_observe[127] : 1'b0;
    assign scan_out[2] = test_mode & scan_enable ? rf_observe[191] : 1'b0;
    assign scan_out[3] = test_mode & scan_enable ? rf_observe[255] : 1'b0;

    // Keep scan inputs visible to synthesis so DFT intent ports are preserved.
    logic scan_keep;
    assign scan_keep = ^scan_in;
endmodule

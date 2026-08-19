module dft_pd16_chip (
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
    input  logic        mem_en,
    input  logic        mem_we,
    input  logic [5:0]  mem_addr,
    input  logic [15:0] mem_wdata,
    output logic [15:0] mem_rdata,
    input  logic        test_mode,
    input  logic        scan_enable,
    input  logic [3:0]  scan_in,
    output logic [3:0]  scan_out,
    input  logic        lbist_enable,
    input  logic        lbist_seed_load,
    input  logic [15:0] lbist_seed,
    input  logic        lbist_clear_signature,
    output logic [15:0] lbist_signature,
    input  logic        mbist_start,
    output logic        mbist_busy,
    output logic        mbist_done,
    output logic        mbist_fail,
    output logic [5:0]  mbist_fail_addr,
    output logic        bisr_repair_valid,
    output logic [5:0]  bisr_bad_row,
    output logic        bisr_repair_exhausted,
    input  logic        tck,
    input  logic        trst_n,
    input  logic        tms,
    input  logic        tdi,
    output logic        tdo,
    input  logic [7:0]  pad_in,
    output logic [7:0]  pad_out
);
    logic [15:0] boundary_capture;
    logic [15:0] boundary_update;
    logic boundary_update_pulse;
    logic boundary_extest, boundary_sample;

    dft_pd16_soc u_soc (
        .clk(clk), .rst_n(rst_n), .start(start), .opcode(opcode),
        .src_a(src_a), .src_b(src_b), .dst(dst), .imm(imm),
        .busy(busy), .done(done), .result(result),
        .mem_en(mem_en), .mem_we(mem_we), .mem_addr(mem_addr),
        .mem_wdata(mem_wdata), .mem_rdata(mem_rdata),
        .test_mode(test_mode), .scan_enable(scan_enable),
        .scan_in(scan_in), .scan_out(scan_out),
        .lbist_enable(lbist_enable), .lbist_seed_load(lbist_seed_load),
        .lbist_seed(lbist_seed), .lbist_clear_signature(lbist_clear_signature),
        .lbist_signature(lbist_signature),
        .mbist_start(mbist_start), .mbist_busy(mbist_busy),
        .mbist_done(mbist_done), .mbist_fail(mbist_fail),
        .mbist_fail_addr(mbist_fail_addr),
        .bisr_repair_valid(bisr_repair_valid), .bisr_bad_row(bisr_bad_row),
        .bisr_repair_exhausted(bisr_repair_exhausted),
        .tck(tck), .trst_n(trst_n), .tms(tms), .tdi(tdi), .tdo(tdo),
        .boundary_capture(boundary_capture), .boundary_update(boundary_update),
        .boundary_update_pulse(boundary_update_pulse),
        .boundary_extest(boundary_extest), .boundary_sample(boundary_sample)
    );

    boundary_pad_wrapper #(.PAD_W(8)) u_pad_demo (
        .pad_in(pad_in), .pad_out(pad_out),
        .functional_out(result[7:0]),
        .boundary_extest(boundary_extest),
        .boundary_update(boundary_update),
        .boundary_capture(boundary_capture)
    );
endmodule

module dft_pd16_soc (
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

    // Functional scratchpad port.
    input  logic        mem_en,
    input  logic        mem_we,
    input  logic [5:0]  mem_addr,
    input  logic [15:0] mem_wdata,
    output logic [15:0] mem_rdata,

    // Scan intent.
    input  logic        test_mode,
    input  logic        scan_enable,
    input  logic [3:0]  scan_in,
    output logic [3:0]  scan_out,

    // LBIST control.
    input  logic        lbist_enable,
    input  logic        lbist_seed_load,
    input  logic [15:0] lbist_seed,
    input  logic        lbist_clear_signature,
    output logic [15:0] lbist_signature,

    // Direct MBIST controls/status.
    input  logic        mbist_start,
    output logic        mbist_busy,
    output logic        mbist_done,
    output logic        mbist_fail,
    output logic [5:0]  mbist_fail_addr,

    // BISR status from the integrated one-spare-row repair path.
    output logic        bisr_repair_valid,
    output logic [5:0]  bisr_bad_row,
    output logic        bisr_repair_exhausted,

    // JTAG/TAP.
    input  logic        tck,
    input  logic        trst_n,
    input  logic        tms,
    input  logic        tdi,
    output logic        tdo,

    // Boundary-scan hooks for chip-level pad wrapper.
    input  logic [15:0] boundary_capture,
    output logic [15:0] boundary_update,
    output logic        boundary_update_pulse,
    output logic        boundary_extest,
    output logic        boundary_sample
);
    logic mb_mem_en, mb_mem_we;
    logic [5:0] mb_mem_addr;
    logic [15:0] mb_mem_wdata;
    logic [15:0] sram_rdata;
    logic [15:0] mbist_fail_expected, mbist_fail_observed;

    logic selected_mem_en, selected_mem_we;
    logic [5:0] selected_mem_addr;
    logic [15:0] selected_mem_wdata;

    logic [31:0] jtag_user_status;
    logic [31:0] jtag_user_control;
    logic jtag_user_update;
    logic [3:0] jtag_instruction;
    logic jtag_mbist_start;
    logic jtag_mbist_start_d;
    logic effective_mbist_start;
    logic jtag_bisr_clear;
    logic jtag_bisr_clear_d;
    logic effective_bisr_clear;
    logic [6:0] physical_mem_addr_mon;

    dft_pd16_top u_compute (
        .clk(clk), .rst_n(rst_n),
        .start(start), .opcode(opcode), .src_a(src_a), .src_b(src_b),
        .dst(dst), .imm(imm), .busy(busy), .done(done), .result(result),
        .test_mode(test_mode), .scan_enable(scan_enable),
        .scan_in(scan_in), .scan_out(scan_out),
        .lbist_enable(lbist_enable), .lbist_seed_load(lbist_seed_load),
        .lbist_seed(lbist_seed), .lbist_clear_signature(lbist_clear_signature),
        .lbist_signature(lbist_signature)
    );

    // USER1 bit[0] is an MBIST-start command. Synchronization is simplified for
    // this educational wrapper; a production design should use a reviewed CDC
    // pulse synchronizer between TCK and the functional clock domain.
    assign jtag_mbist_start = jtag_user_control[0];
    assign jtag_bisr_clear  = jtag_user_control[1];
    always_ff @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            jtag_mbist_start_d <= 1'b0;
            jtag_bisr_clear_d  <= 1'b0;
        end else begin
            jtag_mbist_start_d <= jtag_mbist_start;
            jtag_bisr_clear_d  <= jtag_bisr_clear;
        end
    end
    assign effective_mbist_start = mbist_start | (jtag_mbist_start & ~jtag_mbist_start_d);
    assign effective_bisr_clear  = jtag_bisr_clear & ~jtag_bisr_clear_d;

    mbist_controller u_mbist (
        .clk(clk), .rst_n(rst_n), .start(effective_mbist_start),
        .busy(mbist_busy), .done(mbist_done), .fail(mbist_fail),
        .fail_addr(mbist_fail_addr),
        .fail_expected(mbist_fail_expected), .fail_observed(mbist_fail_observed),
        .mem_en(mb_mem_en), .mem_we(mb_mem_we), .mem_addr(mb_mem_addr),
        .mem_wdata(mb_mem_wdata), .mem_rdata(sram_rdata)
    );

    // MBIST owns the SRAM while it is active. Otherwise the functional port owns it.
    always_comb begin
        if (mbist_busy) begin
            selected_mem_en    = mb_mem_en;
            selected_mem_we    = mb_mem_we;
            selected_mem_addr  = mb_mem_addr;
            selected_mem_wdata = mb_mem_wdata;
        end else begin
            selected_mem_en    = mem_en;
            selected_mem_we    = mem_we;
            selected_mem_addr  = mem_addr;
            selected_mem_wdata = mem_wdata;
        end
    end

    bisr_controller_v2 u_bisr (
        .clk(clk), .rst_n(rst_n), .clear_repair(effective_bisr_clear),
        .mbist_done(mbist_done), .mbist_fail(mbist_fail),
        .mbist_fail_addr(mbist_fail_addr),
        .repair_valid(bisr_repair_valid), .bad_row(bisr_bad_row),
        .repair_exhausted(bisr_repair_exhausted)
    );

    scratchpad_64x16_redundant u_sram (
        .clk(clk), .en(selected_mem_en), .we(selected_mem_we),
        .logical_addr(selected_mem_addr), .wdata(selected_mem_wdata),
        .rdata(sram_rdata), .repair_valid(bisr_repair_valid),
        .bad_row(bisr_bad_row), .physical_addr_mon(physical_mem_addr_mon)
    );
    assign mem_rdata = sram_rdata;

    assign jtag_user_status = {
        mbist_fail_observed[7:0],
        mbist_fail_expected[7:0],
        {6'h00, bisr_repair_exhausted, bisr_repair_valid},
        mbist_fail_addr,
        mbist_fail,
        mbist_done
    };

    jtag_tap u_tap (
        .tck(tck), .trst_n(trst_n), .tms(tms), .tdi(tdi), .tdo(tdo),
        .user_status(jtag_user_status), .user_control(jtag_user_control),
        .user_update_pulse(jtag_user_update), .instruction(jtag_instruction),
        .boundary_capture(boundary_capture), .boundary_update(boundary_update),
        .boundary_update_pulse(boundary_update_pulse),
        .boundary_extest(boundary_extest), .boundary_sample(boundary_sample)
    );
endmodule

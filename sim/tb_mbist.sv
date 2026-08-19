`timescale 1ns/1ps
module tb_mbist;
    logic clk=0, rst_n=0, start=0;
    logic busy, done, fail;
    logic [5:0] fail_addr, mem_addr;
    logic [15:0] fail_expected, fail_observed, mem_wdata, mem_rdata;
    logic mem_en, mem_we;

    always #5 clk = ~clk;

    scratchpad_64x16 mem(.clk, .en(mem_en), .we(mem_we), .addr(mem_addr), .wdata(mem_wdata), .rdata(mem_rdata));
    mbist_controller dut(.clk, .rst_n, .start, .busy, .done, .fail, .fail_addr,
        .fail_expected, .fail_observed, .mem_en, .mem_we, .mem_addr, .mem_wdata, .mem_rdata);

    initial begin
        repeat(3) @(posedge clk); rst_n <= 1;
        @(posedge clk); start <= 1;
        @(posedge clk); start <= 0;
        wait(done);
        if (fail) $fatal(1,"MBIST unexpectedly failed at %0d exp=%h obs=%h",fail_addr,fail_expected,fail_observed);
        $display("PASS: MBIST healthy-memory sequence");
        @(posedge clk); $finish;
    end
endmodule

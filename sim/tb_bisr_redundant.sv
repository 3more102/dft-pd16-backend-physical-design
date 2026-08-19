`timescale 1ns/1ps
module tb_bisr_redundant;
    logic clk=0, rst_n=0, clear=0, done=0, fail=0;
    logic [5:0] fail_addr=0, logical_addr=0;
    logic repair_valid, exhausted, en=0, we=0;
    logic [5:0] bad_row;
    logic [15:0] wdata=0, rdata;
    logic [6:0] phys;
    always #5 clk=~clk;
    bisr_controller_v2 ctrl(.clk,.rst_n,.clear_repair(clear),.mbist_done(done),
      .mbist_fail(fail),.mbist_fail_addr(fail_addr),.repair_valid,
      .bad_row,.repair_exhausted(exhausted));
    scratchpad_64x16_redundant mem(.clk,.en,.we,.logical_addr,.wdata,.rdata,
      .repair_valid,.bad_row,.physical_addr_mon(phys));
    initial begin
      #12 rst_n=1;
      fail_addr=6'd17; fail=1; done=1; #10; fail=0; done=0;
      logical_addr=6'd17; #1; assert(repair_valid && phys==7'd64);
      logical_addr=6'd63; #1; assert(phys==7'd63);
      fail_addr=6'd22; fail=1; done=1; #10; fail=0; done=0; #1;
      assert(exhausted);
      $display("PASS: redundant SRAM/BISR smoke test"); $finish;
    end
endmodule

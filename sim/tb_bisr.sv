module tb_bisr;
    logic clk=0, rst_n=0, clear_repair=0, done=0, fail=0;
    logic [5:0] fail_addr;
    logic repair_valid, repair_unavailable;
    logic [5:0] bad_row, logical_addr;
    logic [6:0] spare_row, physical_addr;
    logic alias;
    always #5 clk=~clk;
    bisr_controller dut(.clk(clk),.rst_n(rst_n),.clear_repair(clear_repair),
      .mbist_done(done),.mbist_fail(fail),.mbist_fail_addr(fail_addr),
      .repair_valid(repair_valid),.bad_row(bad_row),.spare_row(spare_row),
      .repair_unavailable(repair_unavailable));
    bisr_address_remap map(.repair_valid(repair_valid),.bad_row(bad_row),
      .spare_row(spare_row),.logical_addr(logical_addr),.physical_addr(physical_addr),
      .spare_alias_access(alias));
    initial begin
      #12 rst_n=1; fail_addr=6'd17; fail=1; done=1; #10; done=0; fail=0;
      logical_addr=6'd17; #1; assert(repair_valid && physical_addr==7'd64);
      logical_addr=6'd63; #1; assert(physical_addr==7'd63);
      fail_addr=6'd22; fail=1; done=1; #10; done=0; fail=0;
      #1; assert(repair_unavailable);
      $display("PASS: BISR RTL smoke test"); $finish;
    end
endmodule

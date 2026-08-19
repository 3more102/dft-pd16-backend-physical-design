`timescale 1ns/1ps
module tb_bisr_fuse_shadow;
    logic clk=0, rst_n=0, load=0, valid_in=0, parity_in=0;
    logic [5:0] bad_in=0, bad_row;
    logic repair_valid, err;
    always #5 clk=~clk;
    bisr_fuse_shadow dut(.clk,.rst_n,.load_shadow(load),.fuse_valid_in(valid_in),
      .fuse_bad_row_in(bad_in),.fuse_parity_in(parity_in),.repair_valid,
      .bad_row,.fuse_data_error(err));
    initial begin
      #12 rst_n=1; valid_in=1; bad_in=6'd17;
      parity_in=^({valid_in,bad_in}); load=1; #10; load=0; #1;
      assert(repair_valid && bad_row==6'd17 && !err);
      parity_in=~parity_in; load=1; #10; load=0; #1;
      assert(!repair_valid && err);
      $display("PASS: fuse-shadow smoke test"); $finish;
    end
endmodule

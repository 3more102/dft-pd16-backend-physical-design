`timescale 1ns/1ps
module tb_ieee1500_wrapper;
    logic wrck=0, wrst_n=0, select_wir=0, capture_wr=0, shift_wr=0, update_wr=0, wsi=0, wso;
    logic [31:0] core_capture=32'hA5A55A5A, wrapper_update;
    logic extest,intest,sample;
    always #5 wrck=~wrck;
    ieee1500_wrapper_demo dut(.wrck,.wrst_n,.select_wir,.capture_wr,.shift_wr,.update_wr,.wsi,.wso,
      .core_capture,.wrapper_update,.wrapper_extest(extest),.wrapper_intest(intest),.wrapper_sample(sample));
    initial begin
      #12 wrst_n=1; #20;
      assert(!extest && !intest && !sample);
      $display("PASS: IEEE-1500-style wrapper reset smoke test"); $finish;
    end
endmodule

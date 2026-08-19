`timescale 1ns/1ps
module tb_jtag_tap;
    logic tck=0, trst_n=0, tms=1, tdi=0, tdo;
    logic [31:0] user_status=32'hA5A5_5A5A, user_control;
    logic user_update_pulse; logic [3:0] instruction;
    always #10 tck=~tck;
    jtag_tap dut(.*);

    task jcycle(input logic ms, input logic di);
        begin tms=ms; tdi=di; @(posedge tck); #1; end
    endtask
    initial begin
        #25 trst_n=1;
        repeat(5) jcycle(1,0); // force Test-Logic-Reset
        jcycle(0,0);           // Run-Test/Idle
        if (instruction !== 4'h1) $fatal(1,"IDCODE instruction expected after reset");
        $display("PASS: JTAG TAP reset/IDCODE state");
        $finish;
    end
endmodule

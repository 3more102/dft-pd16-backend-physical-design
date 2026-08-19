`timescale 1ns/1ps
module tb_dft_pd16_top;
    logic clk=0, rst_n=0, start=0;
    logic [3:0] opcode=0, src_a=0, src_b=0, dst=0;
    logic [15:0] imm=0;
    logic busy, done; logic [15:0] result;
    logic test_mode=0, scan_enable=0; logic [3:0] scan_in=0, scan_out;
    logic lbist_enable=0, lbist_seed_load=0, lbist_clear_signature=0;
    logic [15:0] lbist_seed=16'hACE1, lbist_signature;

    always #5 clk = ~clk;

    dft_pd16_top dut (.*);

    task automatic issue(input [3:0] op, input [3:0] a, input [3:0] b,
                         input [3:0] d, input [15:0] im);
        begin
            @(negedge clk);
            opcode=op; src_a=a; src_b=b; dst=d; imm=im; start=1;
            @(negedge clk); start=0;
            wait(done); @(negedge clk);
        end
    endtask

    initial begin
        repeat (3) @(negedge clk); rst_n=1;
        issue(4'hA, 4'h0, 4'h0, 4'h1, 16'd7);   // r1=7
        issue(4'hA, 4'h0, 4'h0, 4'h2, 16'd5);   // r2=5
        issue(4'h0, 4'h1, 4'h2, 4'h3, 16'd0);   // r3=12
        if (result !== 16'd12) $fatal(1,"ADD failed result=%0d",result);

        lbist_seed_load=1; @(negedge clk); lbist_seed_load=0;
        lbist_clear_signature=1; @(negedge clk); lbist_clear_signature=0;
        lbist_enable=1; repeat(32) @(negedge clk); lbist_enable=0;
        $display("LBIST signature = 0x%04h", lbist_signature);
        $display("PASS");
        $finish;
    end
endmodule

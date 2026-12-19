`timescale 1ns/1ps
module misr16_tb;
    logic clk = 0, rst_n = 1, enable = 0, clear = 0;
    logic [15:0] data_in = 0;
    wire [15:0] signature;
    logic [15:0] expected = 0, sample = 16'hc05a;
    integer checks = 0;

    misr16 dut (.*);

    task automatic check(input logic [15:0] want);
        #1;
        if (signature !== want)
            $fatal(1, "signature=%h expected=%h", signature, want);
        checks++;
    endtask

    task automatic tick;
        #1 clk = 1;
        check(expected);
        #1 clk = 0;
    endtask

    initial begin
        #1 rst_n = 0;
        check(0);
        rst_n = 1;
        for (integer i = 0; i < 128; i++) begin
            sample = {sample[14:0], sample[15] ^ sample[13]};
            data_in = sample;
            enable = (i % 3 != 2);
            clear = (i % 17 == 10);
            check(expected);  // No change when clear/enable/data move between edges.
            if (clear)
                expected = 0;
            else if (enable)
                expected = (expected << 1) ^ (data_in << 1)
                         ^ {15'b0, expected[15] ^ data_in[15] ^ data_in[0]};
            tick();
        end

        enable = 1;
        clear = 0;
        data_in = 16'h1234;
        expected = (expected << 1) ^ (data_in << 1)
                 ^ {15'b0, expected[15] ^ data_in[15] ^ data_in[0]};
        tick();
        if (expected == 0)
            $fatal(1, "asynchronous reset test requires a nonzero signature");
        rst_n = 0;  // Reset must take effect without a rising clock.
        check(0);
        rst_n = 1;
        expected = 0;
        enable = 0;
        tick();
        $display("PASS: %0d MISR checks", checks);
        $finish;
    end
endmodule

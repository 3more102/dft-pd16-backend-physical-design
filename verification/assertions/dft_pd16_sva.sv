module dft_pd16_sva (
    input logic clk,
    input logic rst_n,
    input logic mbist_busy,
    input logic mbist_done,
    input logic mbist_fail
);
    default clocking cb @(posedge clk); endclocking
    default disable iff (!rst_n);

    // Done is a terminal pulse/status indication and must not overlap busy.
    ap_mbist_done_not_busy: assert property (mbist_done |-> !mbist_busy);
    // Once fail is observed during a run, this implementation keeps it sticky until next start/reset.
    ap_fail_sticky_while_busy: assert property ((mbist_busy && mbist_fail) |=> (mbist_fail || mbist_done));
endmodule

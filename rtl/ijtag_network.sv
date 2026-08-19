module ijtag_network #(
    parameter int INST0_W = 16,
    parameter int INST1_W = 16
) (
    input  logic tck,
    input  logic trst_n,
    input  logic capture,
    input  logic shift,
    input  logic update,
    input  logic si,
    output logic so,
    input  logic [INST0_W-1:0] instrument0_status,
    input  logic [INST1_W-1:0] instrument1_status
);
    // IEEE 1687-inspired educational network: each SIB can open a status
    // instrument segment. It demonstrates variable scan-path length, but is not
    // claimed as a complete PDL/ICL-qualified IJTAG implementation.
    logic sib0_so, sib1_si, sib1_so;
    logic open0, open1;
    logic [INST0_W-1:0] sh0;
    logic [INST1_W-1:0] sh1;
    logic tail0, tail1;

    ijtag_sib u_sib0(.tck(tck), .trst_n(trst_n), .capture(capture), .shift(shift),
                     .update(update), .si(si), .so(sib0_so), .segment_open(open0));

    always_ff @(posedge tck or negedge trst_n) begin
        if (!trst_n) begin
            sh0 <= '0;
            sh1 <= '0;
        end else begin
            if (capture) begin
                sh0 <= instrument0_status;
                sh1 <= instrument1_status;
            end else if (shift) begin
                if (open0) sh0 <= {sib0_so, sh0[INST0_W-1:1]};
                if (open1) sh1 <= {sib1_so, sh1[INST1_W-1:1]};
            end
        end
    end

    assign tail0 = open0 ? sh0[0] : sib0_so;
    assign sib1_si = tail0;
    ijtag_sib u_sib1(.tck(tck), .trst_n(trst_n), .capture(capture), .shift(shift),
                     .update(update), .si(sib1_si), .so(sib1_so), .segment_open(open1));
    assign tail1 = open1 ? sh1[0] : sib1_so;
    assign so = tail1;
endmodule

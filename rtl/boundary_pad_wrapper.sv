module boundary_pad_wrapper #(
    parameter int PAD_W = 8
) (
    input  logic [PAD_W-1:0] pad_in,
    output logic [PAD_W-1:0] pad_out,
    input  logic [PAD_W-1:0] functional_out,
    input  logic             boundary_extest,
    input  logic [(2*PAD_W)-1:0] boundary_update,
    output logic [(2*PAD_W)-1:0] boundary_capture
);
    always_comb begin
        pad_out = boundary_extest ? boundary_update[PAD_W-1:0] : functional_out;
        // Capture both observed pad inputs and the value currently driven out.
        boundary_capture = {pad_in, pad_out};
    end
endmodule

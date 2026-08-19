// Black-box integration template only. Excluded from the default RTL file list.
// Rename ports/module to match the generated SRAM macro in your PDK environment.
(* black_box *)
module sram_64x16_macro_stub (
    input  logic        CLK,
    input  logic        CEN,
    input  logic        WEN,
    input  logic [5:0]  A,
    input  logic [15:0] D,
    output logic [15:0] Q
);
endmodule

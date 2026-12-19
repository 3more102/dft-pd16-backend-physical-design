"""Elaborate the ALU without latches and prove its public outputs against an oracle."""
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest


RTL = Path(__file__).resolve().parents[1] / "rtl" / "alu16.sv"
YOSYS = os.environ.get("YOSYS") or shutil.which("yosys")
ORACLE = r"""
module alu_reference_check(input [15:0] a, b, input [3:0] op, output ok);
  wire [15:0] y;
  wire z, c, v;
  reg [15:0] expected;
  reg carry_expected, overflow_expected;
  wire signed [16:0] signed_a = {a[15], a};
  wire signed [16:0] signed_b = {b[15], b};
  reg signed [16:0] math_result;
  alu16 dut(.a(a), .b(b), .op(op), .y(y), .zero(z), .carry(c), .overflow(v));

  always @* begin
    math_result = 0;
    expected = 0;
    carry_expected = 0;
    overflow_expected = 0;
    case (op)
      4'h0: begin
        math_result = signed_a + signed_b;
        expected = math_result[15:0];
        carry_expected = ({1'b0,a} + {1'b0,b}) > 17'h0ffff;
        overflow_expected = (math_result > 32767) || (math_result < -32768);
      end
      4'h1: begin
        math_result = signed_a - signed_b;
        expected = math_result[15:0];
        carry_expected = a >= b;
        overflow_expected = (math_result > 32767) || (math_result < -32768);
      end
      4'h2: expected = a & b;
      4'h3: expected = a | b;
      4'h4: expected = a ^ b;
      4'h5: expected = a << b[3:0];
      4'h6: expected = a >> b[3:0];
      4'h7: begin
        math_result = signed_a >>> b[3:0];
        expected = math_result[15:0];
      end
      4'h8: expected = signed_a < signed_b;
      4'h9: expected = a < b;
      4'ha: expected = b;
      4'hb: expected = ~a;
      default: expected = 0;
    endcase
  end
  assign ok = y == expected && z == (expected == 0)
              && c == carry_expected && v == overflow_expected;
endmodule
"""


@unittest.skipUnless(YOSYS, "Yosys is required for ALU synthesis checks")
class AluCombinationalTest(unittest.TestCase):
    def run_yosys(self, work, commands):
        result = subprocess.run([YOSYS, "-Q", "-T", "-p", commands], cwd=work,
                                capture_output=True, text=True, check=False, timeout=30)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_proc_does_not_infer_a_latch(self):
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp)
            shutil.copyfile(RTL, work / "alu16.sv")
            self.run_yosys(work, "read_verilog -sv alu16.sv; hierarchy -check -top alu16; "
                                 "proc; check -assert; select -assert-none t:$dlatch")

    def test_all_binary_inputs_match_arithmetic_and_flag_oracle(self):
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp)
            shutil.copyfile(RTL, work / "alu16.sv")
            (work / "oracle.sv").write_text(ORACLE)
            self.run_yosys(work, "read_verilog -sv alu16.sv oracle.sv; "
                                 "hierarchy -check -top alu_reference_check; "
                                 "proc; flatten; opt; sat -verify -prove ok 1")


if __name__ == "__main__":
    unittest.main()

# Open-source synthesis/P&R starter

This path is for learning backend implementation with an open PDK. It does **not** claim to replace industrial DFT insertion or ATPG.

## Expected tools

- Yosys
- OpenROAD
- an installed liberty/LEF/tech LEF set (for example an open Sky130 installation)

## Environment variables

```bash
export LIBERTY=/path/to/sky130_fd_sc_hd__tt_025C_1v80.lib
export TECH_LEF=/path/to/sky130_fd_sc_hd.tlef
export CELL_LEF=/path/to/sky130_fd_sc_hd.lef
export SITE=unithd
```

Then run:

```bash
./run.sh
```

# Signoff checklist

## Functional / synthesis
- [ ] RTL lint clean or waivers documented
- [ ] functional regression passes
- [ ] no unintended latches
- [ ] all clocks/resets constrained
- [ ] synthesis constraints reviewed

## DFT
- [ ] pre-insertion DFT DRC clean
- [ ] intended scan chain count inserted
- [ ] post-insertion DFT DRC clean
- [ ] chain continuity verified
- [ ] stuck-at ATPG coverage reported
- [ ] transition ATPG coverage reported if flow supports it
- [ ] pattern simulation / verification completed
- [ ] functional equivalence with test controls disabled

## Physical design
- [ ] utilization and floorplan accepted
- [ ] power grid checks complete
- [ ] placement legal and congestion acceptable
- [ ] CTS skew/insertion delay accepted
- [ ] setup timing clean
- [ ] hold timing clean
- [ ] routing DRC clean in implementation tool
- [ ] antenna/fill handled as required

## Signoff
- [ ] extracted parasitics loaded
- [ ] MCMM/PVT timing clean
- [ ] SI/noise checks complete if required
- [ ] IR drop / EM checks complete
- [ ] foundry DRC clean
- [ ] LVS clean
- [ ] final DFT/scan checks after ECOs
- [ ] GDS/OASIS + netlist + constraints archived

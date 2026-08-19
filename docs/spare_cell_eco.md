# Spare-cell ECO Strategy

Place spare combinational/sequential cells in distributed clusters before route, tied off using the foundry-approved method. Record cell names and locations in the release database. Post-route functional ECOs should prefer spare cells when timing/routing allow, then re-run equivalence, setup/hold, SI, DRC, antenna, power-integrity and test-pattern impact checks.

Do not hard-code spare masters here: exact cells must come from the selected standard-cell library.

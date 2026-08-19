# MCMM strategy

Minimum signoff scenarios:

1. Functional setup — slow/max-delay + max RC.
2. Functional hold — fast/min-delay + min RC.
3. Scan shift — scan enable asserted at the selected ATE shift rate.
4. At-speed capture — scan enable deasserted with test-mode capture clocks.
5. JTAG — TCK timing isolated from the functional clock domain.

For every scenario archive: library set, RC corner, mode constraints, voltage/temperature encoded by the characterized library, WNS/TNS, violating endpoints and exceptions. Never merge results from different corners without preserving scenario names.

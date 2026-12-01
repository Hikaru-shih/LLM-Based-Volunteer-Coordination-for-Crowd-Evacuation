# Published choice data

The original 840-choice study and 480-choice information-control follow-up remain separate. Recorded choices are preserved without relabeling or exclusions. Original source files remain unchanged locally.

## Files

- original/choices.csv: block, phase, scenario, information and original action (840 rows).
- original/cells.csv: original condition-level counts, rates and reference probabilities.
- information_control/choices.csv: block, scenario, information, optionOrder, participate (1/0) and original decision (480 rows).
- information_control/cells.csv: original counts for all 48 factorial cells.
- information_control/scenario_counts.csv: original scenario totals by information condition.

Block denotes a scheduling block, not a human participant. The original study has 30 blocks; the follow-up has ten. Abstract A30/A70 identifies the failure-loss setting; R10/R50/R90 identifies assistance cost relative to that loss. Physical B2-B5 identifies the blocked-exit layout family; M1/M4 identifies the work-progress interval. These are simulated settings, not human injury or time scales. See the report for interpretation.

Information conditions are geometry_only, length_control (unrelated administrative information), and calibrated_forecast. Instruction order is participate_first or decline_first. Original payoff wording is numeric or contextual_equivalent.

Exports omit provider IDs, system fingerprints, hashes, exact timestamps and free-text explanations. This reduced release cannot independently reproduce the full raw-response audit or reason coding. Do not pool collections. Reported confidence intervals use scheduling-block resampling, not independent human observations. No experiment dates were changed.

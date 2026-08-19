# Termination study status

This report records the current internal research direction in a conservative form. Numbers below are exploratory and should not be read as cross-model or cross-framework validation.

## What has been established

- FM-1.5 over-run and FM-3.1 premature termination are distinct failure modes and must be measured separately.
- A final answer or a judge label alone is not enough to identify the first valid terminal state.
- An objective semantic/or executable oracle is the preferred primary instrument when a task contract exists.
- The MAST LLM judge is useful as a comparison instrument, but its recall for subtle termination cases must be calibrated before it is used as the sole endpoint.

## Current intervention line

The work progressed from a heuristic Termination-Awareness Monitor (TAM) to a Verified Termination Manager (VTM). VTM uses a terminal-looking state to trigger an independent PASS/FAIL/UNSURE check; only PASS permits an intervention stop.

## Exploratory evidence

- A small early TAM smoke exposed a premature-stop harm. That version is not treated as validated.
- A later VTM smoke avoided the observed harm on the tested traces, but the sample was small and a blind audit disagreed with the objective oracle.
- A repeated-run VTM study on a small AG2-based reconstruction showed a reduction in the objective over-run measure and no harm in shared-prefix replay; task-success non-inferiority and cross-instrument agreement remain to be established.

## Next validation gate

Before making a method claim, the project needs:

1. a frozen task contract and evaluator;
2. repeated paired runs across more than one task family;
3. objective success, over-run, premature-stop, and `HARMED` metrics;
4. task-clustered confidence intervals;
5. variant-blinded audit and a human-calibrated disagreement set;
6. a clear separation between natural-incidence and stress/reconstruction conditions.

## Public claim boundary

The current public claim is methodological: termination reliability should be measured with a contract-based trajectory protocol and evaluated for both benefit and harm. No general improvement claim is made here.

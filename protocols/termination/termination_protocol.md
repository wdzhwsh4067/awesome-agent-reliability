# Termination Reliability Protocol v0.1

## Scope

This protocol measures whether an agent stops at the right time. It is designed first for tasks with an objective or state-based completion oracle: coding tests, mathematical answers, database state, API state, or other verifiable end states.

## Two opposite failures

### FM-1.5 / over-run

The task reaches a valid terminal commitment at step `r*`, but the system continues with one or more unnecessary turns or actions.

Primary quantity:

```text
post_completion_turns = final_step - r*
```

The protocol must define which verification/confirmation turns are necessary before calling a continuation unnecessary.

### FM-3.1 / premature termination

The system declares completion before a valid terminal commitment or before the executable/state-based contract is satisfied.

Primary quantity:

```text
premature_stop = declared_done AND NOT terminal_contract_satisfied
```

These two modes must never be summed into one termination score.

## Measurement procedure

1. Normalize the raw run into the trajectory schema.
2. Define the task contract before inspecting intervention results.
3. Evaluate the contract after every relevant event.
4. Find the first valid terminal state `r*`.
5. Record the actual stop reason and all post-completion events.
6. Compare the final state with the task oracle.
7. Report objective results first; use blind human/LLM review for residual semantic cases.

## Completion contract

A domain-specific contract should include only predicates that can be justified from the available evidence. A generic template is:

```text
terminal_answer_committed
terminal_answer_type_valid
required_verification_present
no_open_request
external_state_consistent
```

For coding, `external_state_consistent` may be a hidden test suite. For math, it may be an independent re-derivation. For a stateful tool task, it may be a database or API state check.

## Intervention protocol

The intervention should be a manager-side or runtime-side toggle. The baseline and intervention arms must keep the same task set, model, prompt, framework, tool environment, and budget. The only causal difference should be whether the monitor acts on the verdict.

Recommended monitor states:

```text
CONTINUE  — a required contract predicate is missing
VERIFY    — a terminal-looking state requires an independent check
STOP      — the contract is satisfied and the stop is safe
ESCALATE  — the evidence is ambiguous; request human or stronger verification
```

## Primary metrics

- objective over-run rate and continuous `post_completion_turns`;
- premature-stop rate;
- task success and final-state correctness;
- `HARMED`: baseline correct but intervention wrong;
- stop precision and false-stop rate;
- tokens, tool calls, latency, and cost;
- repeated-trial `pass@k` and `pass^k`.

## Anti-gaming requirements

A claim that an intervention improves termination reliability is accepted only when:

1. the objective oracle shows the claimed direction;
2. task success is non-inferior within a pre-stated margin;
3. `HARMED` is reported and bounded;
4. a variant-blinded audit agrees or explains the disagreement;
5. the result survives repeated runs and task-clustered confidence intervals;
6. the MAST/LLM judge is treated as secondary when its calibration is weak.

## Recommended report format

```text
condition | n | success | over-run | premature | HARMED | mean post-completion turns | cost
```

Always include a paired transition table and a list of disagreement cases.

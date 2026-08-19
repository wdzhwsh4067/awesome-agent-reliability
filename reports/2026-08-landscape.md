# Agent reliability GitHub landscape — 2026-08-19

This is the initial landscape snapshot for this repository. It is a research-positioning document, not a claim that the listed projects are directly comparable.

## Closest public resources

- [awesome-auditable-ai](https://github.com/yzhao062/awesome-auditable-ai): a broad reliability/audit map covering monitoring, robustness, attribution, decision records, benchmarks, and standards.
- [awesome-agent-trajectory](https://github.com/YintongHuo/awesome-agent-trajectory): a trajectory-analysis and benchmark collection, including step-level process quality and failure attribution.
- [awesome-loop-engineering](https://github.com/ChaoYue0307/awesome-loop-engineering): a broad catalogue of reliable agent loops and operational patterns.
- [awesome-ai-agent-evaluation](https://github.com/SeaOtterAI/awesome-ai-agent-evaluation) and [awesome-evals](https://github.com/benchflow-ai/awesome-evals): general agent evaluation and tooling maps.

## Strong benchmark or infrastructure neighbours

- [MAST](https://github.com/multi-agent-systems-failure-taxonomy/MAST): failure taxonomy and annotated multi-agent traces.
- [CAR-bench](https://github.com/CAR-bench/car-bench): stateful multi-turn tool use, uncertainty, policy compliance, and repeated-run consistency.
- [AgentSynth](https://github.com/agentsynth/agentsynth): outcome-verified scenarios, repeated trials, multiple environments, and CI regression gates.
- [ClawBench](https://github.com/openclaw/shellbench): full-stack trajectory scoring, repeated runs, confidence intervals, variance analysis, and failure modes.
- [LongCLI-Bench](https://github.com/finyorko/longcli-bench): long-horizon CLI programming with step-level and regression metrics.
- [Long-Horizon Terminal-Bench](https://github.com/zli12321/LHTB): sustained work in stateful terminal environments with hidden artifact verifiers.
- [RuVerBench](https://github.com/THU-KEG/RuVerBench): reliability of rubric verification by LLM judges.

## Positioning gap

The field has many lists, platforms, and domain benchmarks, but the following combination is still under-specified:

```text
shared trajectory schema
+ task-specific completion contracts
+ first-violation and propagation analysis
+ objective oracle before LLM judge
+ runtime intervention with paired causal evaluation
+ explicit HARMED / false-stop accounting
```

This repository will focus on that combination. The goal is not to compete with every benchmark on task count. The goal is to provide the evidence and protocol layer that other agent benchmarks can adopt.

## Initial research wedge

1. termination reliability: FM-1.5 versus FM-3.1;
2. verification reliability: whether evidence actually supports completion;
3. action consistency: whether reasoning, planned action, tool call, and result agree;
4. failure attribution: where the first contract violation entered the trajectory;
5. intervention efficacy: whether acting on a monitor signal improves outcome without introducing harm.

## Research claim to test

> Final task success and LLM-judge labels are insufficient to characterize long-horizon agent reliability. A contract-based, event-level protocol can expose termination and verification failures, quantify propagation and recovery, and evaluate interventions with objective evidence.

This is a hypothesis for the research program, not a validated result.

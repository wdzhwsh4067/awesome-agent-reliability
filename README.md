# Awesome Agent Reliability

**A living map and executable protocol for evaluating, diagnosing, and controlling long-horizon LLM agents.**

> Reliability should not be reduced to one final score. We need to know whether an agent reached a valid terminal state, whether it verified its claims, which step first violated the task contract, how the error propagated, and whether an intervention improved the final outcome without creating new harm.

中文简介：这是一个面向长时程 LLM Agent 的可靠性研究入口，连接论文、数据集、benchmark、trajectory schema、可执行评测协议和 runtime intervention。当前第一条主线是 **contract-based trajectory reliability**，从 termination reliability 开始，逐步扩展到 verification、action consistency、failure attribution 和 recovery。

## Why this repository exists

The field already has strong but fragmented resources:

- [MAST](https://github.com/multi-agent-systems-failure-taxonomy/MAST) provides a multi-agent failure taxonomy and annotated traces.
- [CAR-bench](https://github.com/CAR-bench/car-bench), [agentsynth](https://github.com/agentsynth/agentsynth), and [ClawBench](https://github.com/openclaw/shellbench) make repeated-run reliability, stateful tool use, or full-stack trajectory scoring more concrete.
- [awesome-auditable-ai](https://github.com/yzhao062/awesome-auditable-ai) and [awesome-agent-trajectory](https://github.com/YintongHuo/awesome-agent-trajectory) curate the surrounding literature and tools.

What is still missing is a shared, evidence-graded bridge between:

```text
task contract → per-round validation → first violation → propagation/recovery → final outcome
```

This repository is intended to become that bridge.

## Research thesis

> **Contract-Based Trajectory Reliability:** an agent is reliable when its trajectory satisfies task-specific operational contracts throughout execution, reaches a valid terminal state, and remains stable across repeated trials under bounded cost and risk.

The initial protocol focuses on objective or executable tasks, where correctness can be checked without making a subjective LLM judge the primary authority.

## Current scope

### Reliability dimensions

| Dimension | Initial operational question |
|---|---|
| Termination | Did the system stop after a valid completion, or before completion? |
| Verification | Did it run an appropriate check, and did the evidence support the claim? |
| Action consistency | Did the actual tool action match the stated plan and preconditions? |
| State integrity | Did memory/context remain grounded in current, supported state? |
| Coordination | Did agents hand off, acknowledge, and act on shared state correctly? |
| Recovery | After a fault, did the system contain the error and return to a valid state? |

### Primary metrics

- task success and final-state correctness;
- `pass@k` versus `pass^k` across repeated trials;
- first violation step and responsible component;
- post-completion turns and premature-stop rate;
- verification coverage and action-contract compliance;
- recovery success and `HARMED` count;
- tokens, tool calls, latency, and cost;
- objective-oracle versus judge/human agreement.

## Repository map

| Path | Purpose |
|---|---|
| [`registry/`](registry/) | Machine-readable benchmark and resource registry |
| [`schemas/trajectory_schema.json`](schemas/trajectory_schema.json) | Normalized trajectory/event schema |
| [`protocols/termination/`](protocols/termination/) | Termination reliability protocol and metrics |
| [`taxonomy/mast-crosswalk.md`](taxonomy/mast-crosswalk.md) | MAST-to-operational-contract mapping |
| [`reports/2026-08-landscape.md`](reports/2026-08-landscape.md) | GitHub landscape and research gap snapshot |
| [`reports/termination-study-status.md`](reports/termination-study-status.md) | Preliminary termination-study status, clearly marked as exploratory |
| [`weekly-digest/`](weekly-digest/) | Living research updates |
| [`tools/`](tools/) | Lightweight validation and data-quality utilities |

## The first protocol: termination reliability

We distinguish two opposite failure modes:

- **FM-1.5 / over-run:** a correct terminal commitment has been reached, but the system continues with unnecessary turns.
- **FM-3.1 / premature termination:** the system declares completion before the task is complete.

The primary measurement is trajectory-based: identify the first valid terminal state, then measure what happens afterward. A judge may be useful for residual semantic cases, but it is reported as a secondary instrument when an executable oracle is available.

See [`protocols/termination/termination_protocol.md`](protocols/termination/termination_protocol.md).

## Evidence policy

Every registry entry should state:

1. what is being evaluated;
2. whether the environment is stateful and long-horizon;
3. whether a deterministic or executable oracle exists;
4. whether an LLM judge is required;
5. whether traces, code, and data are public;
6. what is directly verified versus only reported by the source;
7. the known limitations and scope.

We do not treat a leaderboard score, an LLM-judge label, or a single-run result as sufficient evidence of reliability.

## Roadmap

- **v0.1:** landscape, registry, MAST crosswalk, normalized trajectory schema, termination protocol.
- **v0.2:** executable termination evaluator and public baseline traces.
- **v0.3:** verification and action-consistency contracts; human-calibrated disagreement set.
- **v0.4:** paired intervention protocol with repeated runs, confidence intervals, cost, and harm analysis.
- **v1.0:** multi-domain benchmark and a reproducible reliability leaderboard.

## Contributing

Please read [`CONTRIBUTING.md`](CONTRIBUTING.md). New resources should include a working primary link, a concise evidence card, and an explicit limitation note.

## Citation

If you use this repository, please cite [`CITATION.cff`](CITATION.cff). The repository is an evolving research artefact; versioned releases should be cited whenever possible.

## Status

This is an early public research repository. The protocol and preliminary results are intentionally conservative and should not be read as a claim that any intervention is already validated across models, frameworks, or domains.

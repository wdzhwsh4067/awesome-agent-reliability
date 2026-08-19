# Reliability protocols

The protocols in this directory turn broad failure concepts into operational contracts that can be checked against a trajectory.

## Design principles

1. Use the strongest available oracle: executable or state-based checks before human or LLM judgement.
2. Separate failure detection from failure attribution and from intervention efficacy.
3. Identify the first violation, not only the final manifestation.
4. Report both success and harm: a monitor that reduces one symptom by causing premature stops is not reliable.
5. Keep judge calibration separate from the data used to claim an intervention effect.

## Protocol families

- [Termination reliability](termination/termination_protocol.md)
- Verification reliability (planned)
- Action-reasoning consistency (planned)
- State/memory integrity (planned)
- Multi-agent coordination (planned)
- Recovery and fault containment (planned)

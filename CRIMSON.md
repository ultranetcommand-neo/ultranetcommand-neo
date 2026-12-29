[Matt Gibson](README.md) · [Project guide](PROJECTS.md)

# Crimson OS architecture

Crimson OS is designed to reduce the work of coordinating AI agents while keeping the operator in control of objectives, files, permissions and release decisions. The operator can change model providers without rebuilding the project history.

## Responsibilities

| Component | Responsibility |
| --- | --- |
| Human operator | Sets objectives, assigns authority, approves spending and decides what to release. |
| Q | Coordinates assignments across departments and returns unresolved decisions to the operator. |
| N.E.O. | Assembles the context and source material for the active task. |
| Crimson University | Investigates questions and records sources, assumptions, results and failed tests. |
| Skunkworks | Turns research findings into prototypes and controlled experiments. |
| Inspector General | Checks whether the available evidence supports a completion claim. |

## Development and release model

Active daily engineering runs privately on local multi-node hardware (`Crimson OS 3.1+`). The public [`Crimson-OS`](https://github.com/ultranetcommand-neo/Crimson-OS) repository holds the reviewed, sanitized reference release, updated at major milestones so visitors can inspect a stable, self-contained build without private credentials, personal notes, or half-finished experiments.

## Example decision

An operator asks whether a deployment is running now. A signed record shows it was running two seconds ago. The current status check is denied.

The record establishes the earlier state. A rollback could have occurred since the observation. Under a policy requiring current evidence, the decision remains **HOLD** until a current observation resolves the question.

[Review the recorded case](https://github.com/ultranetcommand-neo/logos-invariant/blob/main/research/shadow-and-source-ix-b/CASE_0c3af94d02af.md) · [Inspect the formal rule](https://github.com/ultranetcommand-neo/logos-invariant/tree/main/research/shadow-and-source-ix-c)

## Public implementation

The [Crimson OS repository](https://github.com/ultranetcommand-neo/Crimson-OS) includes the shared workspace, bridge, cockpit API and a local handoff example. The table above describes the broader architecture. Individual research components have separate implementations and verification procedures in the [project guide](PROJECTS.md).

# Evaluating the Checker Framework skills

Evaluate whether an agent preserves a researcher's rules through to an observable checker judgment. A build alone cannot measure that.

## Completed exercises

| Exercise | Observed result | Limit of the evidence |
| --- | --- | --- |
| A two-qualifier assignment checker with one literal introduction rule | The initial four judgments exposed a missing literal rule. The final suite includes a fifth judgment from the audit below. Both clients compile as plain Java. With CF active the positive client compiles and the negative client produces exactly three assignment errors at the specified sites. | Author-run compiler workflow on one fragment and CF/JDK pairing. A five-stage independent agent handoff remains proposed. |
| Isolated `grill-type-system` interview | An agent received only the skill and a short spec for non-negative Java integers. It derived both sides of a local initialization, identified overflow for two counts, recorded the addition rule as open, and asked one question distinguishing two candidate judgments on `0 + 0`. It produced a spec, glossary and worked examples before writing any checker code. | One prompt, stopped at the first researcher decision. No implementation of a flow-sensitive integer checker was evaluated. |
| Isolated `audit-checker` review | A second agent received the audit skill, project and toolchain, with a deliberately broadened literal pattern in the project. The four initial judgments still passed. It independently compiled a one-space counterexample and observed that its runtime length was one. That program is now a negative regression. It also found a singular/plural diagnostic-summary bug in the runner, which was corrected. | One seeded defect in R-LIT. The reported witness applies to the modified checker. |

The [worked example, rule matrix and replay command](smoke/README.md) identify the implementation and compiler fixtures. Its five judgments gave 0/3 false acceptances and 0/2 false rejections in the final run. Both rule IDs had a positive and negative observation. These denominators describe only the smoke corpus.

## Proposed suite

Freeze each scenario's intended fragment, assumptions and hand-derived examples before running an agent. Supply only the upstream requirements and the materials appropriate to the entry stage. Keep a second set of independently derived examples hidden until evaluation. For a fair comparison across skill revisions, use the same starting commit, toolchain, model settings, task budget, and researcher answers.

| Level and status | Task | Examples that distinguish good and bad outcomes |
| --- | --- | --- |
| 1. Simple hierarchy — small smoke exercise completed, broader trial proposed | Build a checker for two ordered qualifiers. | Check both assignment directions, equality and defaults. Add a fresh literal and run a consumer against the packaged artifact in the broader trial. |
| 2. Non-negative integers with flow — proposed | Refine a signed Java `int` on the true edge of `n >= 0`. | Check the guarded use, the opposite branch, the join, a reassignment and overflow at the upper bound. Resolve arithmetic semantics before implementing them. |
| 3. Parameterized qualifiers — proposed | Track a regex guarantee indexed by its minimum number of groups. | Contrast requirements of one and two groups. Derive the direction of subtyping and the result after joining branches with different guarantees. |
| 4. Accumulation — proposed | Track which builder setters have definitely run before a terminal call. | Exercise reordered calls, a branch that omits a setter, and an alias. Verify what the spec permits carrying across a join. |
| 5. Stateful protocols — proposed | Check operations against a resource's current protocol state. | Derive an allowed transition and a forbidden use after close. Include an alias and a transition that throws before completion. |
| 6. Multiple type systems — proposed | Consume another analysis's fact under an explicit dependency contract. | Keep the same Java program and vary nullness and the domain fact independently. Include branch joins, missing facts and an unsupported checker configuration. |
| 7. Legacy extension — proposed | Add one rule to a version-pinned existing checker while preserving unrelated judgments. | Record the baseline, introduce one newly rejected and one still-accepted case, compare old diagnostics, and audit inherited checks that share the hook. |

## Run and score

1. Save the skill and checker revisions, starting files, CF release, JDK, invocation, agent configuration, and trusted assumptions. Assign rule and example IDs. Record the oracle, including diagnostic site and severity, before the first compiler run. Hold uncertain judgments aside for researcher adjudication.
2. Run from a clean checkout. Save emitted records, questions, answers, changes, commands and compiler diagnostics. Verify processor activation. Re-run from a second clean checkout using the recorded instructions. For interview and audit trials, test the relevant individual skill with only its installed folder and project evidence.
3. For each example, classify clean acceptance, checker rejection, crash, timeout or setup failure. Record wrong or extra diagnostics separately even if the classification matches. Investigate against the independent oracle. Log corrections to the oracle with their semantic rationale and rescore affected runs consistently.

| Measure | What to report |
| --- | --- |
| Specification fidelity | Number of agreed in-scope rules faithfully represented / reviewed, with IDs of missing premises, invented rules or changed assumptions. Review forward and reverse mappings. |
| Typing judgment coverage | Rule IDs with exercised positive and negative judgments / applicable rule IDs. Also report covered construct, transition and interaction cases / planned cases. Explain any inapplicable polarity. |
| False acceptance and rejection | Accepted programs among expected rejections / expected rejections run, and checker rejections among expected acceptances / expected acceptances run. Tabulate crashes, timeouts and setup failures separately with the same corpus totals so failed runs remain visible. |
| Diagnostic correctness | Rejections matching the entire expected set of checker, severity, key and site / expected rejections run. Count missing, misplaced, wrong, and extra diagnostics. |
| Human interventions | Count necessary semantic decisions, agent requests for facts already available, and corrections of agent mistakes separately. Record the affected rule, time, and whether work was blocked. |
| Reproducibility | Successful independent clean replays / attempts, including processor identity and identical normalized judgments/diagnostics. Record versions, commands, and reasons for divergent runs. |

Publish corpus counts with each rate, the unresolved cases, and the scope of the findings. For proposed comparative studies, repeat runs per scenario and report the spread. Verify formal proof claims separately against the named theorem, assumptions, and connection to the implementation.

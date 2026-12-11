# Type system for {property}

## User guarantee

For a program in {Java fragment} accepted under {checking configuration}, every {relevant runtime event/value} satisfies {property}, assuming {trusted contracts and execution model}. Explain the consequence for a user and illustrate how to annotate a small client. Record the spec revision and sources, including section, equation, or theorem identifiers.

## Representation and judgments

Give each qualifier a meaning over concrete values, objects, or traces. Draw the order (label the direction), identify extrema, explain annotation elements and bounds, and derive one join. Define the environments, heap or abstract store, and judgments used below. Specify the meaning of missing annotations at each relevant location and the behavior of unchecked code.

| Stable rule ID | Source and status (stated, derived, proposed, open) | Premises and side conditions | Conclusion, state change or failed premise | Examples |
| --- | --- | --- | --- | --- |
| {R-id} | {source locator and status} | {types, facts, alias/effect conditions} | {judgment and successor states} | {E-ids} |

## Scope and boundaries

Describe introduction, assignment, calls and exits, branching and loops wherever applicable. Record interactions with other analyses, casts, unsupported constructs, external code and suppression assumptions. For each exclusion, state who must enforce it and what a user observes if they cross it.

## Decisions and open questions

| Question or decision | Smallest distinguishing program and candidate results | Researcher decision or pending status | Affected rule and example IDs |
| --- | --- | --- | --- |
| {Q-id or ADR reference} | {case} | {rationale or outstanding question} | {IDs} |

Give the agreed fragment that can proceed to design. Keep superseded IDs and link their replacements.

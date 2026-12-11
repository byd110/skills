# Design for {checker or extension}

## Target and starting point

Name the agreed rules and examples, legacy revision or greenfield baseline, CF and JDK versions, build/test entry points, distributed artifacts and consumer invocation. Identify existing behavior on a representative program and intentional changes.

## Architecture decision

| Candidate | Example or requirement that determines fit | Decision and evidence at the target revision |
| --- | --- | --- |
| {existing checker, Subtyping Checker, specialized base, legacy extension, or custom checker} | {E-id or constraint} | {reason and source path/symbol} |

## Path through the checker

Trace an example from annotation/default through effective type, store if needed, and check to diagnostic. For each reused or custom component, give its inputs, output, how the checker activates it, and the inheritance or library assumption it relies on. For flow, show transfer, invalidation and join on a representative path. Record model loading and packaging where relevant.

## Verification and delivery

Reference the rule matrix. Name the positive and negative controls, focused and regression commands and how to prove processor activation. Sequence vertical tickets by dependency and name the example each delivers. List open semantic decisions, the affected tickets and the required researcher input.

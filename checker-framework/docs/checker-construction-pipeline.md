# From a semantic claim to a checked Java program

The researcher owns the meaning of the qualifiers and the judgments. The agent traces those judgments through Java, identifies missing premises, implements agreed behavior, and collects evidence. A proposed alternative becomes a rule when its authority is recorded, such as a cited definition or a researcher decision.

## Enter at the first missing piece of evidence

| Starting point | Work to do | Ready to hand off when… |
| --- | --- | --- |
| Paper or informal idea | Use [grill-type-system](../skills/grill-type-system/SKILL.md). Write the guarantee as it would appear in a user's manual and apply the rules by hand. | Each agreed rule has a source or decision and worked examples. Open questions identify the slices they block. |
| Specified checker | Use [design-checker](../skills/design-checker/SKILL.md). Trace each premise to existing CF behavior or an extension and a compiler observation. | The design identifies a compatible release, a minimal architecture, and a first independently testable ticket. |
| Ready ticket | Use [implement-checker](../skills/implement-checker/SKILL.md). Establish the compiler harness, then complete one rule through its diagnostic and fixture. | A fresh invocation can reproduce the result and the matrix points to the actual code. |
| Unexpected judgment | Use [checker-tdd](../skills/checker-tdd/SKILL.md). Compare a reduced client with the hand derivation, correct the first divergence, and rerun the original case. | Both sides of the rule boundary and regressions match their oracles with the processor active. |
| Claim about a checker | Use [audit-checker](../skills/audit-checker/SKILL.md). Re-derive judgments, inspect assumptions, run witnesses, and specify missing obligations. | Each claim has a disposition, a basis and a stated scope. |

For legacy work, start with the shipped artifact, its invocation, and a small client at the baseline revision. Record its behavior and compare the affected rule with the intended spec. An existing test can preserve a historical bug. If intent is clear, go directly to the regression. If a fix requires choosing a new interpretation, take that question back to the researcher.

## Working records

Use the checker project's existing records when they contain the same information. Otherwise, start with the following templates.

- The [type-system specification](../templates/TYPE-SYSTEM.md) names the guarantee, rule IDs, sources and conditions. The [glossary](../templates/GLOSSARY.md) reconciles notation and terminology.
- The [worked examples](../templates/EXAMPLES.md) keep the independent oracle: premises, program point, state transition, judgment and explanation. Preserve example IDs when the compiler fixtures move.
- The [design](../templates/CHECKER-DESIGN.md) explains component choices. The [rule matrix](../templates/RULE-MAPPING.md) relates each interpretation to code, positive and negative tests, assumptions and proof status. The [ticket](../templates/ticket.md) selects an end-to-end behavior from that matrix and records its dependencies.
- An ADR records a consequential choice and the alternatives it ruled out. If a rule changes, retain its identity or supersession record, re-derive affected examples, and update their tickets, tests, documentation and proof obligations together.

For a concrete handoff, follow R-LIT from the [worked smoke example](../evals/smoke/README.md) to the literal annotation and the two compiler sites. If the checker accepts another literal under that rule, diagnose its introduction before changing assignment subtyping.

## Interpreting the evidence

| Question | Appropriate evidence |
| --- | --- |
| Do the rules enforce the intended semantic property? | Define the concrete property and execution assumptions. A legal derivation with a violating execution refutes the scoped claim. Record any preservation argument and its open premises. |
| Does the implementation follow the formal specification? | Trace premises, conclusions and side conditions in both directions between rules and code. Include inherited behavior and interactions. |
| Does the engineered checker run as specified? | Reproducible compiler invocation, version pins, processor activation, correct resource loading, diagnostics and packaging. |
| What did the experiments show? | Report the corpus, oracle, observed classifications and diagnostics, denominator, and run failures. State the untested fragment. |
| What has been proved? | Identify a theorem, definitions, hypotheses and proof status. For a mechanized result give artifact revision, theorem name and assumptions. To extend a model theorem to the Java checker, justify correspondence for the relevant implementation. |

The matrix can name candidate contracts or lemmas, for example that each incoming concrete state is represented by the output of a store join. Record the implementation method, abstraction relation, and proof obligation. Turning that into a verified contract requires further work. A passing suite measures behavior on its examples and leaves the general soundness claim open.

## Sources and revisions

The procedures and evaluation fixtures here are original. The following sources informed their design. Consult the matching revision for the target project before choosing an API or a section number.

| Source consulted | Revision and what was checked |
| --- | --- |
| [Checker Framework Manual, construction chapter](https://checkerframework.org/releases/4.5.0/manual/manual.html#creating-a-checker) | Version **4.5.0**, dated 2026-12-01. Verified chapter 37 and its numbered sections in the rendered manual. §37.4 starts with user documentation and manual judgments, then exercises the hierarchy, processor and harness before additional rules. §§37.5–37.9 cover qualifiers, compiler integration, use rules, introduction, and refinement. §§37.10–37.13 cover library models, testing, debugging, and documentation. Chapter 30 describes the Subtyping Checker and §33.5 covers defaults. |
| [Checker Framework API](https://checkerframework.org/releases/4.5.0/api/) | **4.5.0** API index and release Javadoc for `QualifierHierarchy`, `TypeHierarchy`, `BaseTypeVisitor`, the annotated type factories, annotators, `CFTransfer`, and `QualifierForLiterals`. Check source dispatch as well as method signatures. |
| [Checker Framework source](https://github.com/typetools/checker-framework/tree/dd4e082c80521362596529a455f0f30e2a8f3e10) | Tag `checker-framework-4.5.0`, commit `dd4e082c80521362596529a455f0f30e2a8f3e10`. Inspected the Subtyping Checker and qualifier loader, base visitor, literal annotator, regex factory, accumulation classes and the compiler-test conventions in `checker/tests/README.md`. |
| [Standalone checker template](https://github.com/typetools/templatefora-checker/tree/f67f812a607846f874630b908dbe635b2f645ca1) | Commit `f67f812a607846f874630b908dbe635b2f645ca1`. The build declares CF 4.5.0 and Java 21 source compatibility. The checker class, qualifier artifact, Gradle dependencies, per-directory JUnit runner and assignment fixture illustrate a standalone layout. |
| [Matt Pocock's skills](https://github.com/mattpocock/skills/tree/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills) | Package **1.3.2**, commit `fe3b143d813e0d9f0b22531e4e4c5f239745d643`. Read the skill bodies for `grill-with-docs`, `grilling`, `domain-modeling`, `to-spec`, `to-tickets`, `implement`, `implement-spec`, `tdd`, `diagnosing-bugs`, `code-review` and `writing-for-agents`. This set adapts interviews and decision records to semantic disagreements, vertical tickets to compiler judgments, and independent review to spec fidelity and soundness risks. |
| [Agent Skills specification](https://agentskills.io/specification) and [specification source](https://github.com/agentskills/agentskills/blob/83021e2be457a9b6679148719c1f6074f0ad975e/docs/specification.mdx) | Commit `83021e2be457a9b6679148719c1f6074f0ad975e`. Checked directory naming, required frontmatter, field constraints, relative references, and progressive disclosure. |

## Possible specializations

Keep a specialization inside its parent workflow until repeated use reveals a distinct input, output and completion test. Candidates include:

- **Before design:** existing checker inspection for legacy baselines, and implementation task planning for larger rule graphs.
- **During implementation:** checker scaffolding, qualifier implementation, type-rule implementation, type introduction, dataflow implementation and library modeling.
- **During verification and release:** checker debugging, packaging and checker documentation.

Promote one when real tickets demonstrate a repeated procedure that can be evaluated independently.

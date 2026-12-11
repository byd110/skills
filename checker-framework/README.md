# Checker Framework skills

Start with a typing judgment you need to explain. The five skills work from a paper, a few agreed examples, or an existing checker with a regression. They exchange ordinary project files, so a researcher can review a decision and resume at any stage.

| When you have… | Use | What you get |
| --- | --- | --- |
| A proposed guarantee or conflicting interpretations | [grill-type-system](skills/grill-type-system/SKILL.md) | A user-facing specification, a glossary, and hand-derived judgments |
| Agreed rules and a Java fragment | [design-checker](skills/design-checker/SKILL.md) | A version-specific design, rule mapping, and testable tickets |
| A design and a ready ticket | [implement-checker](skills/implement-checker/SKILL.md) | A reproducible checker increment and updated evidence |
| One new judgment or a misclassified program | [checker-tdd](skills/checker-tdd/SKILL.md) | Compiler fixtures, diagnostic expectations, and a verified change |
| A checker and a claim to assess | [audit-checker](skills/audit-checker/SKILL.md) | Independent findings, witnesses, and outstanding proof obligations |

## Install and use

Copy the entire directory for each desired skill from `checker-framework/skills/` into your agent's skill directory. For example, from the repository root, with a Codex user skill directory at its default location and the skill name available:

```sh
mkdir -p ~/.codex/skills
cp -R checker-framework/skills/grill-type-system ~/.codex/skills/
```

Each skill includes the instructions it needs when installed alone. The [templates](templates/) are optional starting points for files in the **checker project**. Keep existing project layouts and identifiers when extending a checker.

- “Use `$grill-type-system` on these rules. Work through one legal assignment and one illegal assignment before proposing a design.”
- “Use `$checker-tdd` on this legacy checker. Rule R-07 says a write through an alias invalidates a field refinement. Here is the accepted program that should fail.”
- “Use `$audit-checker` to review the claim in this release against its implementation, including its unchecked library boundary.”

See the [construction pipeline](docs/checker-construction-pipeline.md) for handoffs, source revisions, and future work. The [evaluation plan and smoke run](evals/README.md) show how to check outcomes.

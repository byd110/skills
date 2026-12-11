# A two-qualifier checker for string assignments

This worked slice checks five judgments about local initializers. It uses CF 4.5.0's Subtyping Checker and two qualifier declarations.

## Specification and design

The domain here consists of non-null strings supplied at method entry and ordinary string literals. `EmptyText` denotes the singleton set containing the empty string. `AnyText` denotes all strings in the domain. In a client that satisfies its parameter contracts, an accepted initializer for an `@EmptyText String` local must be empty. The fragment contains no nulls, heap updates, casts, calls, or later assignments. The invocation checks source outside this fragment too, but the experiment makes no guarantee about it.

- **R-ASSIGN.** With order `EmptyText ≤ AnyText` and reflexivity, accept a local initializer if its qualifier is below the declaration's qualifier.
- **R-LIT.** The empty string literal has qualifier `EmptyText`. Other ordinary string literals have qualifier `AnyText`.

| Example | Derivation at the initializer | Expected observation |
| --- | --- | --- |
| E-WIDEN | The parameter has type EmptyText. R-ASSIGN permits EmptyText ≤ AnyText. | Accept |
| E-NARROW | The parameter has type AnyText. R-ASSIGN requires AnyText ≤ EmptyText, which fails. | Assignment error at `narrow`'s initializer |
| E-EMPTY | R-LIT gives EmptyText for `""`. R-ASSIGN permits equality. | Accept |
| E-TEXT | R-LIT gives AnyText for `"x"`. The required subtype premise fails. | Assignment error at `other`'s initializer |
| E-SPACE | A single space has length one. R-LIT gives AnyText for `" "`, and narrowing fails. | Assignment error at `space`'s initializer |

The environment retains both parameter types throughout their respective straight-line methods. No flow fact changes a judgment. Slice 1 establishes both hierarchy directions. Slice 2 depends on slice 1 and introduces the literal rule.

| Rule | Implementation | Positive / negative regression | Assumptions | Evidence / proof status |
| --- | --- | --- | --- | --- |
| R-ASSIGN | [AnyText](AnyText.java), [EmptyText](EmptyText.java) and inherited `BaseTypeVisitor.visitVariable` / `commonAssignmentCheck` at CF 4.5.0 | [E-WIDEN](Accepted.java) / [E-NARROW](Rejected.java) | Declared parameter types hold at entry | Compiler pair exercised. Runtime guarantee unproved. |
| R-LIT | [EmptyText's literal pattern](EmptyText.java), inherited `LiteralTreeAnnotator.visitLiteral` and the default qualifier in [AnyText](AnyText.java) | [E-EMPTY](Accepted.java) / [E-TEXT and E-SPACE](Rejected.java) through R-ASSIGN | Ordinary non-null string literals in the specified fragment | Compiler cases exercised. Correspondence between all literals and the rule unproved. |

## Reproduce

Use Python 3, a JDK 21 with `java` and `javac` from that JDK on PATH, and the unpacked [CF 4.5.0 distribution](https://checkerframework.org/checker-framework-4.5.0.zip). The release ZIP used here has SHA-256 `4edaeac5ca8993fd4c8e998f0216a89d04917433cb3c8e5add833df4658d4126`. From the repository root:

```sh
python3 checker-framework/evals/smoke/run.py /path/to/checker-framework-4.5.0
```

The [runner](run.py) compiles both clients with processing disabled, then invokes the named processor separately on the accepted and rejected clients. It checks the processor trace, exit code, diagnostic severity, key, source line, and absence of extra output. The three expected compiler errors produce a passing harness result.

**Observed on OpenJDK 21.0.12.1 and CF 4.5.0.** In the initial four-case suite, plain compilation passed and the negative client produced two expected diagnostics. The positive client failed with `[assignment]` at E-EMPTY. Adding `@QualifierForLiterals(stringPatterns = "^$")` to EmptyText made the positive client compile cleanly and preserved both negative diagnostics. To replay red, omit that annotation in a temporary copy of the fixture directory and run its copy of the runner.

E-SPACE came from an independent audit of a deliberately modified checker in which the pattern was `^ *$`. The original four cases passed there. The auditor reproduced acceptance of a one-space string, which violates the singleton guarantee. E-SPACE makes the final suite detect this change. To repeat the audit regression, substitute the space-accepting pattern in a scratch copy and run its copy of the runner.

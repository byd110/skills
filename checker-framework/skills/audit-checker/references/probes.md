# Probes for a claimed guarantee

For each applicable row, choose a small legal Java program, derive its judgment, then predict one edit that crosses the rule boundary. Compare with the actual compiler and keep a decisive witness. A failure outside the supported fragment matters when the published claim includes it or users can enter it without the documented boundary behavior.

| Surface | Discriminating probe or obligation |
| --- | --- |
| Assignment, mutation and aliases | Refine a field through one reference, write through another, then read the first. Which concrete locations may coincide? Every retained fact must still hold. Distinguish rebinding a local from mutating its referent. |
| Method effects | Repeat a use after a pure call and after an unknown effectful call. Check preconditions at callers and postconditions at all promised exits. Include aliasing between receiver and argument. |
| Branch, loop, exception | Refine on exactly one branch and consume after the join. Reassign on a loop back edge or exit by throwing before a postcondition is established. Check zero iterations, catch and finally edges. |
| Constructors and inheritance | Try a read or virtual call during partial initialization. Invoke an override through a supertype and compare accepted inputs and promised results/effects. |
| Generics, arrays and casts | Pass the same mutable value through a type parameter or wildcard; attempt a write and a read. Inspect unchecked conversions, array stores and how a narrowing qualifier cast affects the claim. |
| External and unchecked code | Move a method implementation behind a separately compiled signature, then vary its stub, overload or effect. Record the trust assumption or the checker's conservative outcome. |
| Unsupported constructs | Exercise an excluded construct in an otherwise supported program. Determine whether it is rejected, approximated, or admitted under an explicit restriction on the guarantee. |
| Rule and checker interactions | Establish a fact with one rule, invalidate it through another, then consume it. For a dependent analysis, inspect results with and without the producer under the configurations the checker promises to support. |

For example, a join obligation can say “for each incoming concrete state represented by either predecessor store, the outgoing store represents that state.” Name the actual store order, join method and exit edge. A missing test for the join records a coverage gap. A well-typed witness with a violating execution establishes a counterexample within its assumptions.

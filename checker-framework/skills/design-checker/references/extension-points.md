# Choosing a Checker Framework extension point

Use the release that the checker will actually load. Inspect its Javadoc, a shipped implementation, the construction path that registers the component, and an example on which the proposed behavior matters. These names are landmarks from CF 4.5.0.

| What the rule needs | First place to look | Design check |
| --- | --- | --- |
| A fixed order and defaults | Type-use qualifier annotations, `@SubtypeOf`, `@DefaultQualifierInHierarchy`, location-specific defaults | Predict both assignment directions and an unannotated declaration. Check the positions affected by framework defaults. |
| Subtyping depends on annotation elements | `QualifierHierarchy` and the implementation used by a comparable checker such as Regex | Work two values of the same annotation through subtyping and bounds. Check that joins cover both inputs and satisfy the specified order. |
| Subtyping depends on Java type structure | Existing `TypeHierarchy` behavior on annotated types | Try a nested type argument, wildcard, array, or override relevant to the spec. Customize only after identifying the relation that differs. |
| A use is illegal given the types of its operands | Inherited checks in `BaseTypeVisitor`, then a construct-specific visitor check | Name the premise, which expression supplies the effective type, and where the diagnostic belongs. Verify ordinary traversal still runs. |
| A literal, expression, or type has an implicit qualifier | Declarative literal/default metadata, then the annotated type factory | A `TreeAnnotator` can introduce a fact about an expression. A `TypeAnnotator` traverses annotated type structure. Check element-based reads as well as tree-based reads for declarations. Inspect ordering with built-in annotators. |
| Facts differ across program points | Built-in flow in the factory, contracts, then CFG transfer functions | Describe the value domain, store keys and alias policy. Try the default value/store first. Specify then/else, reassignment, call invalidation, join and exceptional successors before introducing custom values, stores or transfers. |
| An API exposes or changes a property | Source annotations or a versioned stub loaded from the processor path | Bind the exact overload and check return, parameter, receiver and effect contracts. Demonstrate that loading the model changes an observable judgment. |
| A second checker provides facts | Supported subchecker composition or a documented analysis interface | Specify direction, availability, phase, and meaning of imported facts. Verify a case with the fact absent and one where the analyses interact. |
| The checker must run in client builds | Processor class and options, qualifier classpath, processor path, resources and message keys | Compile a clean consumer of the assembled artifacts, including a known diagnostic. Check that resources reached the produced JAR. |

For the referenced release, see the [construction chapter](https://checkerframework.org/releases/4.5.0/manual/manual.html#creating-a-checker), [API index](https://checkerframework.org/releases/4.5.0/api/), and [framework source](https://github.com/typetools/checker-framework/tree/dd4e082c80521362596529a455f0f30e2a8f3e10).

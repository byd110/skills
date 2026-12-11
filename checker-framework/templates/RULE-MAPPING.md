# Rule-to-evidence matrix

**Scope** — {spec revision, checker revision, CF/JDK, modeled Java fragment}. Keep one row per stable rule, including implementation inherited from CF. Add rows for interactions that have their own premise. Retain retired IDs and point to the replacing decision.

| Rule ID and source | Semantic interpretation | Implementation path and symbol | Positive example and test | Negative example and test | Assumptions and unsupported cases | Experimental evidence | Proof or verification status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| {R-id, section or definition} | {premises imply which property or state transition} | {planned or actual file, method, inherited owner/version} | {E-id, fixture/site} | {E-id, fixture/site, diagnostic key} | {trust boundary or excluded case} | {command, revision, observed result or untested} | {open obligation, reviewed argument, or theorem with artifact revision and hypotheses} |

Explain any missing test polarity and how else that premise can be observed. Reserve “proved” for the particular statement and model that the proof covers. Record the implementation-to-model correspondence separately if it remains open.

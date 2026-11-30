# Build a paper around a reasoned argument

An outline should explain how the reader moves from a question to a warranted answer. Avoid using the development chronology as the logical order.

## Define each section's job

For each substantial section, identify its question, answer, warrant and connection to what follows. An internal four-column outline is enough. Do not print these labels in the paper or turn each paragraph into a rigid template.

A methods paper commonly needs:

1. A specific difficulty and why existing information or approaches do not resolve it under the stated conditions.
2. A design principle that addresses the difficulty.
3. The mathematical, algorithmic or experimental realization of that principle.
4. A comparison that can test whether the principle matters.
5. Interpretation of what succeeds, fails, or remains indistinguishable.

An empirical paper instead needs a credible design-to-inference chain. A theoretical paper needs definitions, assumptions, statements and proofs. A qualitative paper needs evidence-to-interpretation traceability. Do not force all of these into an optimization-method narrative.

## Explain methods before listing components

For each essential component ask:

- What difficulty does it address?
- Why is the chosen information or operation relevant?
- What assumptions and alternatives matter?
- What behavior should change if the rationale is correct?
- Which available experiment or argument tests that behavior?

Specify actual method details and equations after establishing their role. Do not fill a method section with architectural nouns, library names and tensor dimensions without explaining why the design should answer the research question. Implementation dimensions remain useful when they affect reproducibility or computational cost.

Equations need defined symbols, units where applicable, assumptions and a role in the argument. Do not invent a loss, optimality proof or physical derivation to make prose look mathematical. A reward term encodes a design preference; its presence does not prove that the trained controller optimizes the real-world objective.

## Order results by evidential purpose

A useful sequence may be main comparison → component explanation → sensitivity/generalization → boundary. It is not universal. Choose the order that makes the contribution easiest to assess.

Every results subsection should answer a distinct question. Internal controls assess components; external baselines contextualize performance; oracle-information comparators assess information costs under explicit conditions. These answer different questions and are not interchangeable.

Connect sections through the scientific reason for the next step:

> The aggregate improvement does not show whether the temporal input or the additional model capacity is responsible. We therefore compare ...

Use that transition only if the next comparison separates those factors. Do not manufacture an unresolved question merely to create a dramatic link.

## Keep contribution and claim dependencies consistent

A claim in the title or abstract must survive the methods, evidence and scope checks. If a result is conditional on one setting, preserve the condition when summarizing. When a central result changes, update dependent figures, captions, discussion and conclusion.

The discussion interprets evidence relative to the question, alternatives and literature. It should not reprint the results section, recount debugging, or append an unrelated grand application vision. A negative finding can locate a useful boundary without becoming proof of a universal impossibility.

Use plain nouns and verbs in both languages. “The comparison tests whether ... / 这组比较检验……” is often clearer than “constructing a multidimensional verification framework.”

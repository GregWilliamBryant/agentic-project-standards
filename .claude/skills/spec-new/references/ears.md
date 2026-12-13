<!-- standards-version: v0.5 -->
# EARS requirements

EARS (Easy Approach to Requirements Syntax) is required, not optional.
Requirements must be independently verifiable. Together they define when the
specification is complete.

## Patterns

| Pattern | Form | Use for |
| --- | --- | --- |
| Ubiquitous | The `<system>` shall `<response>`. | Always-true behaviour |
| Event-driven | When `<trigger>`, the `<system>` shall `<response>`. | Behaviour caused by an event |
| State-driven | While `<state>`, the `<system>` shall `<response>`. | Behaviour that holds during a state |
| Unwanted behaviour | If `<condition>`, then the `<system>` shall `<response>`. | Errors, faults, bad input |
| Optional feature | Where `<feature is present>`, the `<system>` shall `<response>`. | Configurable or variant behaviour |
| Complex | Combine, e.g. While `<state>`, when `<trigger>`, the `<system>` shall... | Only when one pattern cannot express it |

## Writing rules

- One obligation per requirement. Split "and" clauses that can fail separately.
- Name a concrete system or component, not "it" or "the software".
- Use measurable terms: counts, times, states, outputs. Replace "fast", "easy",
  "robust" with something a test or inspection can decide.
- Say what must be true, not how to build it. Implementation approach belongs in
  tasks or outcomes.
- Each requirement must be answerable with pass or fail. If you cannot say how
  it would be verified, rewrite it.
- Do not write separate acceptance criteria that repeat requirements.
- Tasks need not map one-to-one to requirements. Do not add traceability tables.

## Example

Weak: `The installer should be reliable and handle errors well.`

Better:

- When the target directory is not writable, the installer shall exit with a
  non-zero status and report the path it could not write.
- If an installation is interrupted, then the installer shall leave no partially
  written files in the target directory.

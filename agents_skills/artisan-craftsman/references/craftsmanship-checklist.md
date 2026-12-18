# Final diff review

Walk the changed path once as an allowed caller and once as a denied caller where applicable. Use synthetic fixtures. Record concrete outcomes and mark missing evidence as unverified.

## Read-aloud test

- [ ] Can a maintainer name the actor, action, rule and effect in one sentence?
- [ ] Does the public flow reveal intent before details? Are abstraction levels consistent?
- [ ] Do guards handle errors early while preserving cleanup and rollback?
- [ ] Do names express the domain? Does each new comment explain an important reason?
- [ ] Is each abstraction justified by a shared reason to change? Are unrelated modes separate?
- [ ] Is the diff scoped, including generated files and formatting? Are caller defaults still safe?

## Quick security regression gate

Pick checks that exercise each changed boundary. Verify the negative outcome **and** absence of forbidden effects. A denied response alone does not prove the write was prevented.

| Scenario | Evidence expected |
| --- | --- |
| Authorized actor, permitted resource | Expected result and effect only. Response contains just allowed fields. |
| Malformed input, extra privileged field or invalid event | Parser or verifier rejects it before business effects. No raw input in errors. |
| Missing authority, wrong role, foreign object or tenant | Denial even for a valid identifier. No protected read, mutation, queued work or cached disclosure. |
| Unavailable policy or stale permission | No fallback grant. A concurrent change cannot bypass the protected write. |
| Special input at a query or output boundary | Bound values and correct context encoding. No change in query structure. |
| Duplicate event or partial failure | Integrity preserved under the relevant transaction or retry policy. |
| Error, telemetry or public artifact | No sensitive fields, stack traces or credential material. Validate the packaged output with inert fixtures. |

## Review decisions

| Symptom | Prefer |
| --- | --- |
| A shared helper grows a new mode flag | Compose unchanged behavior or separate independent rules. Reopen alignment for shared edits. |
| A controller passes a raw body to storage | Parse allowed fields, derive authority from verified context and bind values. |
| A simple branch grows a factory hierarchy | Retain the explicit branch until independent variation justifies a pattern. |
| A test only asserts the response status | Also verify persisted state, emitted messages and permitted response fields. |

Run relevant tests, lint, type checks and build checks. Compare failures with the baseline when possible. Report what ran, what passed, what could not run and any material trade-off. If a security regression remains, identify the affected boundary and withhold a readiness claim.

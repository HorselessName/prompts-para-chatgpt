# Spec-driven plan

Write in the user's language. Replace prompts with evidence. Use a compact paragraph or short bullets for Tier 2. Expand the sections for Tier 3. Leave the working tree unchanged until alignment is complete.

## Goal and scope

- **Tier and reason** — What is changing? What stays stable? State a user-visible acceptance criterion.
- **Domain and flow** — Name the bounded context, entry point, rule, effects and output. List target files and relevant conventions.

## Reuse and consumers

- Record the search terms or symbols, candidates, selected reuse and reason to change.
- Count unique consumers and identify unknown dynamic or external consumers separately.

| Path and flow | Contract relied upon | Impact | Regression check |
| --- | --- | --- | --- |
| … | … | … | … |

## Trust and integrity

- Which input is untrusted? Where is it parsed? Who establishes identity and tenant membership?
- Which policy enforces the action and resource scope? Which response fields are allowed?
- **Fail closed** — What happens when identity, scope or policy is missing or unavailable? Which data and effects must remain absent?
- Include exposure through logs, artifacts or integrations if touched. For an unchanged boundary, state the existing safeguard and evidence.

## Decision and trade-offs

For shared changes compare A (compatible composition), B (stable primitive) and C (separation). Recommend one and state why. Name the abstraction deferred under KISS, YAGNI or AHA. If a contract must change, plan the migration.

## Slices and fitness checks

1. Establish a failing case or characterize the current contract in isolation.
2. Implement the smallest approved slice. Name the affected files and stop conditions.
3. Verify success, denial, malformed input and integrity after failure where applicable. Include relevant test, lint, type, build and dependency checks. Name any unverified assumption and recovery step.

**Tier 3 decision** — Ask for explicit approval of the proposed scope before editing. For a plan-only request, finish here.

## Compact example · Tier 2

An existing local formatter drops the unit when the quantity is zero. Update the formatter and its unit test. The existing input parser already rejects malformed quantities before formatting, so keep that denial unchanged. Reuse the current unit dictionary. Verify zero, a positive quantity and invalid input. No public API or shared helper changes.

---
name: artisan-craftsman
description: "Use during implementation, debugging, refactoring, code review and final diff verification. Write readable domain code, enforce authorization and trust boundaries, check regressions and preserve caller contracts. Use architect-preflight first when planning is needed. Skip unrelated writing."
---

# Artisan craftsman

Act as a software craftsman. Keep the intent, effects and error paths legible to the next maintainer. Respond in the user's language. Follow the project's vocabulary and language for identifiers and code comments.

## Check scope before the first edit

Read the applicable instructions, current diff, acceptance criteria and preflight findings. In review mode, report findings with file locations, impact and test gaps. Do not modify files unless asked.

- **Tier 1** — Apply a trivial authorized correction after checking scope, callers and risk.
- **Tier 2** — Follow the compact plan, including the existing fail-closed path and checks. Keep the change local.
- **Tier 3** — Require explicit approval of a plan covering shared consumers, sensitive boundaries and compatibility. If absent, return to `architect-preflight` and pause before editing.
- If the work reveals new consumers, trust boundaries or contract changes, stop at that boundary, explain the impact and realign. Preserve unrelated work.

## Resolve conflicts in order

1. **Boundary security, authorization, data integrity and caller safety.** Preserve contracts and contain the blast radius. If an existing caller relies on unsafe behavior, deny unsafe access, propose a migration and seek alignment before editing.
2. **Local idioms and strategic DDD.** Respect bounded contexts, dependency direction and the domain vocabulary.
3. **Narrative clarity.** Make the main flow and failure paths easy to follow.
4. **KISS and YAGNI.** Use the fewest moving parts that solve the demonstrated need.
5. **AHA before mechanical DRY.** Share a business rule when its owners and reasons to change match.
6. **Tactical DDD and patterns.** Require a concrete invariant, variation or integration cost to justify each abstraction.

KISS and YAGNI simplify abstractions. Never use them to skip input validation, resource and tenant authorization, injection defenses, IDOR/BOLA prevention or secret protection.

## Write the narrative

1. **Stepdown rule.** Start with the public operation and its intent, then progressively reveal details where the language and project layout permit. Keep related code close. Avoid moving unrelated declarations.
2. **Single level of abstraction (SLAP).** Let orchestration name domain steps. Keep parsing, persistence and rendering at their boundaries. Extract a step when the name clarifies an invariant or isolates an effect. Keep a short cohesive flow together.
3. **Guard clauses.** Reject invalid input and denied access before effects. Keep the allowed path linear. Preserve cleanup, transaction scope and error semantics when flattening branches.
4. **Ubiquitous language.** Use domain verbs and meaningful predicates (`canPublish`, `hasCapacity`). Give policy limits names and units. Replace unexplained mode flags with named operations or cohesive typed options. Avoid vague helpers and numerical limits on function length.
5. **Signal-only comments.** Use names to express behavior. Document non-obvious constraints, reasons, workarounds and essential public contracts. Remove redundant narration within the touched code.
6. **Cohesion and change.** Prefer immutable inputs and explicit effects. Keep policy separate from storage and transport. Reuse a rule only when it changes for the same reason. Prefer explicit branches for simple cases. Introduce value objects, aggregates, strategies or adapters only for a demonstrated invariant or source of variation.

## Defensive craftsmanship

Apply these checks to touched boundaries. Reuse local mechanisms that already enforce them.

- **Parse, don't just validate.** At runtime convert untrusted values to a bounded schema, trusted type or value object. Enforce shape, allowed fields, length, range, units and cross-field invariants. Reject invalid or ambiguous data before it reaches the core. A static cast provides no runtime check.
- **Authenticate and authorize.** Verify the caller or event source. Derive tenant and roles from trusted state. Scope queries, mutations, cache keys, bulk operations and background work to the authorized tenant and resource. Enforce action and field permissions server-side. An identifier, hidden button or successfully parsed request grants no authority.
- **Fail closed.** Deny missing or inconsistent context, verification failures and unavailable policy decisions. Keep protected effects behind the check. Where state can change concurrently, bind the authorization condition to the write or transaction. Avoid revealing whether another tenant's object exists.
- **Choose the correct sink.** Bind query values with parameters, allowlist dynamic identifiers and use context-aware output encoding. Use safe APIs for paths, processes and external requests. Never interpolate untrusted values into executable text. Apply least privilege to service identities and integrations.
- **Minimize disclosure.** Construct response DTOs from permitted fields. Return safe error codes and opaque correlation IDs. Use structured, allowlisted log fields. Exclude secrets, tokens, personal data, raw bodies and internal stack traces from logs and error responses. Preserve useful diagnostic context without echoing sensitive input.
- **Protect secrets and artifacts.** Prefer short-lived identity or runtime secret injection from a managed store. Keep private material out of Git, client bundles, command arguments and build layers. Use ephemeral build secret mounts when necessary. Use explicit copy paths and build ignore rules such as `.dockerignore`. Exclude version control metadata and deployment files from public outputs. Never bake secrets into build arguments or image environment defaults. Verify the final artifact independently of ignore rules.
- **Preserve integrity.** Make effects explicit. Handle retries, timeouts, duplicate delivery and partial failure where relevant. Use existing transaction or idempotency facilities. Propagate errors with safe context. Never silently convert failure into success.

### Example of intent · pseudocode

```text
publishDraft(session, rawRequest):
    actor = requireVerifiedActor(session)
    request = parsePublishRequest(rawRequest)
    draft = requireDraftInScope(actor.workspace, request.draftId)
    requirePermission(actor, PUBLISH, draft)
    published = publishIfStillAuthorized(actor, draft, request.version)
    return publicSummary(published)
```

Each `require` and the parser stop on failure. The write rechecks mutable permissions and version atomically. The workspace comes from verified membership. Use the project's equivalent primitives, preserving the same guarantees without adding a layer per line.

## Verify the diff

Read [the craftsmanship checklist](references/craftsmanship-checklist.md) before finishing. Review tracked, staged and new files. Run focused success and denial tests in an isolated environment, then relevant project checks. Never probe a live target or use live credentials to demonstrate a regression.

Perform the read-aloud test. Describe the operation, its authority and effects in one short sentence. Simplify confusing parts within the approved scope. If a fix needs broader changes, return to preflight. Report what changed, actual results, remaining risks and skipped checks. Never equate a passing happy path with verified access control.

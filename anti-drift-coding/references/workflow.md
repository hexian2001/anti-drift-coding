# Anti-Drift Workflow

## Mode Selection

Choose the lightest mode that still protects correctness.

- `Quick`: one bug fix or narrow feature, usually one or two files, no schema change, no new dependency, no unclear external behavior
- `Standard`: multiple related files, one subsystem, moderate regression risk, or some library or API behavior that needs confirmation
- `Deep`: cross-module change, refactor or rebuild, data model or contract change, unclear architecture, or an already drifting codebase

## Escalation Triggers

Move up one mode when any of these appears during execution:

- the touched area keeps expanding beyond the initial boundary
- the change reaches contracts, schemas, persistence, or shared abstractions
- you need official docs to avoid guessing about behavior
- the first implementation starts needing shims, flags, or duplicate paths
- tests fail outside the original narrow path

## Token-Saving Rules

- start with the smallest useful artifact, not the largest possible checklist
- inventory only touched files and immediate neighbors unless the task is `Deep`
- read only the docs needed to close the current uncertainty
- summarize findings in terse bullets instead of narrating every exploration step
- skip diagrams unless the control flow or ownership is unclear
- skip restart summaries for finished small tasks

## Flow

```text
User Request
  -> Select Mode
  -> Minimal Required Review
  -> External Source Check if Needed
  -> Implement Clean Slice
  -> Drift Check
  -> Verification
  -> Restart Summary if Needed
```

## Quick Mode

Use for small, bounded edits.

Checklist:

- restate the goal and done condition in two to five bullets
- read the target file and only the nearest supporting files
- implement directly if the design is already clear
- report touched files and verification at the end

Output should usually fit in a short block, not a long report.

## Standard Mode

Use for ordinary feature work that is not trivial but also not a rebuild.

Checklist:

- write a mini requirement packet
- build a compact file inventory
- verify external behavior only where it affects correctness
- split the work into one or two phases if needed
- run focused workflow checks, not just narrow unit assertions

## Deep Mode

Use when the task can drift badly if done casually.

Checklist:

- build the full requirement packet
- review the broader related code surface
- draw a compact diagram or module plan before editing
- prefer replacing unstable slices over adding wrappers around them
- finish with a drift review and a restart summary

## Requirement Packet

Keep it proportional to the selected mode.

- `Quick`: objective, maybe one key constraint, done condition
- `Standard`: objective, constraints, unknowns, acceptance checks
- `Deep`: objective, constraints, non-goals, unknowns, acceptance checks

If the requirement is vague, sharpen it before implementation. Do not hide ambiguity inside code.

## External Source Check

Use authoritative sources only when the repository is not enough:

- framework or library behavior depends on version specifics
- API or vendor contracts matter
- standards or specs define correctness
- the user explicitly requires research

Do not browse out of habit. Browse to close a real uncertainty.

## Related Code Review

Scale the review to the mode:

- `Quick`: touched file plus immediate callers or callees
- `Standard`: touched files plus local subsystem boundary
- `Deep`: end-to-end path through the affected architecture

The goal is understanding the change boundary, not producing a performative wall of file names.

## Diagram And Module Plan

Only required for `Deep` work, or when the flow is confusing enough that a compact diagram will prevent drift.

Example:

```text
UI
  -> Request Adapter
  -> Service Layer
  -> Domain Logic
  -> Persistence
```

## Clean Implementation Rules

- prefer one coherent path over multiple temporary branches
- avoid compatibility shims unless the user explicitly requires backward compatibility
- do not introduce dead toggles, speculative abstractions, or placeholder glue just to avoid touching the real design
- keep naming and boundaries consistent with the rest of the project or with the new architecture if you are actively cleaning it up

## Drift Review

After coding, compare the delivered result against the goal for the selected mode.

Check for:

- features added without requirement support
- requirements missed or only partially implemented
- new code paths that duplicate old behavior
- patches that should have been refactors
- assumptions that were never verified
- tests that cover internals but not user flow

If drift exists, say so plainly and fix it or explain the remaining gap.

## Verification

Prefer scenario-based checks over purely internal proofs. Scale them to the mode:

- `Quick`: changed path plus one adjacent regression check
- `Standard`: primary flow, validation path, and one regression or persistence check
- `Deep`: end-to-end flow, failure path, integration effect, and adjacent regression coverage

If execution is impossible, still write the exact workflow test procedure another engineer can run.

## Restart Summary

Leave a handoff only when useful:

- objective and current status
- files reviewed and files changed
- external sources consulted, if any
- decisions made and why
- remaining risks, TODOs, or blockers
- exact next recommended step

# Output Templates

Use these templates selectively. Keep them compact and fill only the sections that matter.

## Quick Mode Card

```markdown
## Quick Card

- Goal:
- Touched files:
- Key constraint or assumption:
- Verification:
```

## Standard Mini Packet

```markdown
## Requirement Mini Packet

- Goal:
- Constraints:
- Unknowns to verify:
- Acceptance checks:
```

## Compact File Inventory

```markdown
## Related Files

- path/to/file: role, relevant symbol, action
- path/to/file: role, relevant symbol, action
```

## Deep Plan

~~~markdown
## Diagram

```text
Entry
  -> Module A
  -> Module B
```

## Module Plan

1. Phase:
   Scope:
   Done when:
2. Phase:
   Scope:
   Done when:
~~~

## Drift Review

```markdown
## Drift Review

- Requirement matched:
- Requirement missed:
- Unverified assumptions:
- Patch-like code introduced:
- Follow-up cleanup needed:
```

## Verification

```markdown
## Verification

- Scenario:
  Steps:
  Expected:
  Status:
- Scenario:
  Steps:
  Expected:
  Status:
```

## Restart Summary

```markdown
## Restart Summary

- Goal:
- Current status:
- Files reviewed:
- Files changed:
- Sources consulted:
- Decisions made:
- Outstanding risks:
- Next step:
```

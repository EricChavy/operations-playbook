# Case Study: Cross-System Project Status Audit

## Problem
Project status was recorded in three places (team chat, email, tracker) and they disagreed. Leadership could not trust any one of them.

## Method

```mermaid
flowchart LR
    A[Chat threads] --> D[Reconcile per project]
    B[Email threads] --> D
    C[Tracker milestones] --> D
    D --> E{Agree?}
    E -- Yes --> F[Status confirmed]
    E -- No --> G[Log gap + owner + fix date]
    G --> F
```

1. For each active project, pull the latest evidence from all three sources
2. Compare milestone checklist against what actually happened
3. Log each gap with direction (tracker behind, or tracker ahead), owner and fix date
4. Feed recurring gap types into SOP changes

## Findings

- Gaps ran in **both** directions: tracker behind reality, and tracker ahead of reality
- The most common cause was a handoff with no status update, which is why [PM-001](../sops/PM-001-project-kickoff-and-handoff.md) includes a handoff rule
- Checking chat alone would have missed email-only approvals; checking the tracker alone would have missed everything recent

## Outcome

Standing weekly audit, a handoff rule and a rule that status is always verified across all three sources before it is reported.

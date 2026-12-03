# Escalation and Approval Routing

The mechanism that moves decisions off the founder's desk. Below the threshold, Ops decides. Above it, the founder gets a one-step approval with the groundwork done.

```mermaid
flowchart LR
    A[Decision needed] --> B{Reversible and<br/>under threshold?}
    B -- Yes --> C[Ops decides<br/>logs in decision log]
    B -- No --> D{Client-facing<br/>commitment?}
    D -- Yes --> E[Draft prepared by Ops]
    E --> F[Founder approves or edits<br/>one step]
    F --> G[Sent / executed]
    D -- No --> H{Above spend<br/>threshold?}
    H -- Yes --> I[Options + recommendation<br/>+ default + deadline]
    I --> F
    H -- No --> C
    C --> J[Weekly review of<br/>delegated decisions]
    G --> J
```

## The "Needs You" format

Anything that reaches the founder must be framed as a one-step approval:

```
DECISION: [one line]
DEFAULT:  [what happens if no response]
BY:       [date/time]
CONTEXT:  [2 lines max]
READY:    [what's already done: draft, quote, PO]
```

Open-ended questions are not allowed. If Ops cannot propose a default, the work is not ready to escalate.

## Escalation levels

| Level | Trigger | Who | Response window |
|---|---|---|---|
| L1 | Routine blocker | Project lead | Same day |
| L2 | Blocks a deadline or margin | Head of Ops | 4 working hours |
| L3 | Client at risk, spend above threshold, or legal exposure | Founder | Same day, one-step approval |

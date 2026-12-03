# Project Lifecycle

End-to-end flow for a client merchandise or fabrication project, from inquiry to archive. Every box has an owner and a system of record.

```mermaid
flowchart TD
    A[Client inquiry received] --> B{Qualified?<br/>scope, qty, deadline}
    B -- No --> B1[Decline or request info<br/>Owner: Sales]
    B -- Yes --> C[Create project ID<br/>PREFIX_CLIENT_NNN<br/>Owner: Ops]
    C --> D[Intake form + tracker entry<br/>Owner: Ops]
    D --> E[Supplier quotes requested<br/>Owner: Procurement]
    E --> F[Quote built with margin check]
    F --> G{Margin >= target?}
    G -- No --> G1[Re-source or reprice]
    G1 --> E
    G -- Yes --> H{Quote value above<br/>approval threshold?}
    H -- Yes --> H1[Founder approval<br/>one-step, groundwork done]
    H -- No --> I[Ops approves]
    H1 --> J[Quote sent to client]
    I --> J
    J --> K{Client approves<br/>quote + artwork?}
    K -- Revise --> F
    K -- Yes --> L[Client PO received]
    L --> M[Issue supplier PO<br/>see FIN-003]
    M --> N[Production + proof cycle]
    N --> O{Proof approved?}
    O -- No --> N
    O -- Yes --> P[Production complete + QC]
    P --> Q[Ship + tracking to client]
    Q --> R[Delivery confirmed]
    R --> S[Invoice issued<br/>see FIN-003]
    S --> T[Payment received + reconciled]
    T --> U[Archive project folder<br/>close tracker entry]
```

## Control points

| Gate | Check | Owner | Evidence |
|---|---|---|---|
| Qualification | Scope, quantity and deadline are feasible | Sales | Intake form |
| Margin | Quoted margin meets or beats target | Ops | Quote sheet |
| Approval | Value vs. threshold routes to correct approver | Ops | Tracker status |
| Proof | Client approves final artwork in writing | Project lead | Email on file |
| QC | Quantity and quality verified before shipping | Project lead | QC checklist |
| Close | Payment reconciled before archiving | Finance | Accounting record |

## Failure modes this flow prevents

- Production starting before client PO is received
- Margin eroding silently through re-quotes
- Invoices issued before delivery is confirmed
- Projects "done" operationally but unpaid financially

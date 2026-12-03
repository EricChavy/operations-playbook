# Order-to-Cash

How a client order becomes recognised, collected revenue. The accounting system is the authoritative record; the project tracker links to it and never duplicates it.

```mermaid
sequenceDiagram
    autonumber
    participant C as Client
    participant P as Project Lead
    participant O as Ops
    participant F as Finance
    participant S as Supplier

    C->>P: Purchase order
    P->>O: Log PO in tracker (status: PO received)
    O->>F: Request supplier PO + client invoice schedule
    F->>S: Issue supplier PO
    S-->>F: Order acknowledgement
    F->>F: Record expected cost against project ID
    S-->>P: Production updates
    P-->>C: Proof / progress updates
    S->>P: Goods shipped + tracking
    P->>C: Shipment notice
    C-->>P: Delivery confirmed
    P->>F: Trigger invoice
    F->>C: Invoice (tax set by ship-to jurisdiction)
    C-->>F: Payment
    F->>F: Reconcile payment to invoice and project
    F->>O: Mark project financially closed
```

## Rules

- **Invoice trigger** is confirmed delivery or a contractual milestone, never the production date.
- **Tax treatment** follows the ship-to jurisdiction, per the accountant's ruling. Do not infer from the billing address.
- **Weekly cash review** uses the tracker's open quote and invoice data. If a project's financial fields are stale, the project lead is accountable.
- **Aged receivables** over 30 days trigger a reminder; over 60 days escalate to the founder.

## Metrics

| Metric | Definition | Target |
|---|---|---|
| Quote-to-PO cycle | Days from quote sent to client PO | Track, then reduce |
| Invoice lag | Days from delivery to invoice | <= 2 |
| DSO | Average days to collect | Track weekly |
| Margin variance | Quoted vs. actual margin | <= 2 pts |

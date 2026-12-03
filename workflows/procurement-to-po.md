# Procurement to Purchase Order

```mermaid
flowchart TD
    A[Approved client quote] --> B[Select supplier<br/>from approved list]
    B --> C{Supplier compliant?<br/>insurance, terms, tax docs}
    C -- No --> C1[Onboard via PRC-001]
    C1 --> B
    C -- Yes --> D[Confirm price, lead time,<br/>MOQ, incoterms]
    D --> E{Within quoted cost<br/>+ tolerance?}
    E -- No --> E1[Renegotiate or re-quote client]
    E1 --> D
    E -- Yes --> F[Raise PO in accounting system<br/>reference project ID]
    F --> G{PO above threshold?}
    G -- Yes --> G1[Founder approval]
    G -- No --> H[Ops approves]
    G1 --> I[Send PO to supplier]
    H --> I
    I --> J[Supplier acknowledgement<br/>required within 1 business day]
    J --> K[Track against delivery date]
```

## Checklist before sending any PO

- [ ] Project ID on the PO
- [ ] Unit price and quantity match the approved quote
- [ ] Delivery address and incoterms confirmed
- [ ] Artwork or spec version referenced
- [ ] Payment terms stated
- [ ] Approval recorded

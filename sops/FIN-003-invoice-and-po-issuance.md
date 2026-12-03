# FIN-003: Invoice and Purchase Order Issuance

| Field | Value |
|---|---|
| **Owner** | Finance |
| **Backup** | Head of Operations |
| **Version** | 1.0 |
| **Review cycle** | Quarterly |
| **System of record** | Accounting system (authoritative); project tracker links to it |

## 1. Purpose
Ensure every purchase order and invoice is accurate, approved, traceable to a project and issued on time.

## 2. Triggers
| Document | Trigger |
|---|---|
| Supplier PO | Client PO received and quote approved |
| Client invoice (deposit) | Per contract, on PO receipt |
| Client invoice (balance) | Confirmed delivery or milestone |

## 3. Supplier PO steps

| # | Step | Owner | Done when |
|---|---|---|---|
| 1 | Confirm approved quote and client PO are attached to the project | Ops | Both attached |
| 2 | Verify supplier is on the approved list and compliant | Procurement | PRC-001 status = active |
| 3 | Raise PO in accounting system with project ID in reference | Finance | PO number generated |
| 4 | Route for approval by value (see threshold table) | Ops | Approval recorded |
| 5 | Send PO to supplier | Procurement | Sent, copy filed |
| 6 | Obtain acknowledgement within 1 business day | Procurement | Ack on file |
| 7 | Update tracker with PO number and expected cost | Ops | Fields populated |

## 4. Client invoice steps

| # | Step | Owner | Done when |
|---|---|---|---|
| 1 | Confirm trigger event (delivery or milestone) | Project lead | Evidence attached |
| 2 | Determine tax by ship-to jurisdiction | Finance | Tax code set |
| 3 | Create invoice referencing client PO and project ID | Finance | Invoice drafted |
| 4 | Review against quote: lines, quantities, prices | Ops | Variances explained |
| 5 | Issue invoice | Finance | Sent, logged |
| 6 | Tracker updated with invoice number, amount, due date | Ops | Fields populated |
| 7 | Reconcile payment on receipt | Finance | Matched |

## 5. Approval thresholds

| PO value | Approver |
|---|---|
| Below threshold A | Head of Ops |
| Threshold A to B | Head of Ops + Finance |
| Above threshold B | Founder (one-step approval) |

Threshold values are set by leadership. They are the first item requested in the [30/60/90 plan](../frameworks/30-60-90-plan.md).

## 6. Exceptions

| Situation | Action |
|---|---|
| Supplier price differs from quote | Stop. Re-quote or renegotiate before PO |
| Client PO amount differs from quote | Reconcile before issuing supplier PO |
| Partial shipment | Invoice shipped portion only, if the contract allows |
| Credit note needed | Finance issues, founder approves above threshold |

## 7. Controls
- Project ID is mandatory on every PO and invoice
- Three-way match: client PO, supplier PO, invoice
- Weekly check: any delivered project with no invoice is flagged

## 8. Metrics
| Metric | Target |
|---|---|
| Invoice lag after delivery | <= 2 business days |
| PO errors per month | 0 |
| POs without project ID | 0 |

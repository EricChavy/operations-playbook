# PRC-001: Vendor Onboarding and Compliance

| Field | Value |
|---|---|
| **Owner** | Procurement |
| **Backup** | Head of Operations |
| **Version** | 1.0 |
| **Review cycle** | Semi-annual |
| **System of record** | Vendor register (tracker database) |

## 1. Purpose
Only compliant, scored vendors receive purchase orders.

## 2. Trigger
- A new supplier is proposed for a project
- An existing vendor's documents expire
- A vendor scores below threshold in review

## 3. Steps

| # | Step | Owner | Done when |
|---|---|---|---|
| 1 | Collect legal name, address, tax ID, bank details (via secure channel) | Procurement | Form complete |
| 2 | Collect compliance documents (insurance, tax, terms) | Procurement | Documents filed |
| 3 | Verify bank details by a call-back to a known number | Finance | Verified |
| 4 | Agree payment terms, MOQ, lead times, incoterms | Procurement | Terms recorded |
| 5 | Run sample order or reference check for new vendors | Project lead | Result recorded |
| 6 | Approve and set status to Active | Head of Ops | Status updated |
| 7 | Set document expiry reminders | Procurement | Reminders live |

## 4. Vendor statuses

| Status | Meaning | Can receive PO? |
|---|---|---|
| Prospect | Under evaluation | No |
| Pending docs | Missing documents | No |
| Active | Fully compliant | Yes |
| Watch | Performance issue | Yes, with Ops approval |
| Suspended | Failed compliance or quality | No |

## 5. Exceptions
| Situation | Action |
|---|---|
| Urgent project, vendor not onboarded | Ops may approve a one-off with founder sign-off and a documented reason |
| Bank details change by email | Treat as fraud risk. Verify by call-back before any payment |

## 6. Controls
- Bank-detail changes always verified by call-back
- Expired documents automatically move the vendor to Pending docs
- Quarterly scorecard review (see [vendor scorecard](../templates/vendor-scorecard.md))

# SAL-001: Sales KPI and Pipeline Management

| Field | Value |
|---|---|
| **Owner** | Head of Operations |
| **Backup** | Sales lead |
| **Version** | 1.0 |
| **Review cycle** | Monthly for the first quarter, then quarterly |
| **System of record** | Project tracker (pipeline view) + accounting system |

## 1. Purpose
Give leadership a single, trusted view of pipeline value, conversion and forecast, updated without chasing people.

## 2. Trigger
- A new inquiry arrives (create entry within 1 business day)
- A stage change occurs (update same day)
- Weekly pipeline review (set day and time)

## 3. Pipeline stages

| Stage | Definition | Exit criteria |
|---|---|---|
| 1. Inquiry | Contact made, scope unclear | Scope, quantity and deadline captured |
| 2. Qualified | Feasible and in ICP | Intake form complete |
| 3. Quoted | Quote delivered to client | Quote ID and margin recorded |
| 4. Negotiation | Revisions in progress | Client confirms terms |
| 5. Won | Client PO received | PO attached to project |
| 6. Lost | Declined or lapsed | Loss reason selected |

## 4. Steps

| # | Step | Owner | Done when |
|---|---|---|---|
| 1 | Create tracker entry with project ID | Sales | ID assigned, stage = Inquiry |
| 2 | Complete intake fields (client, scope, qty, deadline, est. value) | Sales | No blank mandatory fields |
| 3 | Move to Qualified or Lost with reason | Sales | Stage and reason set |
| 4 | Log quote value, margin and valid-until date | Ops | Quote fields populated |
| 5 | Follow up on quotes older than 5 business days | Sales | Touch logged |
| 6 | On PO receipt, move to Won and trigger FIN-003 | Ops | PO attached |
| 7 | Weekly review: aging, stuck stages, forecast | Head of Ops | Review notes logged |

## 5. KPIs

| KPI | Formula | Target |
|---|---|---|
| Pipeline value | Sum of est. value, stages 2-4 | Set by leadership |
| Weighted forecast | Value x stage probability | Set by leadership |
| Quote-to-win rate | Won / quoted, trailing 90 days | Set by leadership |
| Avg margin quoted | Mean margin across quotes | At or above floor |
| Quote aging | Days since quote with no response | <= 5 |
| Loss reasons | Count by category | Review monthly |

> **Note:** Targets are intentionally blank. They are a leadership decision, and this SOP was designed so that the decision request arrives with data and a recommended default. See [escalation workflow](../workflows/escalation-and-approvals.md).

## 6. Exceptions

| Situation | Action | Escalate to |
|---|---|---|
| Client requests verbal-only terms | Confirm in writing before quoting | Head of Ops |
| Quote below margin floor | Re-source or reprice | Founder if client is strategic |
| Entry has no activity for 14 days | Mark stale, owner must act or close | Head of Ops |

## 7. Controls
- No quote leaves without margin recorded
- No stage change without the exit criteria met
- Stale entries are surfaced automatically (see [`automation/stale_projects.py`](../automation/stale_projects.py))

# Operating Cadence

How the pieces fit into a weekly rhythm.

```mermaid
gantt
    title Weekly operating rhythm
    dateFormat  X
    axisFormat  %a
    section Daily
    EOD update (OPS-001)           :0, 5
    Stale project sweep            :0, 5
    section Weekly
    Pipeline review (SAL-001)      :1, 1
    Project audit (chat vs tracker):2, 1
    Weekly cash review (FIN)       :4, 1
    section Monthly
    SOP review and KPI review      :3, 1
```

| Cadence | Meeting / artefact | Owner | Output |
|---|---|---|---|
| Daily | EOD update | Head of Ops | Status per project, "Needs you" items |
| Daily | Stale-project sweep | Ops | Flags entries with no activity |
| Weekly | Pipeline review | Head of Ops + Sales | Forecast, aging, stuck deals |
| Weekly | Project audit | Head of Ops | Gaps between chat, email and tracker |
| Weekly | Cash review | Finance | Open quotes and invoices, cash outlook |
| Monthly | KPI review | Head of Ops | Trend, targets, decisions needed |
| Quarterly | SOP review | SOP owners | Versions bumped, exceptions folded in |

## Rules

1. Meetings with no decision or output get cancelled.
2. Every recurring artefact has one owner.
3. The tracker is updated before the meeting, not during.

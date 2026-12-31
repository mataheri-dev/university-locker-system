# Review of the AI architecture proposal

**Mission 01 · 2026-12-30** · [Decision index](../architecture.md) · [Evaluation protocol](../../research/research-notebook.md)

## Input and human decision

The project owner requested options, strengths, weaknesses and a recommendation for every decision before edits. In English, the task was to derive a defensible initial architecture from the merged Mission 00 locker specifications, preserve the approved research question and distinguish design from later implementation. This is a summary of the discussion, not a verbatim prompt.

The owner authorized proceeding with the recommendations judged appropriate. The choices below record that design direction. The critique and walkthroughs are AI-assisted analysis. No separate peer endorsement, instructor approval of the architecture or runtime result is claimed.

**Repeatable prompt for peer comparison** (English reconstruction)

> Read the Mission 00 requirements, business rules, acceptance criteria, quality scenarios, API contract and research question. Compare options for an architecture that protects prior custody and handles simultaneous bookings at multiple sites. Explain trade-offs, recommend a starting design and identify the assumptions that need experiments. Preserve the course stack and the distinction between an access grant and physical use.

## What survived review

| Topic | Candidate or challenge | Disposition and evidence |
| --- | --- | --- |
| Deployment | Split reservations, access and inventory immediately | Reject for now. One atomic handover crosses those boundaries. Select a modular monolith, ADR-001. |
| Priorities | Prefer response time even if a lock's state is unknown | Reject. INV-04 and INV-05 take precedence. See the [priority register](../quality-attributes.md). |
| Storage | Give every module unrestricted table access | Reject. Coordinate owner writes in a single transaction, ADR-002. |
| Cache | Include approximate capacity in the initial cache | Narrow the proposal to public metadata. A stale positive count conflicts with AC-02-04, ADR-003. |
| Concurrency | Optimistic retries or a distributed lease alone | Select ordered locking plus database exclusions, ADR-004. Compare contention experimentally. |
| Hardware | Assume the device opened on grant | Reject under AC-07-04. Isolate trusted physical evidence, ADR-005. |
| Custody | Treat the end timestamp as an automatic release | Reject under AC-10-04. Use independent evidence, ADR-006. |
| Identity | Treat role as sufficient authority | Reject under AC-06-03. Check owner, purpose and scope, ADR-007. |
| Growth | Advertise a validated 100,000-user capacity | Reject. Population is an experimental variable, with concurrency controlled separately. |
| Documentation | One generic architecture decision | Keep separate records for decisions with different reversal triggers. Preserve both C4 views. |
| Research | Count plausible AI explanations as measured evidence | Reject. Retain predictions and explicit falsifiers in the notebook. |

## Scenario walkthroughs

These are desk checks of the proposed order of events, with expected outcomes. They identify what to test against the future implementation.

| Challenge | Work through the proposed design | What would disprove it |
| --- | --- | --- |
| AC-04-03, QAS-01 | A and B see one eligible locker. A acquires the site guard, commits, then B reads the committed claim. If A rolls back, B can still take it. | Two confirmations or no winner under healthy service |
| AC-04-07, QAS-01 | The same student tries two sites. A shared student guard is acquired before either site check. The second overlapping request sees the first commitment. | Two active commitments for that student |
| AC-13-01, QAS-03 | A previous user has not returned the locker. The incoming booking moves to an eligible alternative for the remaining time. The old occupant retains retrieval rights. | An obsolete grant opens the original locker for the incoming student |
| AC-11-05, QAS-11 | Start 08:00, interruption 08:20–08:35, original end 09:00. Twenty minutes were usable. Ten remain. Timely success through 08:45 counts. | Clock reset to 30 minutes or end moved beyond 09:00 |
| AC-07-05, QAS-10 | A timeout is followed by duplicate evidence of timely success. Correlate with the grant, apply once and retain the evidence trail. | A second activation, automatic replacement during uncertainty or a credential in logs |
| AC-10-06, QAS-03 | A trusted release exactly at the end wins an expiry race. A repeated confirmation returns the recorded time. | Late classification, duplicate event or fabricated delay |

The [finite model checks](../../research/research-notebook.md) separately enumerate six request schedules and six custody combinations and check the interruption boundary. They support the recheck and independent custody requirements. They cannot establish production performance.

## Peer review still needed

Review the cost of the site guard, the delayed-release evidence gap and the handover notification path. For each objection, record the reviewer, date, linked scenario, alternative, disposition and any superseding ADR in the pull request or this record. Leave untested hypotheses open.

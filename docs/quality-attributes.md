# Quality priorities · Mission 01

**Decision rule.** Refuse an unsafe operation even if that costs a successful response. Preserve safe parts of the service during faults. Optimize latency and capacity only within these constraints. An outage is still a failure to measure.

The [six-part scenarios](specifications/quality-attribute-scenarios.md) define the detailed stimuli, environments, responses and measures. This register ranks the competing goals for the [architecture](architecture.md). Priorities express how to resolve a conflict. They do not waive lower-ranked requirements.

| Rank | Quality and driver | Pressure and expected response | Decision and cost |
| --- | --- | --- | --- |
| 1 · Critical | Integrity · NFR-04 · QAS-03 | A booking expires while occupied. Keep the custody link and reject reassignment until trusted release. | ADR-002, ADR-006 · more evidence to reconcile |
| 2 · Critical | Security and authorization · NFR-02, NFR-03 · QAS-02 | Another student or an out-of-scope operator requests access. Deny, record a safe reason and expose no credential. | ADR-005, ADR-007 · more checks per request |
| 3 · Critical | Reliability · NFR-01 · QAS-01 | Two students compete for one slot. Confirm exactly one under healthy service and recover the same result on replay. | ADR-004 · contenders can wait |
| 4 · Very high | Availability · NFR-06 · QAS-05 | Cache fails. Serve metadata from PostgreSQL. If authoritative state is unavailable, withhold new grants. | ADR-002, ADR-003 · reduced throughput in fallback |
| 5 · High | Performance · NFR-05 · QAS-04 | Measure search and booking latency separately as demand rises. Retain every eligibility check. | ADR-003, ADR-004 · more authoritative reads |
| 6 · High | Scalability · NFR-10 · QAS-09 | Grow users and inventory independently. Track saturation by location and conflicting assignments at each step. | ADR-001, ADR-004 · shared database and site contention |
| 7 · High | Maintainability · NFR-07 · QAS-06 | Raise the minimum for future bookings. Preserve the prior policy version and historical bookings. | ADR-001, ADR-002 · explicit ownership requires review |
| 8 · High | Observability · NFR-11 · QAS-10 | Reconstruct an uncertain unlock from redacted signals and distinguish timeout from rejection. | ADR-005, ADR-007 · correlation and privacy controls |
| 9 · High | Testability · NFR-12 · QAS-11 | Replay the same deadline and device sequence without hardware and compare normalized outcomes. | ADR-005, ADR-006 · simulator maintenance |
| 10 · Medium | Usability · NFR-08 · QAS-07 | Show a count before confirmation and the current number after a swap, without exposing other bookings. | ADR-001, ADR-006 · an extra refresh may be needed |
| Cross-cutting · Required | Auditability · NFR-09 · QAS-08 | Every scoped sensitive read or business change has the required event evidence. | ADR-002, ADR-007 · durable writes and retention cost |

Audit records support accountability. Operational signals support diagnosis. A latency metric cannot replace the audit record for an unlock decision. Use bounded operation and outcome labels on metrics. Keep high-cardinality correlation identifiers in restricted event data, separate from credentials.

## Review tests for competing goals

- **Correctness versus throughput.** For AC-04-08, both 49 and 51 successes fail the scenario. Check distinct assignments and all conflict outcomes before comparing throughput. A fast incorrect run cannot establish a capacity claim.
- **Access versus availability.** For AC-06-06 and AC-13-04, a device timeout cannot become an inferred failure. Preserve custody and provide an inspection path. Count the resulting service interruption separately from student faults.
- **Freshness versus speed.** For AC-02-04, inject an obsolete site label and a new maintenance state. A label may lag. The eligibility count and confirmation must exclude the affected locker at their respective decision points.
- **Testability versus trust.** For AC-07-05, reproduce late evidence with a test identity. A production deployment must reject that identity even if the payload is well formed.

## Measurement gates

Zero conflicting assignments, unauthorized successful accesses, activations without verified unlock and unsafe reallocations are correctness conditions. These do not imply zero service errors. Measure success, rejection and infrastructure failure separately.

| Before | Agree or document | Evidence |
| --- | --- | --- |
| First integration tests in Mission 02 | Deterministic fixtures, clock source, transaction boundaries and redaction checks | Database and simulator test records |
| Performance and capacity experiments | Request mix, concurrency, dataset, observation period and latency criteria | [Notebook protocol](../research/research-notebook.md), raw timings and saturation curve |
| Recovery exercises | Permitted service windows, outage budget, recovery time and tolerated data loss | Fault timeline and post-recovery invariant checks |
| Usability study and live pilot | Task definitions, participant profile, success criteria, privacy and retention policy | Task observations and review of stored fields |

Numeric thresholds remain TBD until the team has a justified workload and acceptance criteria. The initial priorities are inputs to later architecture evaluation, including Mission 13.

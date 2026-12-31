# Mission 01 · Architecture under pressure

**Design baseline for review · 2026-12-30 · University Locker System**

A student can have a confirmed reservation for 10:00 while the previous user still has belongings in the locker at 10:01. The schedule tells us who was promised service. The custody record tells us whose belongings we must protect. The architecture must answer both questions before authorizing access.

[Requirements](requirements.md) · [Quality priorities](quality-attributes.md) · [Traceability](traceability-matrix.md) · [AI review](architecture/ai-architecture-review.md) · [Research notebook](../research/research-notebook.md)

## 1. System boundary

![C4 system context and container views of the university locker system](../diagrams/architecture.svg)

[Open the full diagram](../diagrams/architecture.svg) · [Edit the Structurizr model](../diagrams/architecture.dsl)

**Context.** Students check counts and book across university locations. University Administrators configure policy and inventory. Locker Operators inspect assigned sites and attest release. An external identity provider establishes identity. The reader and lock controller request an NFC decision and report physical outcomes. A test provider and simulator stand in for these integrations during development.

**Containers.** The web client presents role-specific workflows. A single FastAPI application owns authorization and all business commands. PostgreSQL holds authoritative records. Redis accelerates public location metadata. Only the API accesses the stores. The controller communicates directly with the API under a device identity. A student browser cannot supply trusted device evidence. The contract separates user `bearerAuth` from `deviceBearerAuth`. Among device operations, only release accepts either principal type, subject to release authority and trusted evidence.

The two C4 views describe the same relationships. The SVG uses a hand-arranged layout. To change it, edit the DSL model, check both views in Structurizr, then update the SVG labels and edges together. The model describes a target design. No service is deployed in this mission.

## 2. Decisions and ownership

| Record | Choice | Principal cost |
| --- | --- | --- |
| [ADR-001](architecture/adr/ADR-001.md) | One modular FastAPI application | Shared deployment and failure domain |
| [ADR-002](architecture/adr/ADR-002.md) | PostgreSQL with module-owned writes | Shared database capacity and migration coordination |
| [ADR-003](architecture/adr/ADR-003.md) | Cache public metadata only | Availability queries still reach PostgreSQL |
| [ADR-004](architecture/adr/ADR-004.md) | Short transactions, ordered locks and exclusions | Contention on popular locations |
| [ADR-005](architecture/adr/ADR-005.md) | Device port with a controlled simulator | Physical behavior still needs field validation |
| [ADR-006](architecture/adr/ADR-006.md) | Independent schedule, custody and release evidence | Reconciliation and manual inspection |
| [ADR-007](architecture/adr/ADR-007.md) | Identity adapter and scoped authorization | Integration and revocation tests |

### Module responsibilities

The names below denote internal boundaries. Module calls run in process. A use case can pass a transaction to several owners. Each owner validates its own writes. The caller commits once or rolls back all effects.

| Module | Owns | Entry points in the [planned contract](specifications/openapi.yaml) |
| --- | --- | --- |
| Identity & Access | Principal mapping, roles, site grants, card binding and revocation | All authenticated operations, with external sign-in and supervised recovery outside the public contract |
| Locations | Sites, schedules and exceptions | `listLocations`, `createLocation`, `updateLocation` |
| Lockers | Inventory, operational state and current occupancy evidence | `createLocker`, `updateLocker` |
| Reservations | Booking interval, lifecycle, policy versions, retry records and owner notifications | `createReservation`, `listOwnReservations`, `getReservation`, `requestReservationCancellation`, `getReservationPolicy`, `updateReservationPolicy` |
| Allocation | Eligibility query, student commitments and locker assignment history | `getLocationAvailability`, internal assignment and replacement commands |
| NFC & Devices | Device scope, decision, grant, physical result and interruption evidence | `authorizeLockerAccess`, `recordUnlockResult` |
| Release & Recovery | Release confirmation, custody, return classification and incident resolution | `confirmLockerRelease`, internal reconciliation |
| Reporting & Audit | Append-only business events, scoped detail and aggregates | `getUsageReport`, `listAuditEvents` |

Reservations coordinates booking. Release & Recovery coordinates handover and reconciliation by requesting changes from the owners above. Neither the cache nor a report can change an assignment. Every sensitive staff read must append its own audit record. State changes and their required audit entries share a transaction. No payment, waiting-list or QR component is needed.

## 3. Critical paths

### Search and confirm

1. Resolve the actor, site and interval. Compare offset-aware instants with half-open intervals `[startAt, endAt)`. Start may be now through seven days ahead inclusive. The entire interval must fit operating hours. Enforce the versioned 60–1,440 minute range in 30-minute steps, subject to tighter active bounds. An invalid stored policy blocks new bookings and availability with `RESERVATION_POLICY_UNAVAILABLE`. Keep existing bookings intact. Administrators may narrow or restore future bounds within the fixed limits. They cannot change the step or horizon. Reject invalid updates without replacing the active version.
2. Count eligible lockers from one database snapshot using the same eligibility rules as allocation. Exclude inactive, maintenance, occupied, unknown, unreleased and conflicting lockers. Return only the count. It confers no claim to a locker.
3. For a new student command, reject any client-selected locker. Resolve retries before reapplying time-sensitive policy to an existing success. In the [allocation transaction](architecture/adr/ADR-004.md), recheck conflicts for the student across sites and lock an eligible candidate. Save the policy version, booking, assignment, audit event and retry result together.
4. Return the number after commit. If the reply is lost, the same request can recover the committed result. The current assignment is available from `getReservation`. A historical reply never authorizes an old locker.

For access, the original grant’s `eventId` links the reported `assignmentId`, `lockerId` and `occurredAt` to the device. Release retries use `confirmationId` and the custody assignment. Keep these identifiers separate from the booking `Idempotency-Key`.

### Handover and access

1. At start and before first access, recheck eligibility against the current assignment, excluding its own claim. If a previous user still holds custody, protect that user's retrieval right. Find an alternative at the same site for the whole remaining interval. Atomically replace the incoming assignment, revoke its old entitlement and persist an owner update. Communicate the new number through the authenticated reservation view. Delivery and acknowledgement details remain open.
2. If no suitable substitute exists and non-use is certain, cancel unused service without student fault. After an attempted unlock, replacement requires confirmed failure and empty-state evidence. A timeout blocks automatic attempts and replacement until investigation.
3. Authenticate the device separately. Check the NFC binding, owner, assignment, time, mode and physical conditions. Persist the grant or denial. Only the linked trusted success can activate the booking. Never hold a database lock while waiting for hardware. Treat a possible opening as a barrier to release until reconciled.
4. For first use, subtract the union of verified interruptions from elapsed time. Resume after restoration has been communicated. Accept success exactly at 30 usable minutes if before `endAt`. An invalid card alone does not pause time. Resolve outstanding evidence before recording a single `NO_SHOW`. A post-use fault retains custody. If verified disruption cuts the opportunity short at the original end and non-use is certain, cancel for service failure without a no-show.

### Expiry and release

- A trusted empty-state confirmation must cover the relevant assignment after its last possible opening. An authorized operator or controlled simulator can provide it in the prototype. The student cannot self-certify. Replays preserve the first trusted release.
- At the scheduled end, stop ordinary access. An expired occupied locker permits only supervised retrieval by the verified original owner. Unknown occupancy goes to inspection. A later reservation cannot take possession on elapsed time alone.
- Record the original end and actual release separately. Compare exact instants before rounding. Release at the end wins over expiry. Early confirmation frees the unused interval subject to eligibility. Technical delay never creates adverse history. Preserve uncertain attribution for review. See [BR-28 through BR-40 and the seven-state lifecycle](specifications/business-rules.md).

## 4. Failure and recovery boundaries

| Failure | Safe response | Evidence to inspect |
| --- | --- | --- |
| Redis timeout or stale label | Read authoritative metadata or omit the cache. Recheck site eligibility in PostgreSQL. | Cache outcome and database latency |
| PostgreSQL unreachable or commit outcome unknown | Withhold new grants and confirmations. Resolve the original command by key after recovery. Keep custody until evidence is reconciled. | Retry record, current claim and audit entry |
| Backend restart during a deadline | Revisit due records from persisted state using the same guarded transition as a live request. Reconcile pending device evidence first. | Event occurrence and receipt order, prior transition and remaining allowance |
| Duplicate, contradictory or late device result | Deduplicate exact replay, retain contradictory evidence for review and protect the latest assignment. | Device, event and assignment correlation |
| Identity service unavailable | Deny operations whose identity or authority cannot be established. Route recovery to authorized staff. | Scoped reason without credentials |
| Maintenance affects confirmed bookings | Block affected capacity, flag commitments and repeat the handover check. | Actor, location, incident and affected assignments |

Deadline processing initially runs inside the application with durable due times and guarded updates. Multiple workers must be safe to repeat the same check. An in-memory timer alone cannot recover a missed deadline.

## 5. Design checks and limits

[Scenario walkthroughs](architecture/ai-architecture-review.md) challenge these decisions against Mission 00. The [notebook](../research/research-notebook.md) separates predictions from future measurements. Revisit the single deployment if measured bottlenecks or isolation needs justify extraction. Evaluate additional infrastructure in the corresponding course missions.

**Before real devices:** agree on identity and device trust, clock tolerance, reporting deadlines, evidence of empty state and supervised retrieval. The current release request carries no client occurrence timestamp. In a synchronous prototype the trusted confirmation transaction timestamps the observation. Delayed physical observations require authenticated occurrence evidence and a reviewed contract change before they can support exact historical release times. Never infer them from an untrusted client or overwrite them on retry.

**Before claiming service levels:** agree on workload, latency, operating window, recovery, retention and usability targets. The design establishes no demonstrated capacity. The 17 API operations remain planned.

# Business Rules

**Project:** University Locker Reservation and Smart Locker Management System  
**Document:** Business Rules  
**Version:** 0.3<br>
**Status:** Mission 00 revision for owner review<br>
**Last Updated:** 2026-12-28

---

## 1. Purpose and Authority

This document defines the detailed business rules governing reservation creation, automatic locker assignment, availability, access, reservation expiration, no-shows, locker release, and administrative operations.

The rules are normative for the Mission 00 specification. `../requirements.md` contains the requirements-level summary; `../acceptance-criteria.md` defines observable scenarios; `openapi.yaml` describes the planned API contract; and `../traceability-matrix.md` maps the relationships. The BR identifiers in this document are the authoritative identifiers and must be used consistently by all other artifacts.

## 2. Reservation Rules

### BR-01 — Year-Round Reservations

The system must support locker reservations throughout the calendar year, including academic breaks, subject to university operating policies and locker availability.

### BR-02 — Free Usage

Locker reservation and usage must be free of charge in the initial version. The system must not charge students for making or using reservations. Payment processing and automatic collection of financial penalties are out of scope for the initial version.

### BR-03 — Student-Selected Duration

Students select multiples of 30 minutes. The system policy allows 60 to 1,440 minutes (24 hours), inclusive. The full range applies at initialization. Only a University Administrator may adjust the active bounds for future bookings. Both bounds must be multiples of 30 within that range, with the minimum at or below the maximum. The step and seven-day booking horizon are fixed.

Reject invalid updates and retain the current policy version. If the stored policy is incomplete or invalid, return RESERVATION_POLICY_UNAVAILABLE for availability and new booking requests. Do not substitute defaults, create a reservation or assign a locker. Record the effective policy version on confirmation and preserve existing bookings.

### BR-04 — Automatic Locker Assignment

The system must select and assign an eligible locker to each successfully confirmed reservation. Students must not be allowed to manually select a locker number. The assigned locker number must be communicated to the student only after the reservation has been confirmed.

### BR-05 — Reservation Time Interval

Every reservation must have a defined start time and scheduled end time. The system must use these values to determine reservation validity, expiration, and return classification. Use [startAt, endAt). Adjacent intervals do not overlap. Eligibility at handover still requires actual release by the previous occupant. Compare instants with explicit offsets. Duration increments do not restrict the start minute.

### BR-06 — No Overlapping Reservations

The system must prevent conflicting confirmed reservation assignments for the same locker. CONFIRMED, PENDING_RESOLUTION and ACTIVE assignments block the committed interval. An ended interval never overrides physical protection. A locker must not be assigned to another reservation when the requested interval conflicts with an existing confirmed assignment.

### BR-07 — Concurrent Reservation Requests

When multiple students request the last eligible locker for conflicting time intervals at nearly the same time, only one request may be successfully confirmed for that locker. The system must process allocation in a way that prevents duplicate assignment. A request that cannot be confirmed because the capacity has been consumed must be rejected with an appropriate conflict or availability response.

For N independent valid requests competing for K equivalent eligible lockers during a common interval under healthy service, exactly min(N, K) succeed. Reject the remaining conflicts. Apply the same exclusion to replacements. The particular transaction, locking, or database mechanism is an implementation decision for a later mission.

## 3. Locker Availability and Assignment Rules

### BR-08 — Availability Display

For a selected location and requested time interval, the student-facing interface must display the number of lockers eligible for a new reservation. It must not display a selectable list of individual locker numbers before the system makes an assignment.

Students are shown a count, never an inventory of unassigned identifiers. A count does not hold capacity. A currently confirmed-empty locker can have successive future reservations. The availability count must exclude lockers that are operationally ineligible, occupied, of unknown occupancy, or already assigned to a conflicting reservation.

### BR-09 — Locker Assignment Confirmation

After successful reservation confirmation, the system must display the assigned locker number and associate the locker assignment with the reservation and student account. The student must not be able to change the assigned locker by submitting a preferred locker number.

### BR-10 — Occupied Locker Protection

A locker containing a student's belongings must remain unavailable for new reservations even after the associated reservation has expired, been cancelled, or otherwise reached a terminal reservation state. Reservation expiration or cancellation alone must not make an occupied locker available to another student.

### BR-11 — Early Locker Release

If a student completely empties and releases the assigned locker before the scheduled reservation end time, and the empty state is confirmed under the approved release process, the system must record the actual release event, complete the reservation, and make the locker eligible for future reservations if its operational status permits.

The reservation must not continue to be treated as active after a valid early release has been confirmed.

## 4. Access Control Rules

### BR-12 — NFC-Based Access

Registered university NFC student cards are the primary mechanism for student locker access in the initial version. Before authorizing access, the system must verify the card's association with a valid student identity and apply the relevant reservation and locker checks.

### BR-13 — Student Reservation Ownership

A student may access only the locker assigned to that student's reservation and only under the access conditions applicable to that reservation. A student must not access another student's locker, even when both lockers are in the same location.

### BR-14 — Restricted Access After Reservation Expiration

When a reservation has reached its scheduled end time but the assigned locker remains occupied, only the verified original owner may retrieve belongings under authorized supervision. Deny automatic access when occupancy is unknown and refer the case to a Locker Operator. After release the previous entitlement ends. This limited retrieval access must not authorize continued storage use or access by another student.

### BR-15 — No Automatic Reservation Extension

Access granted after the scheduled reservation end time for retrieval of belongings must not automatically extend the reservation. The original scheduled end time remains unchanged, and the actual locker-release time must be recorded separately.

### BR-16 — Unauthorized Access Prevention

The system must deny locker-access requests when the identity, reservation ownership, reservation status, access period, or locker conditions do not authorize the request. Access checks must not rely solely on possession of an NFC card; the reservation and ownership conditions must also be evaluated.

## 5. Reservation Expiration and Locker Return Rules

### BR-17 — Reservation Expiration

The system must identify a reservation as expired when its scheduled end time is reached, if active and awaiting release. Resolve other states under Section 9. Expiration changes the reservation lifecycle state but does not prove that the locker is physically empty.

### BR-18 — Separate Reservation and Release Times

The system must store the scheduled reservation end time and the actual locker-release time as distinct values. The actual release time must represent the time the locker was confirmed empty and released, not merely the scheduled reservation end time or the time a user requested release.

### BR-19 — Late Return Recording

When a locker is confirmed empty and released after the scheduled reservation end time, the system must:

- Preserve the original scheduled reservation end time.
- Record the actual release time.
- Calculate and store the elapsed delay.
- Associate the late-return record with the relevant reservation, student, and locker.

Late-return information is retained for administrative monitoring and potential future policy review. The initial version must not automatically charge a student or collect a financial penalty.

### BR-20 — Early Return Recording

A release exactly at the scheduled end completes the reservation on time with zero delay.

When a locker is confirmed empty and released before the scheduled reservation end time, the system must:

- Record the actual release time.
- Record the early-return event.
- Complete the reservation.
- Make the locker eligible for future reservations if it is operationally eligible.

A student must not be required to wait until the scheduled end time to release a locker that has been emptied and validly released.

## 6. No-Show Rules

### BR-21 — No-Show Time Limit

A student has 30 minutes of usable time from the scheduled start for the first successful NFC unlock. A verified success exactly at that deadline counts if it precedes endAt. A grant alone is insufficient. A first unlock after the effective deadline cannot activate the reservation.

### BR-22 — Automatic No-Show Cancellation

After the allowance elapses, resolve pending device evidence before deciding. If there was no timely success or service exception, transition once to NO_SHOW. This state represents cancellation for non-attendance. Do not follow it with CANCELLED. Apply BR-10, BR-26 and BR-28 independently. A failed presentation of an invalid card does not pause the clock.

### BR-23 — No-Show Event Recording

The system must record each no-show cancellation with the related reservation, assigned locker, event time, and no-show reason. The event must be available to authorized personnel for administrative review.

## 7. Administrative Rules

### BR-24 — Administrative Management

Authorized personnel must be able to manage locker locations, locker records, operational status, and permitted reservation information according to their assigned permissions. Administrative actions must respect reservation, occupancy, and access-control rules; an administrative status change must not silently make an occupied locker available.

### BR-25 — Role-Based Access Control

The system must enforce role-based access permissions for the following roles:

- **Student:** May view locations and availability, create and manage their own reservations under the applicable policy, and access their assigned locker under valid access conditions.
- **University Administrator:** May perform authorized university-level management and configuration tasks and view permitted administrative information.
- **Locker Operator:** May perform assigned operational tasks related to lockers, maintenance, inspection, and release handling. The role does not automatically grant all university-administrator permissions.

Users must not perform operations outside the permissions assigned to their roles. The detailed permission matrix may be refined during design, but role separation is required.

## 8. Additional Operational and Audit Rules

### BR-26 — Locker Operational Eligibility

Only lockers whose operational status permits use may be considered for new reservations. A locker marked inactive or under maintenance must not be assigned to a new reservation. Operational status must be managed separately from occupancy status: a locker may be operational but occupied, or operational but of unknown occupancy.

### BR-27 — Access Event Recording

Every locker-access attempt must produce an access event record, whether access is granted or denied. The record must contain, where available and applicable:

- Event timestamp.
- Locker identifier.
- Related reservation identifier, if known.
- Associated student or actor identifier, if known and permitted.
- Result (granted or denied).
- A reason or decision code for denied requests.
- Trusted event source or access device reference.

Raw NFC card secrets, raw credential payloads, and other sensitive authentication material must not be stored in ordinary access logs. Record retention duration and additional audit fields remain subject to security and privacy decisions.

### BR-28 — Confirmed Empty-State and Release Requirement

A locker must not become eligible for reassignment until its empty state and actual release have been confirmed through an approved trusted process. A locker whose occupancy state is unknown must be treated as unavailable for new assignments whenever emptiness is required to protect a student's belongings.

In the prototype, a permitted Locker Operator or a trusted simulator in a test environment may attest emptiness. Production device integration remains open. A student request, an expired reservation or a closed door alone cannot establish release. Evidence must relate to the current assignment and follow the last possible opening. An empty observation without confirmed release is insufficient for reassignment.

### BR-29 — Cancellation policy

Only the student owner may voluntarily cancel before startAt. From startAt onward, reject voluntary cancellation. After use, offer early release instead. Administrative or service cancellation requires authority, a cause and evidence that use has not begun. Cancellation never overrides BR-10 or BR-28.

### BR-30 — Safe replacement

At the scheduled start and before first access, recheck location, operation, occupancy, prior release and outstanding assignments. When the former occupant blocks handover or the locker is unavailable before an unlock attempt, find an eligible replacement at the same location covering the entire remaining interval. Change the current assignment atomically, revoke the incoming student's obsolete entitlement, preserve the previous occupant's retrieval right, record both assignments and communicate the new number to the incoming owner. Prevent concurrent replacement of the same capacity.

### BR-31 — Unavailable service

If replacement is required and unavailable, or service cannot be provided by endAt, cancel unused service without adverse history. Record actor, reason and underlying incident separately. If use is uncertain, first establish what happened under BR-33. Preserve custody and recovery rights throughout investigation.

### BR-32 — Unlock evidence

Associate each command with its authorization event, reservation, assignment, locker and trusted device. Record the occurrence and receipt times separately. Only a verified SUCCESS for a granted command on the right assignment at a permitted time can activate the reservation. Record FAILED independently. A timeout is UNKNOWN with reason TIMEOUT. Evidence for one assignment must never grant access to another.

### BR-33 — Device incidents

On failure or uncertainty, notify the scoped operator and remove the affected locker from new allocations. After an attempted unlock, automatic replacement requires proof of failure and confirmed emptiness. For an ambiguous outcome, block further automatic attempts and replacement until investigation resolves it. Once use has begun, retain the current reservation and open a separate incident. Ordinary expiry still applies. Protect belongings until verified release.

### BR-34 — Usable allowance

Subtract the union of verified service interruptions from elapsed time since startAt. An interruption runs from loss of service until use is restored and communicated. Ignore time before startAt. Resume the remaining allowance only, never extend endAt. For an 08:00 start with an interruption from 08:20 to 08:35, the effective deadline is 08:45, subject to endAt. If the end cuts short the opportunity because of service failure, apply BR-31. Order evidence by trusted occurrence time. Conflicting late evidence requires an audited review and must not silently reopen terminal access.

### BR-35 — Student overlap

Prevent overlapping commitments for one student across locations, including concurrent submissions. CONFIRMED, PENDING_RESOLUTION and ACTIVE bookings hold the student interval. Non-overlapping bookings are permitted. A completed early return frees the unused interval, subject to handover protection.

### BR-36 — Booking window

Start times must be from now through seven days ahead, inclusive. The full requested interval must be allowed by the location schedule, including on holidays. No direct extension is available. A new request undergoes all eligibility checks.

### BR-37 — Lost, damaged or replaced cards

Verify the reporting student's identity, deactivate the affected credential and bind a replacement only to the same verified identity. Deny the former credential. Emergency retrieval requires a scoped operator, identity verification and a recorded outcome. No QR fallback is offered.

### BR-38 — Retry safety

Repeated delivery of the same booking request, assignment change, unlock result or release confirmation must have one business effect. Scope retry identifiers to actor and operation. Reject different content under the same identifier. Preserve contradictory or stale device reports for review without changing the current assignment or release time.

### BR-39 — Role and event scope

| Actor | Permitted scope |
| :--- | :--- |
| Student | Own bookings, current assigned number, changes and safe reasons. No other student's information. |
| Locker Operator | Assigned locations only. Inspect, report faults, update permitted operational fields, confirm release and review necessary incidents. No university-wide policy changes. |
| University Administrator | Authorized locations, locker configuration, policy bounds, usage and permitted audit details. Physical confirmation requires separate operator authority. |
| Trusted Locker Access Device | Only its own authorized equipment and linked operations. No management or history access. |

Staff can inspect capacity in scope. Student-only actions require the Student role. Log sensitive reads, administrative changes and technical decisions with actor or source, time, target and outcome. Separate operational events from aggregate reporting. Never disclose raw credentials. When maintenance or location deactivation affects bookings, flag them for review without releasing property.

### BR-40 — Return classification and responsibility

Compare trusted actualReleaseAt with the original endAt before rounding. Earlier, equal and later releases are EARLY_RETURN, ON_TIME_RETURN and LATE_RETURN respectively. Delay is the positive part of the difference. Preserve exact timestamps even for sub-minute delays. Record responsibility separately. Technical delays carry no adverse student history. Hold any adverse attribution while the cause is uncertain. No automatic financial penalties or suspension apply. Unused cancellations and no-shows do not generate synthetic returns.

## 9. Reservation state machine

| Current state | Trigger | Next state | Outcome |
| :--- | :--- | :--- | :--- |
| New request | Successful assignment | CONFIRMED | Store one current locker and policy version. |
| CONFIRMED | First timely verified unlock | ACTIVE | End first-use tracking. |
| CONFIRMED | Valid pre-use cancellation | CANCELLED | Record cause and preserve occupancy protection. |
| CONFIRMED | Allowance exhausted under BR-22 | NO_SHOW | Record non-attendance once. |
| CONFIRMED | Service obstruction or unresolved outcome | PENDING_RESOLUTION | Block unsafe access and record the interruption. |
| PENDING_RESOLUTION | Original or replacement service restored before end | CONFIRMED | Communicate assignment and resume remaining time. |
| PENDING_RESOLUTION | Timely unlock established | ACTIVE | Apply subsequent events in occurrence order. |
| PENDING_RESOLUTION | Investigation establishes a true no-show | NO_SHOW | Require the full usable allowance and no unresolved exception. |
| PENDING_RESOLUTION | Service cannot be delivered and non-use is confirmed | CANCELLED | Record service cause without student fault. |
| ACTIVE | Technical incident during use | ACTIVE | Retain custody and open an incident. |
| ACTIVE | Confirmed release at or before end | COMPLETED | Record early or on-time release. |
| ACTIVE | Scheduled end reached without confirmed release | EXPIRED | Stop ordinary access and preserve retrieval rights. |
| EXPIRED | Verified release received | COMPLETED | Classify by actual occurrence, even if reported late. |

At endAt, stop ordinary access in every state. Process delayed lifecycle events in timestamp order. If use remains uncertain, retain PENDING_RESOLUTION for investigation only. A trusted release exactly at endAt takes precedence over expiry. If a valid first unlock was reported late, apply the subsequent expiry or release immediately when due. COMPLETED, NO_SHOW and CANCELLED are terminal. An audited correction never automatically restores access.

## 10. System Invariants

These invariants must always hold. They are also summarized in `../requirements.md` Section 11.

| ID | Invariant |
| :--- | :--- |
| INV-01 | A locker must not have conflicting confirmed reservation assignments for overlapping time intervals. |
| INV-02 | Every confirmed reservation must reference exactly one current locker selected by the system. |
| INV-03 | A locker whose operational status is inactive or under maintenance must not be assigned to a new reservation. |
| INV-04 | A locker known to be occupied must not be reassigned, even after its reservation expires or is cancelled. |
| INV-05 | A locker must not be considered available for reassignment until its empty state and release are confirmed; unknown occupancy is insufficient. |
| INV-06 | A student may access only their own assigned locker and only when the applicable identity, reservation, and access conditions authorize it. |
| INV-07 | Scheduled reservation end time and actual locker-release time must be represented separately. |
| INV-08 | No-show processing must be based on the absence of a successful NFC unlock within 30 usable minutes and must not override occupied-locker protection. |
| INV-09 | Required access, reservation-lifecycle, no-show, release, and administrative events must be recorded for audit. |

## 11. Error Codes

The following error identifiers are proposed business/API contract codes for Mission 00. Operation responses are described in `openapi.yaml`. They do not imply that the API or error handling has already been implemented.

| Error Code | Meaning | Typical Condition |
| :--- | :--- | :--- |
| `INVALID_RESERVATION_INTERVAL` | The requested start/end interval is invalid. | Start outside the inclusive seven-day window or interval outside location hours (422). |
| `RESERVATION_DURATION_OUT_OF_POLICY` | The requested duration violates configured duration limits. | Duration outside the active bounds or not a multiple of 30 minutes (422). |
| `NO_LOCKER_AVAILABLE` | No eligible locker is available for the requested interval. | Capacity is exhausted or all lockers are operationally/physically ineligible. |
| `RESERVATION_CONFLICT` | The request conflicts with an existing assignment. | Another request has already confirmed the last eligible locker. |
| `LOCKER_UNAVAILABLE` | The locker cannot be assigned or accessed in the requested context. | Locker is inactive, under maintenance, occupied, or otherwise ineligible. |
| `ACCESS_DENIED` | The access request is not authorized. | Invalid identity, ownership mismatch, expired permission, or role restriction. |
| `RESERVATION_NOT_CANCELLABLE` | The reservation cannot be cancelled under the applicable policy. | Cancellation policy rejects the request. |
| `LOCKER_NOT_CONFIRMED_EMPTY` | The locker cannot be released for reassignment. | Empty state is unknown or not confirmed. |
| `FORBIDDEN` | The authenticated actor lacks permission for the operation. | Student attempts an administrative operation. |
| `NOT_FOUND` | The requested resource does not exist or is not visible to the actor. | Unknown or inaccessible reservation, locker, or location identifier. |
| `INVALID_REQUEST` | Input is malformed or contains forbidden fields. | Manual locker selection or invalid policy bounds (400). |
| `UNAUTHENTICATED` | Missing or invalid authentication. | Missing bearer token (401). |
| `INTERNAL_ERROR` | Processing failed unexpectedly. | Internal service failure (500). |
| `RESERVATION_POLICY_UNAVAILABLE` | Active policy configuration is incomplete or invalid. | Service cannot validate a request (500). |
| `STUDENT_RESERVATION_CONFLICT` | The student already holds an overlapping booking. | Conflicting request across sites (409). |
| `RETRY_KEY_CONFLICT` | Retry key reused with changed input. | Conflicting replay (409). |
| `DEVICE_REPORT_CONFLICT` | Stale or inconsistent result. | Device reports another assignment (409). |

## 12. Open Business Rules and Deferred Decisions

Duration bounds, the seven-day booking horizon, the attendance allowance, replacement behavior and lifecycle states are settled. The student concurrency policy, cancellation cutoff, operator supervision and credential recovery procedures await final review. Identity integration, production hardware, trusted clock tolerance, device reporting deadlines, campus schedules and retention policy remain open. See Section 14 of the SRS.

## 13. Domain Model (Conceptual)

The following domain concepts and relationships are sufficient for Mission 00. They describe the problem domain without prescribing database tables, ORM models, or service boundaries.

| Concept | Main Responsibility / Information |
| :--- | :--- |
| `Student` | Represents a university student identity associated with reservations and locker access. |
| `UserRole` | Represents the actor's role and permissions, including Student, University Administrator, and Locker Operator. |
| `Location` | Represents a university location containing lockers. |
| `Locker` | Represents a locker with a unique identifier, location, locker number, operational status, and occupancy status. |
| `Reservation` | Represents the student request and confirmed assignment, including start time, scheduled end time, lifecycle state, and assigned locker. |
| `AccessEvent` | Represents a successful or unsuccessful locker-access attempt, with event time and decision information. |
| `LockerReleaseEvent` | Represents the confirmed physical release of an emptied locker and its actual release time. |
| `AdministrativeEvent` | Represents a relevant administrative action or status change that must be auditable. |
| `Assignment` | Historical or current locker selection with a stable reference and effective times. |
| `ReservationPolicy` | Versioned duration bounds captured on confirmation. |
| `UnlockResult` | Device outcome linked to an authorized attempt, with occurrence and receipt times. |
| `ServiceIncident` | Interruption, resolution, notification and delay attribution. |

Conceptual relationships:

- One `Location` contains zero or many `Locker` records; each `Locker` belongs to one `Location`.
- One `Student` may have zero or many `Reservation` records; each reservation belongs to one student.
- One `Locker` may be referenced by many reservations over time, but the business rules prohibit conflicting assignments and prohibit reassignment while occupied or not confirmed empty.
- One `Reservation` retains its assignment history. Only one assignment can be current, and historical references grant no access.
- One `Reservation` may have zero or many `AccessEvent` records.
- A reservation may have no release event until the locker is released; once a release is confirmed for that reservation, the corresponding `LockerReleaseEvent` records the actual release.
- Administrative actions are associated with the responsible authorized actor when available.

### 13.1 Locker Status Dimensions

Operational condition and physical occupancy must not be represented as the same concept.

| Dimension | Example Values | Meaning |
| :--- | :--- | :--- |
| Operational status | `ACTIVE`, `INACTIVE`, `MAINTENANCE` | Whether the locker is eligible from an operational perspective. |
| Occupancy status | `EMPTY`, `OCCUPIED`, `UNKNOWN` | Whether the locker is physically empty. |

A locker can be `ACTIVE` and `OCCUPIED`; it is not assignable in that state. A locker with occupancy `UNKNOWN` must not be assumed empty. A locker marked `INACTIVE` or `MAINTENANCE` must not be assigned even if it is empty.

## 14. Document History and Review

| Version | Date | Changes | Status |
| :--- | :--- | :--- | :--- |
| 0.1 | 2026-12-27 | Initial business-rule draft with BR-01 through BR-25. | Superseded draft |
| 0.2 | 2026-12-28 | Added operational eligibility, access-event recording, confirmed-empty release, cancellation abstraction, state machine, invariants, error codes, and conceptual domain model; clarified no-show release protection. | Mission 00 Draft |
| 0.3 | 2026-12-28 | Added BR-30 through BR-40, service recovery, timing boundaries, audit scope and seven reservation states. | Pending final review |

**AI Assistance:** AI assistance was used to structure and cross-check the rules. Project team decisions are recorded as resolved where stated; remaining policy and hardware decisions are explicitly open.

**Human Review Status:** Pending project-owner approval.  
**Reviewer:** Project Owner  
**Review Date:** Pending

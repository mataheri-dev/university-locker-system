# Business Rules

**Project:** University Locker Reservation and Smart Locker Management System  
**Document:** Business Rules  
**Version:** 0.2  
**Status:** Mission 00 Draft — Prepared for Project Owner Review  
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

Students must be able to select their desired reservation duration within the minimum and maximum limits configured under the university's reservation policy. The actual minimum and maximum values remain TBD and must not be hard-coded as assumed values in Mission 00.

### BR-04 — Automatic Locker Assignment

The system must select and assign an eligible locker to each successfully confirmed reservation. Students must not be allowed to manually select a locker number. The assigned locker number must be communicated to the student only after the reservation has been confirmed.

### BR-05 — Reservation Time Interval

Every reservation must have a defined start time and scheduled end time. The system must use these values to determine reservation validity, expiration, and return classification. The exact boundary convention for adjacent intervals remains an open policy/design decision.

### BR-06 — No Overlapping Reservations

The system must prevent conflicting confirmed reservation assignments for the same locker. A locker must not be assigned to another reservation when the requested interval conflicts with an existing confirmed assignment.

### BR-07 — Concurrent Reservation Requests

When multiple students request the last eligible locker for conflicting time intervals at nearly the same time, only one request may be successfully confirmed for that locker. The system must process allocation in a way that prevents duplicate assignment. A request that cannot be confirmed because the capacity has been consumed must be rejected with an appropriate conflict or availability response.

The business outcome is that one locker is never confirmed for multiple conflicting reservations. The particular transaction, locking, or database mechanism is an implementation decision for a later mission.

## 3. Locker Availability and Assignment Rules

### BR-08 — Availability Display

For a selected location and requested time interval, the student-facing interface must display the number of lockers eligible for a new reservation. It must not display a selectable list of individual locker numbers before the system makes an assignment.

The availability count must exclude lockers that are operationally ineligible, occupied, of unknown occupancy when emptiness is required, or already assigned to a conflicting reservation.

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

When a reservation has reached its scheduled end time but the assigned locker remains occupied, the original student may retain access only for retrieving their belongings, subject to the approved access process. This limited retrieval access must not authorize continued storage use or access by another student.

### BR-15 — No Automatic Reservation Extension

Access granted after the scheduled reservation end time for retrieval of belongings must not automatically extend the reservation. The original scheduled end time remains unchanged, and the actual locker-release time must be recorded separately.

### BR-16 — Unauthorized Access Prevention

The system must deny locker-access requests when the identity, reservation ownership, reservation status, access period, or locker conditions do not authorize the request. Access checks must not rely solely on possession of an NFC card; the reservation and ownership conditions must also be evaluated.

## 5. Reservation Expiration and Locker Return Rules

### BR-17 — Reservation Expiration

The system must identify a reservation as expired when its scheduled end time is reached, unless it has already been completed or cancelled. Expiration changes the reservation lifecycle state but does not prove that the locker is physically empty.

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

When a locker is confirmed empty and released before the scheduled reservation end time, the system must:

- Record the actual release time.
- Record the early-return event.
- Complete the reservation.
- Make the locker eligible for future reservations if it is operationally eligible.

A student must not be required to wait until the scheduled end time to release a locker that has been emptied and validly released.

## 6. No-Show Rules

### BR-21 — No-Show Time Limit

A student must successfully unlock the assigned locker using the registered NFC student card within 30 minutes after the scheduled reservation start time. The 30-minute interval is the initial no-show window.

### BR-22 — Automatic No-Show Cancellation

If no successful NFC unlock of the assigned locker has occurred within 30 minutes after the scheduled reservation start time, the system must identify the reservation as a no-show and cancel it. The locker may be made available for future reservations only if its occupancy is confirmed as empty and its operational status permits assignment. If it is occupied or its occupancy is unknown, it must remain unavailable in accordance with BR-10 and BR-28.

The interaction between the 30-minute no-show window and a reservation whose total duration is shorter than 30 minutes remains an open decision; see Section 12.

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

The confirmation mechanism may be hardware-based, operator-confirmed, or simulated in the initial prototype, but the final method has not been selected. A user request to release a locker, by itself, is not proof that the locker is empty.

### BR-29 — Reservation Cancellation Policy

A student may request cancellation only for a reservation that belongs to that student. The system must accept or reject the request according to the university-approved cancellation policy. Until the policy is defined, Mission 00 does not specify cancellation time limits, eligibility windows, or consequences. Cancellation must not override BR-10 or BR-28: an occupied or not-confirmed-empty locker must not be reassigned solely because its reservation was cancelled.

## 9. Reservation State Machine

The following state model describes the business lifecycle. It is a Mission 00 model, not an implementation prescription. State changes must preserve the invariants in Section 10.

| Current State | Trigger / Condition | Next State | Required Business Outcome |
| :--- | :--- | :--- | :--- |
| `CONFIRMED` | First successful NFC unlock occurs within the permitted reservation period. | `ACTIVE` | Record the successful access event and allow access under the reservation rules. |
| `CONFIRMED` | No successful NFC unlock occurs within 30 minutes after `startAt`. | `NO_SHOW` | Record the no-show and cancel the reservation. Reassignment remains subject to confirmed-empty and operational-eligibility checks. |
| `CONFIRMED` | Student cancellation request is accepted under the approved cancellation policy. | `CANCELLED` | Record cancellation; do not reassign an occupied or not-confirmed-empty locker. |
| `ACTIVE` | Locker is confirmed empty and released before `endAt`. | `COMPLETED` | Record early release and make the locker eligible for future reservations if operationally eligible. |
| `ACTIVE` | Scheduled `endAt` is reached before confirmed release. | `EXPIRED` | Expire the reservation but keep an occupied or unknown-state locker unavailable. |
| `EXPIRED` | Locker is later confirmed empty and released. | `COMPLETED` | Record actual release and late-return duration; make the locker eligible if operationally eligible. |

`NO_SHOW`, `CANCELLED`, and `COMPLETED` are terminal reservation states in this initial model. An `EXPIRED` reservation may be completed only when the related locker is confirmed empty and released. The scheduled end time and actual release time remain separate regardless of state.

**Open lifecycle edge case:** If the scheduled reservation duration is shorter than the 30-minute no-show window, the system must not infer the final state transition rule until the policy is confirmed. This is tracked in `../requirements.md` Section 14 and Section 12 of this document.

## 10. System Invariants

These invariants must always hold. They are also summarized in `../requirements.md` Section 11.

| ID | Invariant |
| :--- | :--- |
| INV-01 | A locker must not have conflicting confirmed reservation assignments for overlapping time intervals. |
| INV-02 | Every confirmed reservation must reference exactly one locker selected by the system. |
| INV-03 | A locker whose operational status is inactive or under maintenance must not be assigned to a new reservation. |
| INV-04 | A locker known to be occupied must not be reassigned, even after its reservation expires or is cancelled. |
| INV-05 | A locker must not be considered available for reassignment until its empty state and release are confirmed; unknown occupancy is insufficient. |
| INV-06 | A student may access only their own assigned locker and only when the applicable identity, reservation, and access conditions authorize it. |
| INV-07 | Scheduled reservation end time and actual locker-release time must be represented separately. |
| INV-08 | No-show processing must be based on the absence of a successful NFC unlock within 30 minutes and must not override occupied-locker protection. |
| INV-09 | Required access, reservation-lifecycle, no-show, release, and administrative events must be recorded for audit. |

## 11. Error Codes

The following error identifiers are proposed business/API contract codes for Mission 00. Their HTTP status mapping is defined in `openapi.yaml`. They do not imply that the API or error handling has already been implemented.

| Error Code | Meaning | Typical Condition |
| :--- | :--- | :--- |
| `INVALID_RESERVATION_INTERVAL` | The requested start/end interval is invalid. | End time is not after start time or required interval fields are invalid. |
| `RESERVATION_DURATION_OUT_OF_POLICY` | The requested duration violates configured duration limits. | Requested duration is below the minimum or above the maximum policy limit. |
| `NO_LOCKER_AVAILABLE` | No eligible locker is available for the requested interval. | Capacity is exhausted or all lockers are operationally/physically ineligible. |
| `RESERVATION_CONFLICT` | The request conflicts with an existing assignment. | Another request has already confirmed the last eligible locker. |
| `LOCKER_UNAVAILABLE` | The locker cannot be assigned or accessed in the requested context. | Locker is inactive, under maintenance, occupied, or otherwise ineligible. |
| `ACCESS_DENIED` | The access request is not authorized. | Invalid identity, ownership mismatch, expired permission, or role restriction. |
| `RESERVATION_NOT_CANCELLABLE` | The reservation cannot be cancelled under the applicable policy. | Cancellation policy rejects the request. |
| `LOCKER_NOT_CONFIRMED_EMPTY` | The locker cannot be released for reassignment. | Empty state is unknown or not confirmed. |
| `FORBIDDEN` | The authenticated actor lacks permission for the operation. | Student attempts an administrative operation. |
| `NOT_FOUND` | The requested resource does not exist or is not visible to the actor. | Unknown or inaccessible reservation, locker, or location identifier. |

## 12. Open Business Rules and Deferred Decisions

The following decisions remain unresolved and must be explicitly addressed in a later revision:

- Minimum and maximum reservation duration.
- Whether one student may hold multiple active or overlapping reservations.
- Detailed cancellation conditions and time windows.
- Reservation-extension policy; extension is not part of the defined initial workflow.
- Interaction between a reservation shorter than 30 minutes and the 30-minute no-show window.
- Any future non-financial restrictions for repeated no-shows or late returns.
- Lost, damaged, or replaced NFC-card procedures.
- University identity-provider integration and authentication protocol.
- NFC reader and locker-control hardware details.
- Trusted method for confirming actual empty state and release.
- Enforcement details for retrieval-only access after scheduled expiration.
- Exact audit-event retention period and privacy requirements.
- Exact interval boundary convention for adjacent reservations.

The following are resolved for the initial version and are not open business rules: 30-minute no-show threshold; no QR fallback; free usage; automatic locker assignment; and count-only availability before assignment.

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

Conceptual relationships:

- One `Location` contains zero or many `Locker` records; each `Locker` belongs to one `Location`.
- One `Student` may have zero or many `Reservation` records; each reservation belongs to one student.
- One `Locker` may be referenced by many reservations over time, but the business rules prohibit conflicting assignments and prohibit reassignment while occupied or not confirmed empty.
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

**AI Assistance:** AI assistance was used to structure and cross-check the rules. Project-owner decisions are recorded as resolved where stated; remaining policy and hardware decisions are explicitly open.

**Human Review Status:** Pending project-owner approval.  
**Reviewer:** Project Owner  
**Review Date:** Pending

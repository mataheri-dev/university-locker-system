# University Locker Reservation and Smart Locker Management System

**Document:** Software Requirements Specification (SRS)  
**Project:** University Locker Reservation and Smart Locker Management System  
**Version:** 0.4<br>
**Status:** Mission 01 design review<br>
**Last Updated:** 2026-12-30

---

## 1. Purpose

This document defines the problem, scope, stakeholders, terminology, functional requirements, non-functional requirements, business-rule summary, system invariants, constraints, assumptions, and unresolved decisions for the University Locker Reservation and Smart Locker Management System.

It is the primary requirements source for the Mission 00 baseline and Mission 01 design. The acceptance criteria, detailed business rules, OpenAPI contract, quality attribute scenarios, AI-assisted review, and traceability matrix must remain consistent with the requirement identifiers and decisions recorded here.

## 2. Problem Statement

University students may need a secure place to store personal belongings while attending classes, using university facilities, or participating in campus activities. When locker allocation and usage are handled manually or without a centralized reservation process, students may have difficulty understanding capacity, obtaining a locker for a required period, and accessing it reliably. The university may also have difficulty preventing conflicting assignments, monitoring locker condition, and identifying lockers that remain occupied after a reservation ends.

The proposed system provides a centralized platform for students to view locker locations, check the **number of lockers available** for a selected time interval, and request a reservation. The system selects and assigns a locker automatically; students do not choose locker numbers. Access to an assigned locker uses the student's registered university NFC card as the primary mechanism.

The system also supports authorized university personnel in managing locations and lockers, recording access and return events, and reviewing reservation and usage information. Reservation expiration and physical locker release are treated as separate events so that a locker containing belongings is not assigned to another student prematurely.

## 3. Project Goals

The system is intended to:

- Provide a centralized locker reservation and management service for the university.
- Support multiple university locker locations and year-round reservations, subject to university operating policies and actual capacity.
- Show students the count of available lockers for a selected location and time interval without exposing individual locker numbers before assignment.
- Let students select a reservation duration within policy limits.
- Automatically assign lockers and prevent conflicting or duplicate assignments, including under concurrent requests.
- Use registered university NFC student cards as the primary locker-access mechanism.
- Protect students' belongings by preventing reassignment of lockers that have not been confirmed empty.
- Record reservation, access, no-show, and locker-release events for later review.
- Provide authorized personnel with locker, location, reservation, and usage-management capabilities.

## 4. Scope

### 4.1 In Scope for the Initial Version

- Student access to the reservation platform.
- Display of active university locker locations.
- Display of the number of lockers available for a selected location and reservation time interval.
- Reservation requests in which the student chooses the requested duration.
- Automatic locker assignment by the system after successful validation.
- Display of the assigned locker number after confirmation.
- Viewing a student's own current and previous reservations.
- Owner cancellation before the scheduled start, early return after use, and service cancellation with a recorded cause.
- NFC-based access to the assigned locker.
- Authorization of access based on identity, reservation ownership, reservation status, and locker conditions.
- Recording successful and unsuccessful access attempts.
- Administrative management of locker locations, lockers, and locker operational status.
- Identification of reservation expiration and no-show events.
- Recording of early and late locker release, including separate reservation-end and actual-release timestamps.
- Administrative access to permitted reservation and usage information.
- Software simulation of physical locker interactions where real hardware is not available during development or testing.

### 4.2 Out of Scope for the Initial Version

- Charging students for locker usage.
- Online payment processing or automatic collection of financial penalties.
- A waiting-list mechanism for unavailable lockers.
- Student selection of a specific locker number.
- QR-based locker access as an alternative or fallback to NFC.
- A native Android or iOS application.
- Predictive analytics or AI-based locker allocation.
- A commitment to a specific physical lock, sensor, or NFC-reader model before the hardware requirements are confirmed.

### 4.3 Initial Service Policy

Locker usage is free in the initial version. Reservations are supported throughout the calendar year, including academic breaks, subject to university operating policies and locker availability. A reservation is not considered physically released merely because its scheduled end time has passed.

## 5. Stakeholders and User Roles

| Stakeholder / Role | Responsibilities and Interests |
| :--- | :--- |
| Student | Views locations and availability, creates and manages their own reservations, and accesses their assigned locker using a registered NFC student card. |
| University Administrator | Manages university-level configuration, user roles, locations, lockers, reservation information, and policies within assigned permissions. |
| Locker Operator | Performs authorized operational tasks related to lockers, status updates, physical inspection, and locker incidents within assigned permissions. |
| University IT Department | Supports the university identity integration, software operation, infrastructure, and technical integration with locker-access equipment. |
| University Management | Oversees service operation, resource use, policy compliance, and administrative reporting. |

The role name **Locker Operator** is used consistently throughout the Mission 00 documents. It refers to authorized operational personnel and does not imply unrestricted system-administrator privileges.

## 6. System Context and External Interfaces

### 6.1 University Student Identity

The system must associate student reservations and access permissions with a valid university identity. The identity provider, authentication protocol, and integration details have not yet been selected and remain open decisions.

### 6.2 NFC Student Card

The registered university NFC student card is the primary access mechanism. Before granting access, the system must validate the presented credential through the approved access process and verify that the student has either a valid reservation for the assigned locker or an explicitly permitted post-expiration retrieval entitlement for that locker.

The exact NFC reader, credential representation, and secure communication method remain subject to hardware and security design. Raw NFC credentials or sensitive card data must not be written to ordinary application or audit logs.

### 6.3 Smart Locker Hardware

The software must be able to request or coordinate locker access and receive the result needed to record an access event. During the initial software prototype, physical locker actions may be simulated. The prototype accepts operator inspection or trusted simulation. Production hardware and the final method of proving release are open.

### 6.4 Administrative Interface

University Administrators and Locker Operators use authorized administrative functions to manage locations, lockers, operational status, and permitted reservation and usage information. Their permissions must be role-based and must not be interchangeable by default.

## 7. Glossary

| Term | Definition |
| :--- | :--- |
| Locker | A physical storage compartment managed by the system. |
| Location | A university building, area, or designated place containing one or more lockers. |
| Reservation | A time-bounded record that links a student to a locker assigned by the system. |
| Reservation Interval | The scheduled start and end times requested for a reservation. |
| Availability Count | The number of lockers eligible for a requested location and time interval; it does not expose locker numbers before assignment. |
| Automatic Assignment | Selection of an eligible locker by the system; the student does not choose the locker number. |
| Operational Status | Whether a locker can be considered for new assignments, such as active, inactive, or under maintenance. |
| Occupancy Status | Whether a locker is empty, occupied, or its physical state is unknown. This is distinct from operational status. |
| NFC | Near Field Communication; the contactless technology used by the registered university student card. |
| No-show | No verified first unlock within 30 minutes of usable service, once outstanding device evidence is resolved. |
| Usable time | Elapsed time since start excluding the union of verified service interruptions during the reservation. |
| Assignment | The current locker allocated to a reservation. Replaced allocations are retained as history only. |
| Reservation Expiration | The point at which the scheduled reservation end time is reached. Expiration does not prove that the locker is empty. |
| Actual Locker Release | The confirmed event that the locker has been emptied and released for future use. |
| Early Return | Actual locker release before the scheduled reservation end time. |
| Late Return | Actual locker release after the scheduled reservation end time. |
| Locker Operator | An authorized user responsible for designated locker-related operational tasks. |
| Audit Event | A record of an important reservation, access, administrative, no-show, or release event. |

## 8. Functional Requirements

The word **shall** indicates a required system capability within the defined scope.

| ID | Requirement |
| :--- | :--- |
| FR-01 | The system shall allow a student with a valid university identity to access the reservation platform through the configured authentication process. |
| FR-02 | The system shall display active university locker locations available to students. |
| FR-03 | The system shall display the number of lockers available for a selected location and requested time interval. It shall not expose individual available locker numbers for student selection before a reservation is confirmed. |
| FR-04 | The system shall accept multiples of 30 minutes from 60 through 1,440 minutes (24 hours), subject to the active bounds. Incomplete or invalid configuration shall block new reservations with RESERVATION_POLICY_UNAVAILABLE. |
| FR-05 | The system shall automatically assign an eligible locker to a valid reservation request and return the assigned locker information after confirmation. |
| FR-06 | The system shall reject creation requests containing a student-selected locker identifier or number. |
| FR-07 | The system shall prevent conflicting or overlapping confirmed assignments for the same locker, including concurrent requests and replacement attempts. It shall prevent overlapping bookings per student and duplicate effects on retries. |
| FR-08 | The system shall allow an authenticated student to view only their own current and previous reservations. |
| FR-09 | The system shall allow a student to request cancellation of their own reservation before its start. The system shall reject voluntary cancellation from the start onward and shall not extend reservations directly. |
| FR-10 | The system shall validate locker-access requests presented through a registered NFC student card. |
| FR-11 | The system shall grant locker access only when identity, reservation ownership, reservation status, permitted access conditions, and locker conditions authorize the requested access. After reservation expiration, access to a locker that remains occupied shall be limited to retrieval of belongings and shall not extend the reservation. |
| FR-12 | The system shall record successful and unsuccessful locker-access attempts with the information required for audit and review, without storing raw sensitive NFC credentials in ordinary logs. |
| FR-13 | The system shall allow authorized personnel to create, update, and deactivate locker records, subject to occupancy, reservation, and operational constraints. |
| FR-14 | The system shall allow authorized personnel to create and update university locker-location records. |
| FR-15 | The system shall allow authorized personnel to update a locker's operational status, including marking it inactive or under maintenance, and shall prevent ineligible lockers from being assigned to new reservations. |
| FR-16 | The system shall detect expiry and record a single no-show cancellation only after the 30-minute usable allowance has elapsed without a verified unlock or outstanding technical exception. |
| FR-17 | The system shall record the scheduled reservation end time and actual locker-release time separately, confirm actual release before making a locker available again, classify early, on-time and late returns, and record technical delay independently of student responsibility. |
| FR-18 | The system shall provide authorized personnel with reservation and usage information permitted by their assigned roles. |
| FR-19 | The system shall support year-round reservations, including academic breaks, for intervals allowed by the selected location. Start times shall be between now and seven days ahead, inclusive. |
| FR-20 | The system shall allow a University Administrator to read and adjust the bounds within 60–1,440 minutes in 30-minute steps for subsequent bookings and preserve the policy version used to confirm each reservation. |
| FR-21 | The system shall correlate an access decision with the trusted physical unlock result, track service interruptions and preserve remaining first-use time without extending the booking. |
| FR-22 | The system shall recheck handover, assign and communicate a safe replacement at the same location for the entire remaining interval, or cancel unavailable service without student fault. |
| FR-23 | The system shall allow authorized staff to retrieve scoped event details separately from usage aggregates and record sensitive reads. |
| FR-24 | The system shall invalidate reported lost, damaged or replaced cards after identity verification, bind verified replacement credentials and support audited, supervised recovery. |

**BC-01 — Free service.** No booking, use or return requires payment. No automatic financial penalties apply (BR-02, BR-19, BR-40).

## 9. Non-Functional Requirements

| ID | Category | Requirement |
| :--- | :--- | :--- |
| NFR-01 | Reliability | The system shall preserve reservation consistency and prevent duplicate or conflicting locker assignments, including during concurrent reservation requests. |
| NFR-02 | Security | The system shall protect authenticated functions, student information, reservation data, and locker-access operations from unauthorized access. |
| NFR-03 | Authorization | The system shall enforce role-based permissions and ensure that students can view and manage only their own reservations and access only their assigned lockers. |
| NFR-04 | Data Integrity | The system shall preserve consistent relationships among students, reservations, lockers, access events, and release events. Scheduled reservation end time and actual locker-release time shall remain distinct. |
| NFR-05 | Performance | Availability searches and reservation operations shall respond within agreed performance targets under the expected university workload. Numeric response-time and workload targets remain TBD. |
| NFR-06 | Availability | The service should remain available during defined university operating periods and recover without violating reservation or locker-occupancy consistency. The numeric availability and recovery targets remain TBD. |
| NFR-07 | Maintainability | The system should be structured so that changes to one capability can be made without unnecessary impact on unrelated capabilities. |
| NFR-08 | Usability | Students should be able to find locations, understand availability counts, request reservations, and identify their assigned locker through a clear workflow. |
| NFR-09 | Auditability | Important reservation, access, no-show, release, and administrative events shall be recorded with sufficient information for authorized review. |
| NFR-10 | Scalability | The system should support growth in students, lockers, locations, and simultaneous reservation requests while preserving the reliability and performance requirements. Numeric capacity targets remain TBD. |
| NFR-11 | Observability | Authorized staff shall be able to correlate a grant with its device outcome, interruption and recovery using scoped, redacted diagnostic events. Operational metrics shall distinguish failures, timeouts, denials and successful outcomes without credentials. |
| NFR-12 | Testability | The design shall support repeatable lifecycle checks with controlled time, identity and device inputs, including late and repeated signals, without live university services or physical locks. |

### 9.1 Architecturally significant requirements

These drivers determine the boundaries in the [architecture](architecture.md). The [quality priorities](quality-attributes.md) explain how the design resolves conflicts. The [matrix](traceability-matrix.md) maps each requirement to its design records.

| Driver | Requirement examples | Architectural consequence |
| --- | --- | --- |
| Safe confirmation | FR-03, FR-05, FR-07, NFR-01 | Counts are informational. Confirm the student commitment and locker assignment in one protected operation. |
| Physical custody | FR-15, FR-17, FR-22, NFR-04 | Check occupancy and release independently of the scheduled interval, including during replacement. |
| Evidence and authority | FR-10, FR-11, FR-21, FR-24, NFR-03 | Separate the logged-in user, card owner and device. A grant cannot prove physical use. |
| Cross-site growth | FR-02, FR-19, NFR-05, NFR-10 | Measure site contention independently of student population. Keep cache freshness out of eligibility decisions. |
| Controlled change | FR-04, FR-20, NFR-07 | Isolate policy changes and retain the version used for prior bookings. |
| Diagnosable recovery | FR-12, FR-16, FR-23, NFR-09, NFR-11, NFR-12 | Keep attributable evidence and reproduce event ordering without exposing credentials. |

## 10. Core Business-Rule Summary

Detailed normative rules are maintained in `specifications/business-rules.md`. The identifiers below refer to that document and must not be renumbered independently.

| Rule ID | Summary |
| :--- | :--- |
| BR-01–BR-02 | Reservations are year-round subject to university policy; initial usage is free. |
| BR-03–BR-05 | Students choose a permitted duration; the system defines the reservation interval and assigns the locker automatically. |
| BR-06–BR-07 | Conflicting assignments are prevented, including under concurrent requests. |
| BR-08–BR-11 | Availability is shown as a count; the assigned locker is confirmed to the student; occupied lockers remain protected; early release is handled explicitly. |
| BR-12–BR-16 | NFC-based access, reservation ownership, restricted post-expiry retrieval, and unauthorized-access prevention are enforced. |
| BR-17–BR-23 | Expiration, separate release timestamps, early/late returns, 30-minute no-show handling, and event recording are defined. |
| BR-24–BR-25 | Administrative operations and role-based permissions are restricted. |
| BR-26–BR-28 | Only operationally eligible and confirmed-empty lockers can be assigned; access attempts are recorded. |
| BR-29 | Students can cancel their own future reservations before the start. |
| BR-30–BR-34 | Safe handover, service cancellation, unlock evidence, incident response and usable time. |
| BR-35–BR-40 | Student overlap, booking horizon, card recovery, retry safety, audit scope and delay attribution. |

## 11. System Invariants Summary

The detailed invariant catalogue is in `specifications/business-rules.md`. The following conditions must remain true throughout system operation:

- **INV-01:** A locker must not have conflicting confirmed reservation assignments for overlapping time intervals.
- **INV-02:** Every confirmed reservation must reference exactly one locker assigned by the system.
- **INV-03:** A locker must not be assigned when its operational status is not eligible for new reservations.
- **INV-04:** A locker known to be occupied must not be reassigned, even if its reservation has expired.
- **INV-05:** A locker must not be declared available for reassignment until its empty state and release have been confirmed; an unknown occupancy state is not sufficient.
- **INV-06:** Students may access only their own assigned locker and only under permitted reservation conditions.
- **INV-07:** Scheduled reservation end time and actual locker-release time must be stored separately.
- **INV-08:** A no-show is based on the absence of a successful NFC unlock within the defined 30 minutes of usable time, excluding verified interruptions. No-show processing must not override occupied-locker protection.
- **INV-09:** Required access, reservation-lifecycle, release, and administrative events must be recorded for audit.

## 12. Constraints

- The system is intended for use within a university environment.
- Locker usage is free in the initial version; payment processing and automatic financial penalties are excluded.
- Locker numbers are assigned automatically by the system.
- Registered university NFC student cards are the primary access mechanism; QR access is excluded from the initial version.
- The service must support multiple university locations and year-round operation subject to university operating policies.
- The project must follow the technologies, standards, and engineering practices required by the Advanced Software Engineering Lab. The course landing page identifies FastAPI, PostgreSQL, Redis, RabbitMQ, and Kubernetes as the lab technology stack; the use and introduction of individual components must follow the corresponding course missions rather than being represented as implemented in Mission 00.
- Mission 01 describes the initial architecture. Infrastructure, implementation and test execution remain planned.

## 13. Assumptions

The following assumptions are used for Mission 00 and must be validated during subsequent design and development:

- Students have a university identity that can be verified by an approved identity service.
- Each locker has a unique system identifier and belongs to one university location.
- The system can obtain or maintain the operational status of each locker.
- The system will have a trusted way to determine whether a locker is empty before it is reassigned; the production method remains open.
- NFC access can be connected to the software through a reader or a simulated interface during development.
- A confirmed reservation is associated with one automatically assigned locker.
- The initial prototype may simulate physical locker operations before real hardware integration is available.

## 14. Policy decisions and remaining dependencies

The project team selected automatic replacement, physical unlock confirmation with incident handling, duration limits under FR-04 and FR-20, a seven-day booking horizon, seven lifecycle states with a paused allowance, and scenario-level tracing. Sections 2–9 of [Business Rules](specifications/business-rules.md) provide the detailed behavior.

The following review proposals are included for validation in this revision. Final document approval is pending.

- Use half-open intervals. Prevent overlapping bookings for the same student across all locations. An earlier confirmed return frees the unused interval subject to occupancy checks.
- Allow voluntary cancellation before start only. No direct extension or automatic suspension for repeated late returns or missed reservations.
- Verify a lost or replaced card through the university identity process. Require authorized inspection when occupancy is uncertain and supervised retrieval after expiry. Only trusted operator confirmation or controlled simulation is assumed for prototype release.
- Availability requires a permitted location, eligible locker, confirmed emptiness and a conflict-free interval. A count is informational. Check the actual handover again at the start and before first access.

### Open dependencies

1. University identity provider, card verification protocol, device trust and clock accuracy, reader and lock hardware, and production evidence of physical release.
2. Exact campus hours, holiday schedules, maintenance procedures, staff scopes, and escalation of prolonged uncertainty or delayed device reports.
3. Approved workload and capacity, latency, operating-window availability, recovery and data loss limits, usability study targets and event retention. See [quality measures](specifications/quality-attribute-scenarios.md).
4. Notification channel, deployment environment and detailed enforcement of retrieval-only access. Implementations must preserve the outcome even if hardware is simulated.

## 15. Related Documents

| Document | Relationship |
| :--- | :--- |
| `acceptance-criteria.md` | Defines Gherkin scenarios for FR-01 through FR-24. |
| `traceability-matrix.md` | Maps requirements to business rules, acceptance criteria, API operations, quality scenarios, and future implementation/testing references. |
| `specifications/business-rules.md` | Defines the detailed BR catalogue, reservation state machine, invariants, error codes, and domain model. |
| `specifications/openapi.yaml` | Defines the planned OpenAPI 3.1 API contract. |
| `specifications/quality-attribute-scenarios.md` | Defines eleven six-part scenarios for NFR-01 through NFR-12. |
| `specifications/ai-spec-review.md` | Records the AI-assisted review exercise and human-evaluation worksheet. |
| `../research/research-question.md` | Defines the proposed engineering research question and evaluation plan. |

## 16. Document History and Review

| Version | Date | Changes | Status |
| :--- | :--- | :--- | :--- |
| 0.1 | 2026-12-24 | Initial SRS draft. | Superseded draft |
| 0.2 | 2026-12-28 | Corrected scope and glossary; aligned BR identifiers, invariants, roles, no-show and QR decisions; clarified count-only availability and locker occupancy/release semantics. | Mission 00 Draft |
| 0.3 | 2026-12-28 | Added FR-19 through FR-24 and BC-01, defined timing and handover rules, and separated policy revisions from open integration decisions. | Pending final review |
| 0.4 | 2026-12-30 | Identified architectural drivers and added observability and testability without changing the functional baseline. | Pending team review |

**AI Assistance:** AI assistance was used to draft and cross-check this document. Decisions recorded as resolved are based on the project team's stated requirements; unresolved items remain explicitly listed.

**Human Review Status:** Pending project-owner approval.  
**Reviewer:** Project Owner  
**Review Date:** Pending

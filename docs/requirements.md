# University Locker Reservation and Smart Locker Management System

**Document:** Software Requirements Specification (SRS)  
**Project:** University Locker Reservation and Smart Locker Management System  
**Version:** 0.2  
**Status:** Mission 00 Draft — Prepared for Project Owner Review  
**Last Updated:** 2026-12-28

---

## 1. Purpose

This document defines the problem, scope, stakeholders, terminology, functional requirements, non-functional requirements, business-rule summary, system invariants, constraints, assumptions, and unresolved decisions for the University Locker Reservation and Smart Locker Management System.

It is the primary requirements source for the Mission 00 specification artifacts. The acceptance criteria, detailed business rules, OpenAPI contract, quality attribute scenarios, AI-assisted review, and traceability matrix must remain consistent with the requirement identifiers and decisions recorded here.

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
- Reservation cancellation subject to a university-defined policy.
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

The software must be able to request or coordinate locker access and receive the result needed to record an access event. During the initial software prototype, physical locker actions may be simulated. The final hardware integration method and the method for confirming that a locker is empty are unresolved.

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
| No-show | A confirmed reservation for which no successful NFC unlock of the assigned locker occurs within 30 minutes after the scheduled start time. |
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
| FR-04 | The system shall allow a student to request a reservation by selecting a duration that complies with the configured minimum and maximum reservation limits. |
| FR-05 | The system shall automatically assign an eligible locker to a valid reservation request and return the assigned locker information after confirmation. |
| FR-06 | The system shall not accept a student-selected locker number as the means of choosing the assigned locker. |
| FR-07 | The system shall prevent conflicting or overlapping confirmed assignments for the same locker, including when reservation requests are processed concurrently. |
| FR-08 | The system shall allow an authenticated student to view only their own current and previous reservations. |
| FR-09 | The system shall allow a student to request cancellation of their own reservation and shall apply the university-defined cancellation policy. |
| FR-10 | The system shall validate locker-access requests presented through a registered NFC student card. |
| FR-11 | The system shall grant locker access only when identity, reservation ownership, reservation status, permitted access conditions, and locker conditions authorize the requested access. After reservation expiration, access to a locker that remains occupied shall be limited to retrieval of belongings and shall not extend the reservation. |
| FR-12 | The system shall record successful and unsuccessful locker-access attempts with the information required for audit and review, without storing raw sensitive NFC credentials in ordinary logs. |
| FR-13 | The system shall allow authorized personnel to create, update, and deactivate locker records, subject to occupancy, reservation, and operational constraints. |
| FR-14 | The system shall allow authorized personnel to create and update university locker-location records. |
| FR-15 | The system shall allow authorized personnel to update a locker's operational status, including marking it inactive or under maintenance, and shall prevent ineligible lockers from being assigned to new reservations. |
| FR-16 | The system shall identify reservation expiration and no-show conditions. A reservation shall be classified as a no-show when no successful NFC unlock of the assigned locker occurs within 30 minutes after its scheduled start time, subject to the unresolved short-duration edge case recorded in Section 14. |
| FR-17 | The system shall record the scheduled reservation end time and actual locker-release time separately, confirm actual release before making a locker available again, and calculate early or late return information. |
| FR-18 | The system shall provide authorized personnel with reservation and usage information permitted by their assigned roles. |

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
| BR-29 | Cancellation requests are governed by a university-defined policy whose detailed conditions remain open. |

## 11. System Invariants Summary

The detailed invariant catalogue is in `specifications/business-rules.md`. The following conditions must remain true throughout system operation:

- **INV-01:** A locker must not have conflicting confirmed reservation assignments for overlapping time intervals.
- **INV-02:** Every confirmed reservation must reference exactly one locker assigned by the system.
- **INV-03:** A locker must not be assigned when its operational status is not eligible for new reservations.
- **INV-04:** A locker known to be occupied must not be reassigned, even if its reservation has expired.
- **INV-05:** A locker must not be declared available for reassignment until its empty state and release have been confirmed; an unknown occupancy state is not sufficient.
- **INV-06:** Students may access only their own assigned locker and only under permitted reservation conditions.
- **INV-07:** Scheduled reservation end time and actual locker-release time must be stored separately.
- **INV-08:** A no-show is based on the absence of a successful NFC unlock within the defined 30-minute period; no-show processing must not override occupied-locker protection.
- **INV-09:** Required access, reservation-lifecycle, release, and administrative events must be recorded for audit.

## 12. Constraints

- The system is intended for use within a university environment.
- Locker usage is free in the initial version; payment processing and automatic financial penalties are excluded.
- Locker numbers are assigned automatically by the system.
- Registered university NFC student cards are the primary access mechanism; QR access is excluded from the initial version.
- The service must support multiple university locations and year-round operation subject to university operating policies.
- The project must follow the technologies, standards, and engineering practices required by the Advanced Software Engineering Lab. The course landing page identifies FastAPI, PostgreSQL, Redis, RabbitMQ, and Kubernetes as the lab technology stack; the use and introduction of individual components must follow the corresponding course missions rather than being represented as implemented in Mission 00.
- Mission 00 is a specification milestone. Architecture, detailed implementation, infrastructure, and test execution are recorded as planned until completed in their respective missions.

## 13. Assumptions

The following assumptions are used for Mission 00 and must be validated during subsequent design and development:

- Students have a university identity that can be verified by an approved identity service.
- Each locker has a unique system identifier and belongs to one university location.
- The system can obtain or maintain the operational status of each locker.
- The system will have a trusted way to determine whether a locker is empty before it is reassigned; the technical method is not selected yet.
- NFC access can be connected to the software through a reader or a simulated interface during development.
- A confirmed reservation is associated with one automatically assigned locker.
- The initial prototype may simulate physical locker operations before real hardware integration is available.

## 14. Open Questions and Deferred Decisions

The following questions remain open. They must be resolved through university policy confirmation, hardware investigation, or later engineering missions; they must not be treated as approved rules yet.

1. What are the minimum and maximum permitted reservation durations?
2. Can one student hold more than one overlapping or active reservation at a time?
3. What are the exact cancellation conditions and time limits?
4. Is reservation extension permitted in any future version, and under what limits?
5. How should the no-show rule behave when the reservation duration is shorter than the 30-minute no-show window or the reservation end time occurs before that window closes?
6. What non-financial restrictions, if any, should apply to repeated no-shows or late returns? The initial version does not collect financial penalties.
7. What is the approved process for lost, damaged, or replaced NFC student cards?
8. Which university identity service and authentication protocol will be used?
9. Which NFC reader and locker-control hardware will be used?
10. What trusted technical or operational method will confirm that a locker is completely empty and physically released?
11. How will post-expiration access be constrained to retrieval of belongings in the selected hardware/prototype environment?
12. What are the expected numbers of students, lockers, locations, and simultaneous reservation requests?
13. What availability, response-time, recovery, data-loss, usability, and audit-retention targets should be adopted?
14. Which exact university operating-hour and holiday policies apply to physical locker access?
15. What reservation interval boundary convention should apply when one reservation ends at exactly the same timestamp another begins?

**Resolved decisions that are not open questions:** the no-show threshold is 30 minutes after reservation start; QR-based access is excluded from the initial version; locker usage is free; and students cannot manually select locker numbers.

## 15. Related Documents

| Document | Relationship |
| :--- | :--- |
| `acceptance-criteria.md` | Defines Gherkin scenarios for FR-01 through FR-18. |
| `traceability-matrix.md` | Maps requirements to business rules, acceptance criteria, API operations, quality scenarios, and future implementation/testing references. |
| `specifications/business-rules.md` | Defines the detailed BR catalogue, reservation state machine, invariants, error codes, and domain model. |
| `specifications/openapi.yaml` | Defines the planned OpenAPI 3.1 API contract. |
| `specifications/quality-attribute-scenarios.md` | Defines nine six-part QAS scenarios for NFR-01 through NFR-10. |
| `specifications/ai-spec-review.md` | Records the AI-assisted review exercise and human-evaluation worksheet. |
| `../research/research-question.md` | Defines the proposed engineering research question and evaluation plan. |

## 16. Document History and Review

| Version | Date | Changes | Status |
| :--- | :--- | :--- | :--- |
| 0.1 | 2026-12-24 | Initial SRS draft. | Superseded draft |
| 0.2 | 2026-12-28 | Corrected scope and glossary; aligned BR identifiers, invariants, roles, no-show and QR decisions; clarified count-only availability and locker occupancy/release semantics. | Mission 00 Draft |

**AI Assistance:** AI assistance was used to draft and cross-check this document. Decisions recorded as resolved are based on the project owner's stated requirements; unresolved items remain explicitly listed.

**Human Review Status:** Pending project-owner approval.  
**Reviewer:** Project Owner  
**Review Date:** Pending

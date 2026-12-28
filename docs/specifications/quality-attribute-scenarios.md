# Quality Attribute Scenarios

**Project:** University Locker Reservation and Smart Locker Management System  
**Document:** Quality Attribute Scenarios  
**Version:** 0.2  
**Status:** Mission 00 Draft — Prepared for Project Owner Review  
**Last Updated:** 2026-12-28

---

## 1. Purpose

This document translates the non-functional requirements in `../requirements.md` into structured quality attribute scenarios. Each scenario identifies the source, stimulus, environment, artifact, response, and response measure. The scenarios provide a basis for later architecture decisions, design choices, and verification activities.

A scenario with a target marked TBD is intentionally incomplete as a numeric acceptance threshold. The value must be agreed upon before it is used to claim that a quality target has been met.

## 2. Scope

The document contains nine scenarios covering the ten NFRs: reliability, security, authorization, data integrity, performance, availability, maintainability, usability, auditability, and scalability. Security and authorization share QAS-02 because they are closely related but remain separate requirements.

## 3. Scenario Structure

| Element | Description |
| :--- | :--- |
| Source | Person, external system, or component generating the stimulus. |
| Stimulus | Event or condition that triggers the scenario. |
| Environment | Operational conditions under which it occurs. |
| Artifact | System component, data, or resource affected. |
| Response | Expected system behavior. |
| Response Measure | Observable or measurable criteria used to evaluate the response. |

## 4. Quality Attribute Scenarios

### QAS-01: Reservation Reliability and Concurrency

**Related Requirement:** NFR-01 — Reliability  
**Related Business Rules:** BR-06, BR-07, BR-10, BR-26, BR-28

| Element | Description |
| :--- | :--- |
| Source | Two or more students submitting reservation requests. |
| Stimulus | Multiple students attempt to reserve the last eligible locker for overlapping time intervals at nearly the same time. |
| Environment | Normal system operation under concurrent reservation requests, including periods of elevated demand. |
| Artifact | Reservation records, locker-assignment records, and the reservation/assignment processing capability. |
| Response | The system confirms no more than one conflicting reservation for a locker. Requests that cannot be fulfilled are rejected, and occupied, unknown-occupancy, or operationally ineligible lockers are not assigned. |
| Response Measure | The number of duplicate or conflicting confirmed assignments is zero in the defined concurrency tests. Every confirmed reservation references exactly one system-assigned locker. Numeric workload and latency targets remain TBD. |

**Verification Method:** Concurrent reservation tests, repeatable race tests, and consistency checks. The concurrency-control mechanism is a later design decision.

### QAS-02: Authentication, Security, and Access Authorization

**Related Requirements:** NFR-02 — Security; NFR-03 — Authorization  
**Related Business Rules:** BR-12, BR-13, BR-14, BR-15, BR-16, BR-25, BR-27

| Element | Description |
| :--- | :--- |
| Source | Student, University Administrator, Locker Operator, or unauthorized actor. |
| Stimulus | An actor attempts to access a protected function, another student's reservation, or a locker without the required identity, role, ownership, or reservation permission. |
| Environment | Normal operation, including valid, invalid, expired, and unauthorized access attempts. |
| Artifact | Authentication context, role-permission checks, reservation records, and NFC locker-access process. |
| Response | The system authenticates the actor through the configured identity process, applies role-based permissions, verifies student reservation ownership, and denies unauthorized operations. NFC access decisions are recorded without exposing raw sensitive credential data in ordinary logs. |
| Response Measure | No unauthorized access is granted in the defined security and authorization tests. All tested decisions comply with the role and reservation-ownership rules. Sensitive raw NFC credentials are not present in ordinary access logs. |

**Verification Method:** Authentication tests, role-based authorization tests, reservation-ownership tests, NFC access tests, and audit-data inspection.

### QAS-03: Reservation, Access, and Release Data Integrity

**Related Requirement:** NFR-04 — Data Integrity  
**Related Business Rules:** BR-06, BR-07, BR-10, BR-18, BR-19, BR-20, BR-22, BR-23, BR-27, BR-28

| Element | Description |
| :--- | :--- |
| Source | Students, access devices, administrative actors, and reservation-lifecycle processes. |
| Stimulus | A reservation is created, cancelled, expired, completed, marked as no-show, or associated with an access or release event. |
| Environment | Normal operation, including concurrent requests, reservation-state transitions, delayed release, and recovery conditions. |
| Artifact | Reservation, locker assignment, access-event, release-event, and audit records. |
| Response | The system preserves the relationships among student, reservation, locker, and related events. Scheduled reservation end time remains distinct from actual confirmed release time. A locker is not treated as available until the empty state is confirmed. |
| Response Measure | No duplicate conflicting assignment, orphaned event, or inconsistent reservation/release relationship is produced in the defined tests. Scheduled end and actual release timestamps remain separately retrievable. |

**Verification Method:** Data-integrity tests, transaction-consistency tests, reservation-lifecycle tests, and release-state tests.

### QAS-04: Reservation and Availability Performance

**Related Requirement:** NFR-05 — Performance  
**Related Business Rules:** BR-07, BR-08

| Element | Description |
| :--- | :--- |
| Source | Student submitting an availability search or reservation request. |
| Stimulus | Student requests the availability count for a selected location and time interval or submits a reservation request. |
| Environment | Expected university workload, including periods of elevated concurrent request activity. |
| Artifact | Availability calculation, reservation processing, and relevant data access. |
| Response | The system returns the requested availability count or reservation outcome within the agreed response-time limits while preserving correctness. |
| Response Measure | Maximum and percentile response times for availability and reservation operations, along with the expected request rate and concurrency level, must meet agreed numeric targets. All numeric targets are TBD. |

**Verification Method:** Response-time measurement and load testing after targets and workload assumptions are approved.

### QAS-05: System Availability and Recovery

**Related Requirement:** NFR-06 — Availability  
**Related Business Rules:** No direct business-rule dependency; operational management is supported by BR-24 and BR-25.

| Element | Description |
| :--- | :--- |
| Source | Students and authorized university personnel. |
| Stimulus | Users attempt to access the reservation service during defined university operating periods, including after a service interruption. |
| Environment | Normal university operations, temporary service failure, and recovery. |
| Artifact | Application services, persistent reservation/locker data, and supporting infrastructure. |
| Response | The service remains available within the agreed operating window. After an interruption, it resumes operation without creating conflicting assignments or incorrectly releasing occupied lockers. |
| Response Measure | Availability percentage, Recovery Time Objective (RTO), Recovery Point Objective (RPO), and consistency after recovery must meet approved targets. Numeric targets are TBD. |

**Verification Method:** Availability monitoring, controlled recovery tests, and reservation/occupancy consistency checks after recovery.

### QAS-06: Maintainability and Change Isolation

**Related Requirement:** NFR-07 — Maintainability  
**Related Business Rules:** BR-24, BR-25

| Element | Description |
| :--- | :--- |
| Source | Developer or maintenance engineer. |
| Stimulus | A developer changes a feature or adds a capability, such as a new administrative operation or locker-management behavior. |
| Environment | During development and maintenance. |
| Artifact | Application components, interfaces, configuration, and automated tests. |
| Response | The change can be made in the relevant part of the system without unnecessary changes to unrelated parts. Existing behavior and business-rule constraints remain intact. |
| Response Measure | Relevant automated tests pass, regression tests remain successful, and code review/dependency analysis identifies the impact of the change. Additional quantitative maintainability metrics, if required, are TBD. |

**Verification Method:** Code review, structural/dependency analysis, and regression testing during later implementation missions.

### QAS-07: Student Reservation Usability

**Related Requirement:** NFR-08 — Usability  
**Related Business Rules:** BR-03, BR-08, BR-09

| Element | Description |
| :--- | :--- |
| Source | University student. |
| Stimulus | Student attempts to find a location, understand locker availability, choose a reservation duration, and submit a reservation request. |
| Environment | Normal student use through the reservation interface. |
| Artifact | Student-facing interface and reservation workflow. |
| Response | The system provides understandable steps, presents availability as a count for the selected interval, explains the reservation result, and displays the automatically assigned locker number after confirmation. |
| Response Measure | Representative students complete defined reservation tasks without assistance at an agreed task-completion rate and within an agreed time. Numeric usability targets are TBD. |

**Verification Method:** Task-based usability evaluation and observation of student workflows.

### QAS-08: Event Recording and Auditability

**Related Requirement:** NFR-09 — Auditability  
**Related Business Rules:** BR-18, BR-19, BR-20, BR-23, BR-24, BR-27, BR-28

| Element | Description |
| :--- | :--- |
| Source | Student, University Administrator, Locker Operator, access device, or system process. |
| Stimulus | A reservation, access decision, no-show, administrative change, or actual locker-release event occurs. |
| Environment | Normal operation and administrative review. |
| Artifact | Access-event, reservation-lifecycle, release-event, and administrative audit records. |
| Response | The system records the event type, timestamp, relevant reservation/locker, actor where applicable, result or reason, and trusted source where available. Sensitive raw NFC credential data is excluded. Authorized personnel can retrieve permitted records. |
| Response Measure | Every event type designated as auditable produces a record containing its required fields. Records are retrievable only by authorized roles. Retention period and exact field policy are TBD. |

**Verification Method:** Audit-event completeness tests, record retrieval/authorization tests, and sensitive-data inspection.

### QAS-09: System Scalability

**Related Requirement:** NFR-10 — Scalability  
**Related Business Rules:** BR-07, BR-08, BR-24, BR-26

| Element | Description |
| :--- | :--- |
| Source | Increasing numbers of students, lockers, university locations, and reservation requests. |
| Stimulus | System workload and resource inventory grow over time, including higher levels of simultaneous reservation requests. |
| Environment | System operation under growing workload and resource demand. |
| Artifact | Application capabilities, availability and reservation processing, data storage, and supporting infrastructure. |
| Response | The system continues to provide availability, reservation, and administrative functions while preserving reservation consistency, role authorization, and occupied-locker protection. |
| Response Measure | The system supports agreed target values for students, lockers, locations, and concurrent requests while meeting performance and reliability targets. Numeric capacity targets are TBD. |

**Verification Method:** Load testing, scalability testing, and performance monitoring after capacity assumptions are approved.

## 5. Pending Quality Targets

The following values have deliberately not been invented. They must be agreed upon based on university expectations, technical constraints, and course requirements before being used as acceptance thresholds.

| Quality Attribute | Target to Be Defined |
| :--- | :--- |
| Reliability | Workload assumptions and, if required, acceptable operational failure-rate targets. The correctness target of zero duplicate/conflicting assignments remains explicit. |
| Security and Authorization | Identity provider, authentication/session policy, credential-handling requirements, and security verification scope. |
| Data Integrity | Required consistency, transaction, backup, and recovery guarantees. |
| Performance | Maximum/percentile response times for availability and reservation operations, plus expected request rate. |
| Availability | Availability percentage and measurement window during university operating periods. |
| Recovery | RTO and RPO, if required by the university. |
| Maintainability | Additional maintainability metrics, if required. |
| Usability | Target task-completion rate, completion time, and evaluation sample/approach. |
| Auditability | Required audit fields, record retention period, and access policy. |
| Scalability | Expected student, locker, location, and concurrent-request volumes. |

## 6. Traceability to Non-Functional Requirements

| Requirement ID | Quality Attribute | Scenario ID |
| :--- | :--- | :--- |
| NFR-01 | Reliability | QAS-01 |
| NFR-02 | Security | QAS-02 |
| NFR-03 | Authorization | QAS-02 |
| NFR-04 | Data Integrity | QAS-03 |
| NFR-05 | Performance | QAS-04 |
| NFR-06 | Availability | QAS-05 |
| NFR-07 | Maintainability | QAS-06 |
| NFR-08 | Usability | QAS-07 |
| NFR-09 | Auditability | QAS-08 |
| NFR-10 | Scalability | QAS-09 |

## 7. Open Questions

- What response-time targets apply to availability searches and reservation operations?
- What availability percentage is expected during university operating periods?
- What are the expected numbers of students, lockers, locations, and simultaneous requests?
- What recovery time and acceptable data-loss limits are required?
- Which identity, authentication, and session-security requirements should be adopted?
- Which event details must be retained, and for how long?
- What usability evaluation targets and participant profile should be used?
- Are additional maintainability metrics required?

These open items align with `../requirements.md` Section 14. They do not change the resolved functional decisions such as the 30-minute no-show window or the exclusion of QR access.

## 8. Document History and Review

| Version | Date | Changes | Status |
| :--- | :--- | :--- | :--- |
| 0.1 | 2026-12-27 | Initial quality attribute scenarios. | Superseded draft |
| 0.2 | 2026-12-28 | Aligned BR references, separated occupancy from operational status, clarified release and audit behavior, and preserved unknown numeric targets as TBD. | Mission 00 Draft |

**AI Assistance:** AI assistance was used to draft and cross-check the quality attribute scenarios against the SRS and business rules.

**Human Review Status:** Pending project-owner approval.  
**Reviewer:** Project Owner  
**Review Date:** Pending

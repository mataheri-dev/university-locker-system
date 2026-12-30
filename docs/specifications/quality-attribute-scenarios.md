# Quality Attribute Scenarios

**Project:** University Locker Reservation and Smart Locker Management System  
**Document:** Quality Attribute Scenarios  
**Version:** 0.4<br>
**Status:** Mission 01 design review<br>
**Last Updated:** 2026-12-30

---

## 1. Purpose

This document translates the non-functional requirements in `../requirements.md` into structured quality attribute scenarios. Each scenario identifies the source, stimulus, environment, artifact, response, and response measure. The scenarios provide a basis for later architecture decisions, design choices, and verification activities.

A scenario with a target marked TBD is intentionally incomplete as a numeric acceptance threshold. The value must be agreed upon before it is used to claim that a quality target has been met.

## 2. Scope

The document contains eleven scenarios covering the twelve NFRs: reliability, security, authorization, data integrity, performance, availability, maintainability, usability, auditability, scalability, observability and testability. Security and authorization share QAS-02 because they are closely related but remain separate requirements.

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
**Related Business Rules:** BR-06, BR-07, BR-10, BR-26, BR-28, BR-30, BR-35, BR-38

| Element | Description |
| :--- | :--- |
| Source | Two or more students submitting reservation requests. |
| Stimulus | Multiple students attempt to reserve the last eligible locker for overlapping time intervals at nearly the same time. |
| Environment | Normal system operation under concurrent reservation requests, including periods of elevated demand. |
| Artifact | Reservation records, locker-assignment records, and the reservation/assignment processing capability. |
| Response | The system confirms no more than one conflicting reservation for a locker. Requests that cannot be fulfilled are rejected, and occupied, unknown-occupancy, or operationally ineligible lockers are not assigned. |
| Response Measure | For N independent valid requests and K equivalent available lockers in a healthy, fixed-capacity run, exactly min(N, K) succeed. Require zero conflicting assignments and one current locker per success. Include retries and competing replacements (AC-04-03, AC-04-06, AC-04-08, AC-13-03). |

**Verification Method:** Concurrent reservation tests, repeatable race tests, and consistency checks. See [ADR-004](../architecture/adr/ADR-004.md) for the selected mechanism.

### QAS-02: Authentication, Security, and Access Authorization

**Related Requirements:** NFR-02 — Security; NFR-03 — Authorization  
**Related Business Rules:** BR-12, BR-13, BR-14, BR-15, BR-16, BR-25, BR-27, BR-37, BR-39

| Element | Description |
| :--- | :--- |
| Source | Student, University Administrator, Locker Operator, or unauthorized actor. |
| Stimulus | An actor attempts to access a protected function, another student's reservation, or a locker without the required identity, role, ownership, or reservation permission. |
| Environment | Normal operation, including valid, invalid, expired, and unauthorized access attempts. |
| Artifact | Authentication context, role-permission checks, reservation records, and NFC locker-access process. |
| Response | The system authenticates the actor through the configured identity process, applies role-based permissions, verifies student reservation ownership, and denies unauthorized operations. NFC access decisions are recorded without exposing raw sensitive credential data in ordinary logs. |
| Response Measure | No unauthorized grant, cross-location read, revoked-card access or raw credential exposure in the role and device tests. Check AC-06-06, AC-07-03, AC-12-02 and AC-15-01. |

**Verification Method:** Authentication tests, role-based authorization tests, reservation-ownership tests, NFC access tests, and audit-data inspection.

### QAS-03: Reservation, Access, and Release Data Integrity

**Related Requirement:** NFR-04 — Data Integrity  
**Related Business Rules:** BR-06, BR-07, BR-10, BR-18, BR-19, BR-20, BR-22, BR-23, BR-27, BR-28, BR-32, BR-33, BR-34, BR-38, BR-40

| Element | Description |
| :--- | :--- |
| Source | Students, access devices, administrative actors, and reservation-lifecycle processes. |
| Stimulus | A reservation is created, cancelled, expired, completed, marked as no-show, or associated with an access or release event. |
| Environment | Normal operation, including concurrent requests, reservation-state transitions, delayed release, and recovery conditions. |
| Artifact | Reservation, locker assignment, access-event, release-event, and audit records. |
| Response | The system preserves the relationships among student, reservation, locker, and related events. Scheduled reservation end time remains distinct from actual confirmed release time. A locker is not treated as available until the empty state is confirmed. |
| Response Measure | Zero orphaned events, duplicate effects or unsafe releases. Replays preserve timestamps and assignments. A grant alone never activates a booking. Compare stored events with AC-07-04, AC-07-05, AC-10-07 and AC-11-06. |

**Verification Method:** Data-integrity tests, transaction-consistency tests, reservation-lifecycle tests, and release-state tests.

### QAS-04: Reservation and Availability Performance

**Related Requirement:** NFR-05 — Performance  
**Related Business Rules:** BR-07, BR-08, BR-35

| Element | Description |
| :--- | :--- |
| Source | Student submitting an availability search or reservation request. |
| Stimulus | Student requests the availability count for a selected location and time interval or submits a reservation request. |
| Environment | Expected university workload, including periods of elevated concurrent request activity. |
| Artifact | Availability calculation, reservation processing, and relevant data access. |
| Response | The system returns the requested availability count or reservation outcome within the agreed response-time limits while preserving correctness. |
| Response Measure | Measure median, p95, p99, maximum latency, throughput and technical error rate separately for search and creation. Separate valid conflict responses from technical failures. Workload and targets are TBD. |

**Verification Method:** Response-time measurement and load testing after targets and workload assumptions are approved.

### QAS-05: System Availability and Recovery

**Related Requirement:** NFR-06 — Availability  
**Related Business Rules:** BR-10, BR-28, BR-33, BR-38

| Element | Description |
| :--- | :--- |
| Source | Students and authorized university personnel. |
| Stimulus | Users attempt to access the reservation service during defined university operating periods, including after a service interruption. |
| Environment | Normal university operations, temporary service failure, and recovery. |
| Artifact | Application services, persistent reservation/locker data, and supporting infrastructure. |
| Response | The service remains available within the agreed operating window. After an interruption, it resumes operation without creating conflicting assignments or incorrectly releasing occupied lockers. |
| Response Measure | Record service availability during permitted windows, outage duration, recovery time and lost records against pre-incident data. No recovered state permits an unsafe reassignment. Availability, RTO and RPO thresholds remain TBD. |

**Verification Method:** Availability monitoring, controlled recovery tests, and reservation/occupancy consistency checks after recovery.

### QAS-06: Maintainability and Change Isolation

**Related Requirement:** NFR-07 — Maintainability  
**Related Business Rules:** BR-03, BR-24, BR-25

| Element | Description |
| :--- | :--- |
| Source | Developer or maintenance engineer. |
| Stimulus | A developer changes a feature or adds a capability, such as a new administrative operation or locker-management behavior. |
| Environment | During development and maintenance. |
| Artifact | Application components, interfaces, configuration, and automated tests. |
| Response | The change can be made in the relevant part of the system without unnecessary changes to unrelated parts. Existing behavior and business-rule constraints remain intact. |
| Response Measure | Changing duration bounds leaves previous bookings intact (AC-14-01). Review affected dependencies and run regression tests. Further quantitative metrics are TBD. |

**Verification Method:** Code review, structural/dependency analysis, and regression testing during later implementation missions.

### QAS-07: Student Reservation Usability

**Related Requirement:** NFR-08 — Usability  
**Related Business Rules:** BR-03, BR-08, BR-09, BR-30

| Element | Description |
| :--- | :--- |
| Source | University student. |
| Stimulus | Student attempts to find a location, understand locker availability, choose a reservation duration, and submit a reservation request. |
| Environment | Normal student use through the reservation interface. |
| Artifact | Student-facing interface and reservation workflow. |
| Response | The system provides understandable steps, presents availability as a count for the selected interval, explains the reservation result, and displays the automatically assigned locker number after confirmation. |
| Response Measure | Measure unaided completion rate and elapsed time for finding capacity, booking and identifying a replacement number (AC-13-01). Sample and target thresholds are TBD. |

**Verification Method:** Task-based usability evaluation and observation of student workflows.

### QAS-08: Event Recording and Auditability

**Related Requirement:** NFR-09 — Auditability  
**Related Business Rules:** BR-18, BR-19, BR-20, BR-23, BR-24, BR-27, BR-28, BR-32, BR-39, BR-40

| Element | Description |
| :--- | :--- |
| Source | Student, University Administrator, Locker Operator, access device, or system process. |
| Stimulus | A reservation, access decision, no-show, administrative change, or actual locker-release event occurs. |
| Environment | Normal operation and administrative review. |
| Artifact | Access-event, reservation-lifecycle, release-event, and administrative audit records. |
| Response | The system records the event type, timestamp, relevant reservation/locker, actor where applicable, result or reason, and trusted source where available. Sensitive raw NFC credential data is excluded. Authorized personnel can retrieve permitted records. |
| Response Measure | All required events in the test set include source, time, target, outcome and actor when known. Audit sensitive reads and policy changes (AC-12-04, AC-14-03). No raw NFC credentials. Retention period is TBD. |

**Verification Method:** Audit-event completeness tests, record retrieval/authorization tests, and sensitive-data inspection.

### QAS-09: System Scalability

**Related Requirement:** NFR-10 — Scalability  
**Related Business Rules:** BR-07, BR-08, BR-24, BR-26, BR-30

| Element | Description |
| :--- | :--- |
| Source | Increasing numbers of students, lockers, university locations, and reservation requests. |
| Stimulus | System workload and resource inventory grow over time, including higher levels of simultaneous reservation requests. |
| Environment | System operation under growing workload and resource demand. |
| Artifact | Application capabilities, availability and reservation processing, data storage, and supporting infrastructure. |
| Response | The system continues to provide availability, reservation, and administrative functions while preserving reservation consistency, role authorization, and occupied-locker protection. |
| Response Measure | Vary students, locations, lockers and concurrency in repeatable steps. Report the first observed degradation and verify correctness at each step. Approved volumes and latency limits are TBD. |

**Verification Method:** Load testing, scalability testing, and performance monitoring after capacity assumptions are approved.

### QAS-10: Diagnose an uncertain unlock

**Related Requirement:** NFR-11 — Observability<br>
**Related Business Rules:** BR-27, BR-32, BR-33, BR-38, BR-39

| Element | Description |
| :--- | :--- |
| Source | Trusted controller and an authorized Locker Operator. |
| Stimulus | A grant times out and a delayed result arrives twice. |
| Environment | An assigned site under investigation, with a second site outside the operator's scope. |
| Artifact | Device decision history, recovery events and outcome metrics. |
| Response | Correlate grant, assignment, occurrence and receipt times, timeout, resolution and replay. Distinguish attempts from business effects. Restrict detail by location. |
| Response Measure | Reconstruct the full sequence for AC-07-05 with one effective resolution, no cross-site disclosure and no credential payload. Distinguish timeout, denial, failure and success in the fixture set. |

**Verification Method:** Compare redacted diagnostics and metric changes against the known event script. Repeat with an out-of-scope principal and inspect the read audit (AC-12-04).

### QAS-11: Repeatable lifecycle tests

**Related Requirement:** NFR-12 — Testability<br>
**Related Business Rules:** BR-21, BR-28, BR-32, BR-33, BR-34, BR-38

| Element | Description |
| :--- | :--- |
| Source | Test engineer using a simulated controller and identity provider. |
| Stimulus | Replay a paused first-use window, a late result and a duplicate confirmation. |
| Environment | Isolated test data, controlled clock and no live hardware or identity dependency. |
| Artifact | Device and identity adapters, lifecycle processing and release records. |
| Response | Reset the fixture, inject the same sequence and compare resulting states, times, decisions and effects. |
| Response Measure | Each replay of AC-11-05 restores the 08:45 deadline. AC-11-06 preserves timely evidence. Duplicate release keeps one trusted timestamp. Normalized results match across runs. |

**Verification Method:** Replay from a clean fixture, normalizing generated IDs only. Move occurrence across the deadline as a negative control and check that a late first use cannot activate the booking.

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
| NFR-11 | Observability | QAS-10 |
| NFR-12 | Testability | QAS-11 |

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
| 0.3 | 2026-12-28 | Added pass conditions, measurement methods and review dependencies for the nine quality scenarios. | Pending final review |
| 0.4 | 2026-12-30 | Added diagnostic correlation and deterministic device replay scenarios. | Pending team review |

**AI Assistance:** AI assistance was used to draft and cross-check the quality attribute scenarios against the SRS and business rules.

**Human Review Status:** Pending project-owner approval.  
**Reviewer:** Project Owner  
**Review Date:** Pending

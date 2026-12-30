# Requirements Traceability Matrix

**Project:** University Locker Reservation and Smart Locker Management System  
**Document:** Requirements Traceability Matrix  
**Version:** 0.4<br>
**Status:** Mission 01 design review<br>
**Last Updated:** 2026-12-30

---

## 1. Purpose

This matrix establishes traceability between the system requirements and the Mission 00 specifications and Mission 01 architecture. It links each functional requirement to its detailed business rules, acceptance criteria, planned API operations, and design records, future implementation and test references. It also links non-functional requirements to quality attribute scenarios.

The matrix is a control document for detecting gaps and preventing inconsistent changes. A requirement must not be marked implemented or verified unless implementation evidence or test results exist.

## 2. Scope and Related Artifacts

This matrix covers:

- `requirements.md` — functional requirements (FR), non-functional requirements (NFR), and system invariants.
- `acceptance-criteria.md` — Gherkin acceptance features and scenarios.
- `specifications/business-rules.md` — detailed business rules (BR), reservation state machine, invariants, error codes, and conceptual domain model.
- `specifications/openapi.yaml` — OpenAPI 3.1 API contract.
- `specifications/quality-attribute-scenarios.md` — eleven quality attribute scenarios (QAS).
- `specifications/ai-spec-review.md` — AI-assisted specification review and human-evaluation worksheet.
- `../research/research-question.md` — proposed engineering research question and evaluation plan.
- [Architecture and decision index](architecture.md) and [C4 views](../diagrams/architecture.svg).
- [Quality priorities](quality-attributes.md) and [research notebook](../research/research-notebook.md).

## 3. Traceability Status Definitions

| Status | Meaning |
| :--- | :--- |
| Drafted | The relationship or specification is documented but has not been implemented. |
| Planned | Work is identified for a later mission and has not been completed. |
| Implemented | The related functionality exists in the project implementation. This status requires code evidence. |
| Verified | The requirement has passed its relevant tests. This status requires test evidence. |
| Needs Review | The item or relationship has a known unresolved ambiguity that affects its meaning or use. |

A drafted requirement or API contract is not evidence of an implemented feature. Mission 00 does not claim implementation or verification.

## 4. Functional Requirements Traceability

The [business rules](specifications/business-rules.md) define BR-01 through BR-40. Each AC tag identifies a single scenario in [acceptance criteria](acceptance-criteria.md). The first two digits also identify its user story. Design links point to selected ADRs. Implementation and execution still require evidence. BC-01 is a cross-cutting constraint.

| Requirement | Business rules | Acceptance scenarios | Contract or process | Design | Implementation | Test |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| FR-01 | BR-25 | AC-01-01, AC-01-02, AC-01-03 | Global bearerAuth and external identity process | [ADR-007](architecture/adr/ADR-007.md) | Planned | Planned |
| FR-02 | BR-24, BR-25, BR-26 | AC-02-01 | `listLocations` | [ADR-003](architecture/adr/ADR-003.md), [ADR-007](architecture/adr/ADR-007.md) | Planned | Planned |
| FR-03 | BR-06, BR-07, BR-08, BR-10, BR-11, BR-17, BR-26, BR-28, BR-30 | AC-02-02, AC-02-03, AC-02-04, AC-02-06, AC-10-04, AC-10-05 | `getLocationAvailability` | [ADR-002](architecture/adr/ADR-002.md), [ADR-003](architecture/adr/ADR-003.md), [ADR-004](architecture/adr/ADR-004.md) | Planned | Planned |
| FR-04 | BR-03, BR-05, BR-36 | AC-03-01, AC-03-02, AC-03-03, AC-03-04 | `getLocationAvailability`, `createReservation` | [ADR-001](architecture/adr/ADR-001.md), [ADR-004](architecture/adr/ADR-004.md) | Planned | Planned |
| FR-05 | BR-04, BR-06, BR-07, BR-09, BR-10, BR-11, BR-26, BR-28, BR-30 | AC-04-01, AC-04-04, AC-13-01 | `createReservation` | [ADR-001](architecture/adr/ADR-001.md), [ADR-002](architecture/adr/ADR-002.md), [ADR-004](architecture/adr/ADR-004.md) | Planned | Planned |
| FR-06 | BR-04, BR-09 | AC-04-02 | `createReservation` | [ADR-001](architecture/adr/ADR-001.md), [ADR-004](architecture/adr/ADR-004.md) | Planned | Planned |
| FR-07 | BR-06, BR-07, BR-35, BR-38 | AC-04-03, AC-04-04, AC-04-06, AC-04-07, AC-04-08, AC-13-03 | `createReservation`, Reservation and replacement arbitration | [ADR-001](architecture/adr/ADR-001.md), [ADR-002](architecture/adr/ADR-002.md), [ADR-004](architecture/adr/ADR-004.md) | Planned | Planned |
| FR-08 | BR-13, BR-25 | AC-05-01, AC-05-02 | `listOwnReservations`, `getReservation` | [ADR-002](architecture/adr/ADR-002.md), [ADR-007](architecture/adr/ADR-007.md) | Planned | Planned |
| FR-09 | BR-10, BR-13, BR-15, BR-25, BR-28, BR-29, BR-36 | AC-05-03, AC-05-04, AC-05-05, AC-05-06 | `requestReservationCancellation` | [ADR-006](architecture/adr/ADR-006.md), [ADR-007](architecture/adr/ADR-007.md) | Planned | Planned |
| FR-10 | BR-12, BR-16, BR-27, BR-37 | AC-06-01, AC-06-02, AC-06-03, AC-15-01 | `authorizeLockerAccess` | [ADR-005](architecture/adr/ADR-005.md), [ADR-007](architecture/adr/ADR-007.md) | Planned | Planned |
| FR-11 | BR-12, BR-13, BR-14, BR-15, BR-16, BR-25, BR-27, BR-28, BR-37 | AC-06-01, AC-06-02, AC-06-03, AC-06-04, AC-06-05, AC-06-06, AC-06-07, AC-15-02 | `authorizeLockerAccess` | [ADR-005](architecture/adr/ADR-005.md), [ADR-006](architecture/adr/ADR-006.md), [ADR-007](architecture/adr/ADR-007.md) | Planned | Planned |
| FR-12 | BR-27, BR-32, BR-39 | AC-07-01, AC-07-02, AC-07-03, AC-07-04, AC-07-05 | `authorizeLockerAccess`, `recordUnlockResult` | [ADR-002](architecture/adr/ADR-002.md), [ADR-005](architecture/adr/ADR-005.md), [ADR-007](architecture/adr/ADR-007.md) | Planned | Planned |
| FR-13 | BR-24, BR-25, BR-26 | AC-08-01, AC-08-02, AC-08-03 | `createLocker`, `updateLocker` | [ADR-001](architecture/adr/ADR-001.md), [ADR-002](architecture/adr/ADR-002.md) | Planned | Planned |
| FR-14 | BR-24, BR-25 | AC-09-01, AC-09-02, AC-09-03 | `createLocation`, `updateLocation` | [ADR-001](architecture/adr/ADR-001.md), [ADR-003](architecture/adr/ADR-003.md) | Planned | Planned |
| FR-15 | BR-10, BR-24, BR-25, BR-26, BR-28, BR-33 | AC-08-03, AC-08-04, AC-08-05, AC-08-06 | `updateLocker` | [ADR-002](architecture/adr/ADR-002.md), [ADR-006](architecture/adr/ADR-006.md) | Planned | Planned |
| FR-16 | BR-10, BR-17, BR-21, BR-22, BR-23, BR-28, BR-31, BR-32, BR-34 | AC-10-01, AC-11-01, AC-11-02, AC-11-03, AC-11-04, AC-11-05, AC-11-06, AC-11-07, AC-13-05 | Internal lifecycle processing | [ADR-005](architecture/adr/ADR-005.md), [ADR-006](architecture/adr/ADR-006.md) | Planned | Planned |
| FR-17 | BR-10, BR-11, BR-14, BR-15, BR-18, BR-19, BR-20, BR-28, BR-38, BR-40 | AC-10-02, AC-10-03, AC-10-04, AC-10-05, AC-10-06, AC-10-07, AC-10-08 | `confirmLockerRelease` | [ADR-002](architecture/adr/ADR-002.md), [ADR-006](architecture/adr/ADR-006.md) | Planned | Planned |
| FR-18 | BR-19, BR-23, BR-24, BR-25, BR-27, BR-39, BR-40 | AC-12-01, AC-12-02, AC-12-03 | `getReservation`, `getUsageReport` | [ADR-002](architecture/adr/ADR-002.md), [ADR-007](architecture/adr/ADR-007.md) | Planned | Planned |
| FR-19 | BR-01, BR-05, BR-08, BR-36 | AC-02-05, AC-03-04 | `getLocationAvailability`, `createReservation` | [ADR-003](architecture/adr/ADR-003.md), [ADR-004](architecture/adr/ADR-004.md) | Planned | Planned |
| FR-20 | BR-03, BR-24, BR-25, BR-39 | AC-03-01, AC-03-02, AC-03-03, AC-14-01, AC-14-02, AC-14-03 | `getReservationPolicy`, `updateReservationPolicy` | [ADR-001](architecture/adr/ADR-001.md), [ADR-002](architecture/adr/ADR-002.md) | Planned | Planned |
| FR-21 | BR-12, BR-21, BR-22, BR-27, BR-32, BR-33, BR-34, BR-38 | AC-06-01, AC-07-01, AC-07-02, AC-07-03, AC-07-04, AC-07-05, AC-08-06, AC-11-04, AC-11-05, AC-11-06, AC-11-07 | `recordUnlockResult`, Internal interruption reconciliation | [ADR-005](architecture/adr/ADR-005.md), [ADR-006](architecture/adr/ADR-006.md) | Planned | Planned |
| FR-22 | BR-06, BR-07, BR-09, BR-10, BR-26, BR-28, BR-30, BR-31, BR-33, BR-34, BR-38 | AC-13-01, AC-13-02, AC-13-03, AC-13-04, AC-13-05, AC-06-05 | `getReservation`, Internal handover and notification | [ADR-001](architecture/adr/ADR-001.md), [ADR-004](architecture/adr/ADR-004.md), [ADR-005](architecture/adr/ADR-005.md), [ADR-006](architecture/adr/ADR-006.md) | Planned | Planned |
| FR-23 | BR-23, BR-24, BR-25, BR-27, BR-39 | AC-12-01, AC-12-02, AC-12-03, AC-12-04 | `listAuditEvents` | [ADR-002](architecture/adr/ADR-002.md), [ADR-007](architecture/adr/ADR-007.md) | Planned | Planned |
| FR-24 | BR-12, BR-13, BR-14, BR-16, BR-25, BR-37, BR-39 | AC-15-01, AC-15-02, AC-06-06, AC-06-07 | `authorizeLockerAccess`, External identity and supervised recovery | [ADR-007](architecture/adr/ADR-007.md) | Planned | Planned |
| BC-01 | BR-02, BR-19, BR-40 | AC-04-05, AC-10-03, AC-10-08 | No payment operation | [ADR-001](architecture/adr/ADR-001.md) | Planned | Planned |

## 5. Non-Functional Requirements Traceability

Each NFR is linked to its primary QAS. Business-rule references are included for the scenarios used to exercise each quality, including the policy change in QAS-06.

| Requirement | Quality Attribute | Related Business Rules | QAS | Planned Verification |
| :--- | :--- | :--- | :--- | :--- |
| NFR-01 | Reliability | BR-06, BR-07, BR-10, BR-26, BR-28, BR-30, BR-35, BR-38 | QAS-01 | Concurrent reservation and consistency tests — Planned |
| NFR-02 | Security | BR-12, BR-13, BR-14, BR-15, BR-16, BR-25, BR-27, BR-37, BR-39 | QAS-02 | Authentication, security, and audit-data protection tests — Planned |
| NFR-03 | Authorization | BR-12, BR-13, BR-14, BR-15, BR-16, BR-25, BR-27, BR-37, BR-39 | QAS-02 | Role, ownership, and locker-access authorization tests — Planned |
| NFR-04 | Data Integrity | BR-06, BR-07, BR-10, BR-18, BR-19, BR-20, BR-22, BR-23, BR-27, BR-28, BR-32, BR-33, BR-34, BR-38, BR-40 | QAS-03 | Reservation, access-event, and release consistency tests — Planned |
| NFR-05 | Performance | BR-07, BR-08, BR-35 | QAS-04 | Response-time and load tests — Planned; numeric targets TBD |
| NFR-06 | Availability | BR-10, BR-28, BR-33, BR-38 | QAS-05 | Availability, recovery, and post-recovery consistency tests — Planned; numeric targets TBD |
| NFR-07 | Maintainability | BR-03, BR-24, BR-25 | QAS-06 | Code review, structural analysis, and regression tests — Planned |
| NFR-08 | Usability | BR-03, BR-08, BR-09, BR-30 | QAS-07 | Student task-based usability evaluation — Planned; numeric targets TBD |
| NFR-09 | Auditability | BR-18, BR-19, BR-20, BR-23, BR-24, BR-27, BR-28, BR-32, BR-39, BR-40 | QAS-08 | Event completeness, traceability, and authorized retrieval tests — Planned |
| NFR-10 | Scalability | BR-07, BR-08, BR-24, BR-26, BR-30 | QAS-09 | Load and capacity tests — Planned; workload targets TBD |
| NFR-11 | Observability | BR-27, BR-32, BR-33, BR-38, BR-39 | QAS-10 | Correlation, scope and redaction checks — Planned |
| NFR-12 | Testability | BR-21, BR-28, BR-32, BR-33, BR-34, BR-38 | QAS-11 | Deterministic device and clock replay — Planned |

## 6. Reverse coverage

| Rule | Requirements or constraints |
| :--- | :--- |
| BR-01 | FR-19 |
| BR-02 | BC-01 |
| BR-03 | FR-04, FR-20 |
| BR-04 | FR-05, FR-06 |
| BR-05 | FR-04, FR-19 |
| BR-06 | FR-03, FR-05, FR-07, FR-22 |
| BR-07 | FR-03, FR-05, FR-07, FR-22 |
| BR-08 | FR-03, FR-19 |
| BR-09 | FR-05, FR-06, FR-22 |
| BR-10 | FR-03, FR-05, FR-09, FR-15, FR-16, FR-17, FR-22 |
| BR-11 | FR-03, FR-05, FR-17 |
| BR-12 | FR-10, FR-11, FR-21, FR-24 |
| BR-13 | FR-08, FR-09, FR-11, FR-24 |
| BR-14 | FR-11, FR-17, FR-24 |
| BR-15 | FR-09, FR-11, FR-17 |
| BR-16 | FR-10, FR-11, FR-24 |
| BR-17 | FR-03, FR-16 |
| BR-18 | FR-17 |
| BR-19 | FR-17, FR-18, BC-01 |
| BR-20 | FR-17 |
| BR-21 | FR-16, FR-21 |
| BR-22 | FR-16, FR-21 |
| BR-23 | FR-16, FR-18, FR-23 |
| BR-24 | FR-02, FR-13, FR-14, FR-15, FR-18, FR-20, FR-23 |
| BR-25 | FR-01, FR-02, FR-08, FR-09, FR-11, FR-13, FR-14, FR-15, FR-18, FR-20, FR-23, FR-24 |
| BR-26 | FR-02, FR-03, FR-05, FR-13, FR-15, FR-22 |
| BR-27 | FR-10, FR-11, FR-12, FR-18, FR-21, FR-23 |
| BR-28 | FR-03, FR-05, FR-09, FR-11, FR-15, FR-16, FR-17, FR-22 |
| BR-29 | FR-09 |
| BR-30 | FR-03, FR-05, FR-22 |
| BR-31 | FR-16, FR-22 |
| BR-32 | FR-12, FR-16, FR-21 |
| BR-33 | FR-15, FR-21, FR-22 |
| BR-34 | FR-16, FR-21, FR-22 |
| BR-35 | FR-07 |
| BR-36 | FR-04, FR-09, FR-19 |
| BR-37 | FR-10, FR-11, FR-24 |
| BR-38 | FR-07, FR-17, FR-21, FR-22 |
| BR-39 | FR-12, FR-18, FR-20, FR-23, FR-24 |
| BR-40 | FR-17, FR-18, BC-01 |

### System invariants

| Invariant | Acceptance scenarios |
| :--- | :--- |
| INV-01 | AC-04-03, AC-04-04, AC-04-08, AC-13-03 |
| INV-02 | AC-04-01, AC-13-01 |
| INV-03 | AC-02-04, AC-08-03, AC-08-04 |
| INV-04 | AC-05-05, AC-06-05, AC-10-04 |
| INV-05 | AC-10-05, AC-10-07, AC-11-02, AC-11-03 |
| INV-06 | AC-06-02, AC-06-03, AC-06-04, AC-06-05, AC-06-06, AC-06-07, AC-15-01, AC-15-02 |
| INV-07 | AC-10-02, AC-10-03, AC-10-06, AC-10-08 |
| INV-08 | AC-11-01, AC-11-02, AC-11-03, AC-11-04, AC-11-05, AC-11-06, AC-11-07 |
| INV-09 | AC-07-01, AC-07-02, AC-07-03, AC-07-04, AC-07-05, AC-11-01, AC-12-04, AC-14-03 |

## 7. API Contract Coverage

| Method and path | Operation ID | Requirements | Contract | Implementation |
| :--- | :--- | :--- | :--- | :--- |
| `GET /locations` | `listLocations` | FR-02 | Drafted | Planned |
| `GET /locations/{locationId}/availability` | `getLocationAvailability` | FR-03, FR-04, FR-19 | Drafted | Planned |
| `POST /reservations` | `createReservation` | FR-04, FR-05, FR-06, FR-07, FR-19 | Drafted | Planned |
| `GET /reservations` | `listOwnReservations` | FR-08 | Drafted | Planned |
| `GET /reservations/{reservationId}` | `getReservation` | FR-08, FR-18, FR-22 | Drafted | Planned |
| `POST /reservations/{reservationId}/cancellation` | `requestReservationCancellation` | FR-09 | Drafted | Planned |
| `POST /locker-access/authorize` | `authorizeLockerAccess` | FR-10, FR-11, FR-12, FR-24 | Drafted | Planned |
| `POST /reservations/{reservationId}/release-confirmation` | `confirmLockerRelease` | FR-17 | Drafted | Planned |
| `POST /admin/lockers` | `createLocker` | FR-13 | Drafted | Planned |
| `PATCH /admin/lockers/{lockerId}` | `updateLocker` | FR-13, FR-15 | Drafted | Planned |
| `POST /admin/locations` | `createLocation` | FR-14 | Drafted | Planned |
| `PATCH /admin/locations/{locationId}` | `updateLocation` | FR-14 | Drafted | Planned |
| `GET /admin/reports/usage` | `getUsageReport` | FR-18 | Drafted | Planned |
| `POST /locker-access/results` | `recordUnlockResult` | FR-12, FR-21 | Drafted | Planned |
| `GET /admin/reservation-policy` | `getReservationPolicy` | FR-20 | Drafted | Planned |
| `PUT /admin/reservation-policy` | `updateReservationPolicy` | FR-20 | Drafted | Planned |
| `GET /admin/reports/events` | `listAuditEvents` | FR-23 | Drafted | Planned |

FR-01 uses the global authentication context. FR-16 is an internal process. FR-21 and FR-22 include internal reconciliation and safe handover. FR-24 depends on the external university identity process. BC-01 applies throughout the service.

## 8. Design, Implementation, and Test Traceability

| Artifact Type | Reference | Status in Mission 01 |
| :--- | :--- | :--- |
| Requirements specification | `requirements.md` | Drafted |
| Business rules and domain model | `specifications/business-rules.md` | Drafted |
| Acceptance scenarios | `acceptance-criteria.md` | Drafted; not executed |
| OpenAPI contract | `specifications/openapi.yaml` | Drafted; operations planned |
| Quality attribute scenarios | `specifications/quality-attribute-scenarios.md` | Drafted; numeric targets partly TBD |
| Architecture/design model | [Modules and decision index](architecture.md), [C4 source](../diagrams/architecture.dsl) | Drafted |
| Architecture assessment | [AI review](architecture/ai-architecture-review.md) and [quality trade-offs](quality-attributes.md) | Drafted |
| Implementation components | To be identified from the approved design | Planned |
| Unit tests | Test identifiers and implementations to be defined | Planned |
| Integration tests | Test identifiers and implementations to be defined | Planned |
| Acceptance test execution | Based on `acceptance-criteria.md` | Planned |
| Performance/load-test evidence | Based on QAS-01, QAS-04, and QAS-09 | Planned |

## 9. Traceability and Change-Control Rules

- Every FR must have at least one acceptance-criteria feature.
- Every NFR must be linked to an appropriate QAS.
- Every BR reference must resolve to an existing identifier in `specifications/business-rules.md`.
- Changes to FRs must be reflected in the relevant acceptance criteria, BRs, API contract, QASs where applicable, and research plan where relevant.
- Changes to a BR identifier must be updated in every document that references it; identifiers must not be silently renumbered.
- API contract presence does not imply implementation. `x-status: planned` in the OpenAPI contract and this matrix must remain aligned until implementation evidence exists.
- A requirement must not be marked Implemented without code evidence, and must not be marked Verified without successful test evidence.
- A locker-release operation must not imply that a locker is available unless empty-state confirmation and operational eligibility are satisfied.

## 10. Open Items

Peer review of the design, implementation references, test IDs, production interfaces, quality thresholds and review of the proposed policies remain open. See [SRS Section 14](requirements.md) and the [review record](specifications/ai-spec-review.md).

## 11. Document History and Review

| Version | Date | Changes | Status |
| :--- | :--- | :--- | :--- |
| 0.1 | 2026-12-27 | Initial traceability matrix. | Superseded draft |
| 0.2 | 2026-12-28 | Corrected BR mappings, API-operation coverage, feature-to-FR mapping, no-show mapping, and honest implementation/testing statuses. | Mission 00 Draft |
| 0.3 | 2026-12-28 | Linked 24 requirements and BC-01 to scenario IDs, reverse rule coverage, invariants and planned operations. | Pending final review |
| 0.4 | 2026-12-30 | Linked functional requirements and BC-01 to ADRs and added two quality mappings. | Pending team review |

**AI Assistance:** AI assistance was used to prepare and cross-check traceability relationships across the specification and design artifacts.

**Human Review Status:** Pending project-owner approval.  
**Reviewer:** Project Owner  
**Review Date:** Pending

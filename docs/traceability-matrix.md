# Requirements Traceability Matrix

**Project:** University Locker Reservation and Smart Locker Management System  
**Document:** Requirements Traceability Matrix  
**Version:** 0.2  
**Status:** Mission 00 Draft — Prepared for Project Owner Review  
**Last Updated:** 2026-12-28

---

## 1. Purpose

This matrix establishes traceability between the system requirements and the Mission 00 specification artifacts. It links each functional requirement to its detailed business rules, acceptance criteria, planned API operations, and future design, implementation, and test references. It also links non-functional requirements to quality attribute scenarios.

The matrix is a control document for detecting gaps and preventing inconsistent changes. A requirement must not be marked implemented or verified unless implementation evidence or test results exist.

## 2. Scope and Related Artifacts

This matrix covers:

- `requirements.md` — functional requirements (FR), non-functional requirements (NFR), and system invariants.
- `acceptance-criteria.md` — Gherkin acceptance features and scenarios.
- `specifications/business-rules.md` — detailed business rules (BR), reservation state machine, invariants, error codes, and conceptual domain model.
- `specifications/openapi.yaml` — OpenAPI 3.1 API contract.
- `specifications/quality-attribute-scenarios.md` — nine quality attribute scenarios (QAS).
- `specifications/ai-spec-review.md` — AI-assisted specification review and human-evaluation worksheet.
- `../research/research-question.md` — proposed engineering research question and evaluation plan.
- Future architecture/design artifacts, implementation components, and test cases created in later missions.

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

The BR identifiers in this table refer to the authoritative `BR-01` through `BR-29` catalogue in `specifications/business-rules.md`.

| Requirement | Related Business Rules | Acceptance Criteria | Related API Operation / Contract Reference | Future Design Reference | Implementation Status | Test Reference / Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| FR-01 | BR-25 | Feature 1: Student Access | Global `bearerAuth` security requirement; identity-provider token acquisition is external to this contract and remains TBD. | Identity and access design — Planned | Planned | Authentication and role tests — Planned |
| FR-02 | BR-24, BR-25 | Feature 2: Locker Location and Availability | `GET /locations` | Location domain/API design — Planned | Planned | Location listing tests — Planned |
| FR-03 | BR-06, BR-07, BR-08, BR-10, BR-11, BR-17, BR-26, BR-28 | Feature 2: Locker Location and Availability | `GET /locations/{locationId}/availability` | Availability calculation design — Planned | Planned | Count accuracy and eligibility tests — Planned |
| FR-04 | BR-03, BR-05 | Feature 3: Reservation Duration | `POST /reservations` | Reservation validation design — Planned | Planned | Duration-policy tests — Planned |
| FR-05 | BR-04, BR-06, BR-07, BR-10, BR-11, BR-26, BR-28 | Feature 4: Automatic Locker Assignment | `POST /reservations` | Locker assignment design — Planned | Planned | Automatic assignment and eligibility tests — Planned |
| FR-06 | BR-04 | Feature 4: Automatic Locker Assignment | `POST /reservations` — request schema intentionally has no student-selected `lockerId` or locker number. | Reservation request design — Planned | Planned | Manual-selection rejection tests — Planned |
| FR-07 | BR-06, BR-07 | Feature 4: Automatic Locker Assignment | `POST /reservations` | Concurrency/consistency design — Planned | Planned | Concurrent last-locker and overlap tests — Planned |
| FR-08 | BR-13, BR-25 | Feature 5: Reservation Management | `GET /reservations`; `GET /reservations/{reservationId}` | Reservation query and ownership design — Planned | Planned | Own-history and ownership tests — Planned |
| FR-09 | BR-13, BR-25, BR-29 | Feature 5: Reservation Management | `POST /reservations/{reservationId}/cancellation` | Cancellation-policy design — Planned | Planned | Cancellation eligibility and ownership tests — Planned |
| FR-10 | BR-12, BR-16, BR-27 | Feature 6: NFC-Based Locker Access | `POST /locker-access/authorize` | NFC/access integration design — Planned | Planned | NFC credential validation tests — Planned |
| FR-11 | BR-12, BR-13, BR-14, BR-15, BR-16, BR-25, BR-27 | Feature 6: NFC-Based Locker Access | `POST /locker-access/authorize` | Access authorization design — Planned | Planned | Reservation ownership, access-period, and retrieval-only tests — Planned |
| FR-12 | BR-27 | Feature 7: Locker Access Event Recording | `POST /locker-access/authorize` — the authorization operation records both granted and denied attempts as part of the operation. | Audit/event design — Planned | Planned | Access-event completeness and sensitive-data tests — Planned |
| FR-13 | BR-24, BR-25, BR-26 | Feature 8: Locker Administration | `POST /admin/lockers`; `PATCH /admin/lockers/{lockerId}` | Locker administration design — Planned | Planned | Locker management/role tests — Planned |
| FR-14 | BR-24, BR-25 | Feature 9: Location Administration | `POST /admin/locations`; `PATCH /admin/locations/{locationId}` | Location administration design — Planned | Planned | Location management/role tests — Planned |
| FR-15 | BR-24, BR-25, BR-26, BR-28 | Feature 8: Locker Administration | `PATCH /admin/lockers/{lockerId}` — updates operational status; occupancy protection remains independently enforced. | Locker status design — Planned | Planned | Inactive/maintenance and occupied-locker tests — Planned |
| FR-16 | BR-17, BR-21, BR-22, BR-23, BR-28 | Feature 10: Reservation Expiration and Early/Late Returns; Feature 11: No-Show Handling | Internal reservation-lifecycle process; no public endpoint is required by this contract. | Reservation lifecycle/scheduling design — Planned | Planned | Expiration and 30-minute no-show tests — Planned |
| FR-17 | BR-10, BR-11, BR-14, BR-15, BR-18, BR-19, BR-20, BR-28 | Feature 10: Reservation Expiration and Early/Late Returns | `POST /reservations/{reservationId}/release-confirmation` — exact trusted confirmation source remains provisional. | Locker release/occupancy design — Planned | Planned | Early/late release and occupied/unknown-state tests — Planned |
| FR-18 | BR-19, BR-23, BR-24, BR-25, BR-27 | Feature 12: Administrative Reservation and Usage Information | `GET /admin/reports/usage` | Reporting and role-permission design — Planned | Planned | Report scope and role-authorization tests — Planned |

## 5. Non-Functional Requirements Traceability

Each NFR is linked to its primary QAS. Business-rule references are included only where a direct relationship exists; architectural qualities such as availability and maintainability do not require an artificial BR mapping.

| Requirement | Quality Attribute | Related Business Rules | QAS | Planned Verification |
| :--- | :--- | :--- | :--- | :--- |
| NFR-01 | Reliability | BR-06, BR-07, BR-10, BR-26, BR-28 | QAS-01 | Concurrent reservation and consistency tests — Planned |
| NFR-02 | Security | BR-12, BR-16, BR-25, BR-27 | QAS-02 | Authentication, security, and audit-data protection tests — Planned |
| NFR-03 | Authorization | BR-13, BR-14, BR-15, BR-16, BR-25 | QAS-02 | Role, ownership, and locker-access authorization tests — Planned |
| NFR-04 | Data Integrity | BR-06, BR-07, BR-10, BR-18, BR-19, BR-20, BR-22, BR-23, BR-27, BR-28 | QAS-03 | Reservation, access-event, and release consistency tests — Planned |
| NFR-05 | Performance | BR-07, BR-08 | QAS-04 | Response-time and load tests — Planned; numeric targets TBD |
| NFR-06 | Availability | — | QAS-05 | Availability, recovery, and post-recovery consistency tests — Planned; numeric targets TBD |
| NFR-07 | Maintainability | — | QAS-06 | Code review, structural analysis, and regression tests — Planned |
| NFR-08 | Usability | BR-03, BR-08, BR-09 | QAS-07 | Student task-based usability evaluation — Planned; numeric targets TBD |
| NFR-09 | Auditability | BR-18, BR-19, BR-20, BR-23, BR-24, BR-27, BR-28 | QAS-08 | Event completeness, traceability, and authorized retrieval tests — Planned |
| NFR-10 | Scalability | BR-07, BR-08, BR-24, BR-26 | QAS-09 | Load and capacity tests — Planned; workload targets TBD |

## 6. Acceptance Criteria Coverage

| Acceptance Criteria Feature | Covered Requirements |
| :--- | :--- |
| Feature 1: Student Access | FR-01 |
| Feature 2: Locker Location and Availability | FR-02, FR-03 |
| Feature 3: Reservation Duration | FR-04 |
| Feature 4: Automatic Locker Assignment | FR-05, FR-06, FR-07 |
| Feature 5: Reservation Management | FR-08, FR-09 |
| Feature 6: NFC-Based Locker Access | FR-10, FR-11 |
| Feature 7: Locker Access Event Recording | FR-12 |
| Feature 8: Locker Administration | FR-13, FR-15 |
| Feature 9: Location Administration | FR-14 |
| Feature 10: Reservation Expiration and Early/Late Returns | FR-16, FR-17 |
| Feature 11: No-Show Handling | FR-16 only |
| Feature 12: Administrative Reservation and Usage Information | FR-18 |

Feature 11 is linked only to FR-16 because it verifies no-show identification and cancellation. FR-17 concerns actual locker release and early/late return recording and is covered by Feature 10.

## 7. API Contract Coverage

The following operation inventory is consistent with `specifications/openapi.yaml`. Every operation is a planned contract operation; none is marked as implemented.

| API Operation | Requirement Coverage | Contract Status | Implementation Status |
| :--- | :--- | :--- | :--- |
| `GET /locations` | FR-02 | Drafted | Planned |
| `GET /locations/{locationId}/availability` | FR-03 | Drafted | Planned |
| `POST /reservations` | FR-04, FR-05, FR-06, FR-07 | Drafted | Planned |
| `GET /reservations` | FR-08 | Drafted | Planned |
| `GET /reservations/{reservationId}` | FR-08 | Drafted | Planned |
| `POST /reservations/{reservationId}/cancellation` | FR-09 | Drafted | Planned |
| `POST /locker-access/authorize` | FR-10, FR-11, FR-12 | Drafted | Planned |
| `POST /reservations/{reservationId}/release-confirmation` | FR-17 | Drafted, provisional trusted-source details | Planned |
| `POST /admin/lockers` | FR-13 | Drafted | Planned |
| `PATCH /admin/lockers/{lockerId}` | FR-13, FR-15 | Drafted | Planned |
| `POST /admin/locations` | FR-14 | Drafted | Planned |
| `PATCH /admin/locations/{locationId}` | FR-14 | Drafted | Planned |
| `GET /admin/reports/usage` | FR-18 | Drafted | Planned |
| Internal reservation lifecycle processing | FR-16 | Business process described; no public API operation | Planned |

FR-01 is enforced through the authentication/security context expected by protected operations. The exact university identity-provider integration and token-issuance flow are external or deferred and remain TBD.

## 8. Design, Implementation, and Test Traceability

| Artifact Type | Reference | Status in Mission 00 |
| :--- | :--- | :--- |
| Requirements specification | `requirements.md` | Drafted |
| Business rules and domain model | `specifications/business-rules.md` | Drafted |
| Acceptance scenarios | `acceptance-criteria.md` | Drafted; not executed |
| OpenAPI contract | `specifications/openapi.yaml` | Drafted; operations planned |
| Quality attribute scenarios | `specifications/quality-attribute-scenarios.md` | Drafted; numeric targets partly TBD |
| Architecture/design model | To be defined in the relevant later mission | Planned |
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

The following are legitimate unresolved decisions rather than traceability defects:

- Reservation duration limits and cancellation conditions.
- Student multiple-reservation and extension policies.
- The short-reservation/no-show-window edge case.
- Identity-provider, NFC hardware, and trusted release-confirmation integration.
- Performance, availability, recovery, capacity, usability, and audit-retention targets.
- Detailed architecture, module boundaries, implementation references, and automated test identifiers, which belong to later missions.

## 11. Document History and Review

| Version | Date | Changes | Status |
| :--- | :--- | :--- | :--- |
| 0.1 | 2026-12-27 | Initial traceability matrix. | Superseded draft |
| 0.2 | 2026-12-28 | Corrected BR mappings, API-operation coverage, feature-to-FR mapping, no-show mapping, and honest implementation/testing statuses. | Mission 00 Draft |

**AI Assistance:** AI assistance was used to prepare and cross-check traceability relationships across the Mission 00 artifacts.

**Human Review Status:** Pending project-owner approval.  
**Reviewer:** Project Owner  
**Review Date:** Pending

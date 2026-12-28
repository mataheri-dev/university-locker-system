# Engineering Research Question

**Project:** University Locker Reservation and Smart Locker Management System  
**Document:** Research Question and Evaluation Plan  
**Version:** 0.3<br>
**Status:** Mission 00 revision for owner review<br>
**Last Updated:** 2026-12-28

---

## 1. Research Background

A university locker reservation service must assign a physical locker to a student for a selected time interval. The system must prevent conflicting reservations even when several students submit requests at nearly the same time. It must also distinguish the end of a scheduled reservation from the actual physical release of the locker.

These requirements are related but not identical. A reservation can expire while a locker remains occupied, and an availability count must not treat a locker as eligible merely because its scheduled reservation has ended. Concurrency and physical occupancy therefore both affect the correctness of automatic assignment and availability reporting.

## 2. Problem Statement

A locker reservation system that determines availability using reservation time intervals alone may incorrectly report a locker as available after its reservation expires, even when the locker still contains belongings. Similarly, a reservation workflow that checks availability separately from final assignment may produce conflicting outcomes when multiple students request the last available locker concurrently.

The system needs a reservation and assignment process that preserves allocation consistency under concurrent requests and accounts for actual locker occupancy and release. Early locker return must be recorded, and the locker can become available for future reservations only after its actual emptying has been confirmed.

## 3. Research Question

**Topic status:** The project owner reports that the instructor approved the topic. The evaluation design and results require separate review.

**RQ:** How can an occupancy-aware automatic locker-assignment process maintain correct locker allocation and availability in a multi-location university locker reservation system under concurrent reservation requests and delayed physical locker release?

### 3.1 Sub-Questions

- **SQ-1:** How effectively can the system prevent duplicate or conflicting locker assignments when multiple students request the last available locker concurrently?
- **SQ-2:** How does considering operational status and confirmed physical occupancy affect the correctness of availability counts and reassignment decisions after reservation expiration?
- **SQ-3:** What response-time impact, if any, results from applying the required reservation-consistency and locker-release checks under increasing request concurrency?

## 4. Research Objectives

- Define correctness conditions for automatic locker assignment under overlapping and concurrent reservation requests.
- Define how locker operational status, occupancy status, reservation status, and actual release affect availability.
- Evaluate whether the proposed rules prevent duplicate assignments and premature reassignment of occupied or unknown-state lockers.
- Observe reservation and availability response times under controlled workload levels once an implementation is available.
- Produce evidence that can guide later design decisions without prematurely selecting a database or concurrency-control mechanism in Mission 00.

## 5. Hypotheses

**H1 — Concurrency Correctness:** A reservation process that validates eligibility and confirms assignment under a consistency-preserving operation will prevent duplicate or conflicting confirmed assignments for the same locker, including under concurrent requests.

**H2 — Occupancy-Aware Availability:** An availability process that excludes occupied and unknown-occupancy lockers, and requires confirmed empty-state release before reassignment, will avoid reporting such lockers as available after reservation expiration.

**H3 — Performance Observation:** As concurrent reservation demand increases, reservation and availability response times may increase; the extent of this change can be measured against agreed performance targets once workload assumptions and targets are defined.

H1 and H2 are correctness hypotheses. H3 is an exploratory performance hypothesis and does not assume a numeric threshold before one is approved.

## 6. Variables

### 6.1 Independent Variables

| Variable | Description / Levels |
| :--- | :--- |
| Request concurrency | Number of reservation requests submitted at approximately the same time; exact test levels to be selected after workload assumptions are defined. |
| Reservation overlap | Whether requested time intervals conflict with existing confirmed reservations. |
| Locker operational status | Active, inactive, or under maintenance. |
| Locker occupancy status | Empty, occupied, or unknown. |
| Reservation lifecycle condition | CONFIRMED, PENDING_RESOLUTION, ACTIVE, EXPIRED, NO_SHOW, CANCELLED or COMPLETED. |
| Device feedback | Successful, failed, uncertain, delayed, stale or repeated results. |
| Service continuity | Prior occupancy, time to restore service, replacement capacity and remaining allowance. |
| Release timing | Early, on-time, or late relative to the scheduled reservation end time. |

### 6.2 Dependent Variables

| Variable | Measurement |
| :--- | :--- |
| Conflicting assignment count | Number of lockers assigned to more than one conflicting confirmed reservation. |
| Invalid assignment count | Number of assignments made to operationally ineligible, occupied, or unknown-occupancy lockers. |
| Availability-count correctness | Difference between the returned available count and the number of lockers that satisfy the defined eligibility rules. |
| Reservation outcome correctness | Whether the system confirms one valid request and rejects conflicting requests when capacity is exhausted. |
| Release-record correctness | Whether scheduled end and actual release timestamps are recorded separately and consistently. |
| False student attribution | Technical interruptions incorrectly recorded as student lateness or non-attendance. |
| Recovery correctness | Duplicate effects after replay, invalid replacement assignments and incorrect remaining allowances. |
| Response time | Time taken to return availability and reservation outcomes under the tested workload. |

### 6.3 Controlled Variables

Where practical, experiments should keep the locker dataset, location configuration, reservation intervals, test environment, request payloads, and test procedure constant while varying the selected independent variable. The final experimental setup must be documented when the implementation is available.

## 7. Proposed Research Method

A controlled software evaluation is proposed for a later implementation mission:

1. Translate the business rules and invariants into testable reservation and locker-state scenarios.
2. Prepare a repeatable dataset containing multiple locations, lockers, reservation intervals, operational states, and occupancy states.
3. Define test cases for concurrent requests competing for the last eligible locker, overlapping reservations, inactive/maintenance lockers, occupied lockers after expiration, unknown occupancy, early return, and late return.
4. Execute the test cases against the implemented reservation and availability capabilities. Use repeatable request timing and workload levels for concurrency experiments.
5. Record reservation outcomes, assignment records, availability counts, release records, and response times.
6. Compare the observed results with the correctness criteria and approved quality targets.
7. Document limitations, unexpected outcomes, and any design changes required to satisfy the invariants.

The exact software framework, persistence mechanism, concurrency-control technique, load-testing tool, and infrastructure must follow the course requirements and the relevant implementation missions. They are not fixed by this Mission 00 research proposal.

## 8. Evaluation Criteria

The following criteria define the intended evaluation outcomes:

- **No duplicate assignment:** No locker is confirmed for more than one conflicting reservation.
- **Single assignment:** Each confirmed reservation references exactly one system-assigned locker.
- **Correct acceptance:** With N independent eligible students competing for K equivalent lockers over one interval during healthy operation, exactly min(N, K) requests succeed. Replaying a request produces no extra allocation.
- **Correct rejection:** When the last eligible locker has already been confirmed for a conflicting interval, subsequent conflicting requests are rejected rather than confirmed.
- **Operational eligibility:** Inactive and maintenance lockers are not assigned to new reservations.
- **Occupancy protection:** Occupied or unknown-occupancy lockers are not reassigned merely because a reservation has expired or been cancelled.
- **Availability accuracy:** The count returned for a location and interval matches the lockers eligible under the approved business rules.
- **Release correctness:** Actual locker-release time is recorded separately from scheduled reservation end time, and reassignment occurs only after confirmed empty-state release.
- **Performance observation:** Availability and reservation response times are measured under the tested workload and compared with numeric targets once those targets are approved.

The correctness conditions above are intended to be strict: the expected number of duplicate/conflicting assignments and invalid occupied/unknown-state assignments is zero in the defined tests.

## 9. Scope and Delimitations

The research focuses on reservation consistency, automatic assignment, availability accuracy, occupancy protection, and release recording in a university environment with multiple locker locations.

The following are outside the initial research scope:

- Comparing NFC technology with QR-based access; QR access is excluded from the initial system version.
- Designing or manufacturing physical locker hardware.
- Evaluating specific NFC reader or occupancy-sensor models.
- Payment processing or financial penalty calculation.
- Predictive or AI-based locker allocation.
- Multi-university deployment.

NFC access remains part of the product requirements, but the research focus is not a comparison of card technologies.

## 10. Assumptions, Risks, and Limitations

### Assumptions

- Test data can represent students, locations, lockers, reservations, and locker states without using real personal information.
- The implementation will provide a way to represent or simulate occupancy and release confirmation during testing.
- Expected workload levels and numeric quality targets will be agreed upon before performance conclusions are drawn.

### Risks and Limitations

- A software simulation may not represent the reliability of real-world occupancy sensors or physical lock hardware.
- Synthetic workloads may differ from actual university demand.
- The selected concurrency tests may not cover every possible scheduling interleaving.
- Performance conclusions are environment-dependent and must document the test environment and workload.
- Prototype evidence uses authorized inspection or controlled simulation. Production sensing and reliability remain open.

### Data and Privacy Considerations

Research experiments should use synthetic student identifiers and test credentials. Real NFC credentials, real student personal data, and identifiable university usage records must not be used in experimental datasets unless separately authorized and appropriately protected.

## 11. Expected Contribution and Document Links

The expected contribution is a documented and testable set of business rules, invariants, scenarios, and evaluation criteria for maintaining correct automatic locker assignment and availability under concurrency and delayed release.

This proposal is linked to:

- `../docs/requirements.md` — FR-03, FR-05, FR-07, FR-16, FR-17, FR-21, FR-22, NFR-01, NFR-04, NFR-05, and NFR-10.
- `../docs/specifications/business-rules.md` — BR-04, BR-06, BR-07, BR-10, BR-11, BR-17 through BR-23, BR-26, BR-28, BR-30 through BR-35, BR-38, and BR-40; INV-01 through INV-05 and INV-07.
- `../docs/acceptance-criteria.md` — Stories US-02, US-04, US-07, US-10, US-11 and US-13.
- `../docs/specifications/quality-attribute-scenarios.md` — QAS-01, QAS-03, QAS-04, and QAS-09.
- `../docs/traceability-matrix.md` — requirement-to-acceptance/API/QAS traceability.

## 12. Document History and Review

| Version | Date | Changes | Status |
| :--- | :--- | :--- | :--- |
| 0.1 | 2026-12-27 | Initial research-question draft. | Superseded draft |
| 0.2 | 2026-12-28 | Aligned research question, hypotheses, variables, method, and evaluation criteria with concurrency and confirmed locker-release rules. | Mission 00 Draft — Initial Proposal |
| 0.3 | 2026-12-28 | Preserved the research question and added incident, handover and replay variables. | Pending final review |

**AI Assistance:** AI assistance was used to refine the research question and structure the proposed evaluation plan. The project owner must review the experimental design before collecting evidence.

**Human Review Status:** Pending project-owner approval.  
**Reviewer:** Project Owner  
**Review Date:** Pending

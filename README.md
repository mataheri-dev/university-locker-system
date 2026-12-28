# University Locker Reservation and Smart Locker Management System

A university-focused smart locker reservation and management system designed to provide students with secure, convenient, and automatically assigned storage across multiple university locations.

**Course:** Advanced Software Engineering
**Development Approach:** Mission-based software engineering / Agentic SE
**Current Milestone:** Mission 00 — Specify Before You Build

---

## 1. Project Overview

The system allows university students to view locker locations, check the number of lockers available for a selected time interval, request a reservation, and access the assigned locker using a registered university NFC student card.

The system—not the student—selects the locker. The assigned locker number is displayed after a reservation is successfully confirmed. The initial service is free of charge and is intended to support year-round reservations, subject to university operating policies and locker availability.

The system also supports authorized university personnel in managing locations, locker records, operational status, and permitted reservation and usage information.

## 2. Core Product Decisions

- Locker reservations are supported throughout the calendar year, subject to university operating policies and capacity.
- Locker usage is free in the initial version.
- Students select 60 to 1,440 minutes (24 hours) in 30-minute steps. University Administrators may narrow or restore these bounds for future bookings only.
- Reservations may start from now through seven days ahead, inclusive. A student may hold successive bookings across locations without overlap.
- Locker numbers are assigned automatically by the system. Students cannot manually choose a locker number.
- Before assignment, student-facing availability is displayed as a count, not as a list of individual locker numbers.
- Registered university NFC student cards are the primary access mechanism.
- QR-based access is excluded from the initial version.
- A student has 30 minutes of usable time to unlock the locker. A valid grant alone does not activate a reservation. Verified interruptions pause the allowance without moving the scheduled end.
- At service start, an unavailable assignment triggers a search for a suitable replacement at the same location. If service cannot be provided, cancellation carries no student fault. An uncertain unlock requires investigation before reassignment.
- Reservation expiration does not prove that a locker is empty. Occupied or unknown-occupancy lockers remain unavailable until actual empty-state release is confirmed.
- The system records the confirmed release time separately from the scheduled end and compares them to classify early, on-time and late returns. It records the delay and any technical cause separately, without automatic penalties.
- A waiting-list mechanism is outside the initial version.

## 3. User Roles

| Role | Main Responsibilities |
| :--- | :--- |
| Student | View locations and availability, create and manage own reservations, and access the assigned locker under valid conditions. |
| University Administrator | Manage university-level configuration, locations, lockers, reservation information, and assigned administrative policies. |
| Locker Operator | Perform authorized operational tasks related to lockers, maintenance, inspection, and release handling. |

See [Business Rules](docs/specifications/business-rules.md) for role permissions.

## 4. Mission 00 Documents

Mission 00 defines the problem and expected behavior before implementation. The current specification set is organized as follows:

| Document | Purpose |
| :--- | :--- |
| [`docs/requirements.md`](docs/requirements.md) | Software Requirements Specification: problem, scope, stakeholders, glossary, functional/non-functional requirements, invariants, assumptions, and open questions. |
| [`docs/acceptance-criteria.md`](docs/acceptance-criteria.md) | 15 user stories and 77 identified Gherkin scenarios covering FR-01 through FR-24 and BC-01. |
| [`docs/specifications/openapi.yaml`](docs/specifications/openapi.yaml) | Draft OpenAPI 3.1 contract for 17 planned operations. |
| [`docs/specifications/business-rules.md`](docs/specifications/business-rules.md) | 40 business rules, seven-state reservation lifecycle, invariants, error codes, and conceptual domain model. |
| [`docs/specifications/quality-attribute-scenarios.md`](docs/specifications/quality-attribute-scenarios.md) | Nine six-part quality attribute scenarios linked to NFR-01 through NFR-10. |
| [`docs/specifications/ai-spec-review.md`](docs/specifications/ai-spec-review.md) | AI-assisted specification review, findings, recommendations, and human-evaluation worksheet. |
| [`docs/traceability-matrix.md`](docs/traceability-matrix.md) | Requirement → business rule → acceptance criteria → API → future design → implementation → test traceability. |
| [`research/research-question.md`](research/research-question.md) | Engineering research question, sub-questions, hypotheses, variables, method, and evaluation criteria. |

## 5. Technology Direction and Course Alignment

The course laboratory landing page identifies the following technology stack: **FastAPI, PostgreSQL, Redis, RabbitMQ, and Kubernetes**. The project must follow the instructor's mission-specific requirements for when and how each component is introduced.

OpenAPI defines the API contract. The course stack guides later implementation.

Course laboratory: https://advseproject.space-z.ai/

## 6. Important Specification Boundaries

- Availability is count-only before a reservation is confirmed; individual locker identifiers are returned only for the system-assigned locker after confirmation.
- Locker operational status and physical occupancy are separate. A locker may be operational but occupied, or operational with unknown occupancy.
- An occupied locker must not be reassigned, even if its reservation has expired or been cancelled.
- Authorized inspection and trusted simulation support prototype release confirmation. Production hardware, identity integration and enforcement of supervised retrieval remain open.
- Numeric quality targets such as response time, availability, workload capacity, recovery time, usability thresholds, and audit retention remain TBD until agreed.

## 7. Repository Structure

```text
university-locker-system/
├── README.md
├── docs/
│   ├── requirements.md
│   ├── acceptance-criteria.md
│   ├── traceability-matrix.md
│   └── specifications/
│       ├── openapi.yaml
│       ├── business-rules.md
│       ├── quality-attribute-scenarios.md
│       └── ai-spec-review.md
└── research/
    └── research-question.md
```

The repository structure will evolve as new course missions introduce architecture, implementation, infrastructure, and test artifacts.

## 8. Project Status

Mission 00 revision 0.3 is under team review against the [0.2 baseline](https://github.com/mataheri-dev/university-locker-system/commit/ee78f17). The instructor approved the research topic. The [review record](docs/specifications/ai-spec-review.md) lists the team's decisions and outstanding AI exercise evidence.

This repository contains specifications only. Architecture, implementation, hardware integration and execution of acceptance tests are planned for later missions.

## 9. Development Approach

The project follows the course's mission-based workflow. Requirements and business rules are established before architecture and implementation. As later missions progress, changes must be reflected in the requirements, acceptance criteria, API contract, quality scenarios, traceability matrix, and research evidence where applicable.

AI assistance may be used for drafting, analysis, and review. The project team remains responsible for decisions, validation and final approval.

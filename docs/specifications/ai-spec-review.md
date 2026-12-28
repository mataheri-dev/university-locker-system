# AI-Assisted Specification Review

**Project:** University Locker Reservation and Smart Locker Management System  
**Document:** AI-Assisted Specification Review  
**Version:** 0.3<br>
**Status:** Mission 00 revision for team review<br>
**Last Updated:** 2026-12-28

---

## 1. Purpose

This document records the AI-assisted review activity for the Mission 00 requirements and specification artifacts. It documents the input framing, the principal risks and ambiguities identified during review, the recommendations, how the current specification addresses them, and a worksheet for human evaluation.

AI output is treated as review assistance, not as authoritative approval. Project decisions must be confirmed by the project team and must remain traceable across the requirements, business rules, acceptance criteria, API contract, quality attribute scenarios, and research plan.

## 2. Review Scope and Inputs

The review covers the following Mission 00 artifacts:

- `../requirements.md`
- `../acceptance-criteria.md`
- `../traceability-matrix.md`
- `business-rules.md`
- `openapi.yaml`
- `quality-attribute-scenarios.md`
- `../../research/research-question.md`

The review focuses on requirement clarity, consistency, testability, traceability, concurrency, reservation lifecycle, access control, and the separation between reservation expiration and actual locker release.

## 3. Initial Problem Description Used for Review

The original short-form project description was not retained as a verbatim prompt in the current Mission 00 source set. The following is a normalized reconstruction of the initial project idea for review purposes, not a quotation:

> A university needs a smart locker reservation system through which students can reserve lockers for a chosen period, access their assigned lockers using university identification cards, and allow authorized staff to manage locker locations, locker status, and usage information.

The description is intentionally high-level. On its own, it leaves several important decisions unspecified, including how lockers are assigned, what information availability screens show, what happens when reservations expire, how occupancy is confirmed, and how concurrent requests are handled.

## 4. Review Method

The specification review used the following checks:

1. **Clarity:** Identify ambiguous phrases and undefined terms.
2. **Completeness:** Identify missing rules needed to describe core user and system behavior.
3. **Consistency:** Compare related statements and identifiers across documents.
4. **Testability:** Check whether expected behavior can be expressed as observable acceptance scenarios.
5. **Traceability:** Check links between FRs, NFRs, BRs, acceptance features, API operations, and QASs.
6. **Scope discipline:** Distinguish resolved project decisions from open questions and later implementation decisions.

## 5. Findings and Recommendations

### Finding F-01 — Resolved Policy Decisions Must Not Remain Listed as Open Questions

**Issue:** Earlier drafts treated the no-show evaluation period and QR fallback as unresolved, although the project team had already decided that the no-show period is 30 minutes of usable time from reservation start and QR-based access is excluded from the initial version.

**Risk:** Keeping resolved decisions in open-question lists can cause contradictory requirements, acceptance criteria, and API behavior.

**Recommendation:** Record the 30-minute threshold as a business rule and acceptance condition. State that QR access is out of scope for the initial version. Remove both items from the unresolved-question lists while retaining genuinely open identity and hardware decisions.

**Current specification response:** Applied in `../requirements.md` Sections 4, 10, and 14; `business-rules.md` BR-21 and BR-22; `../acceptance-criteria.md` Feature 11 and Section 5; and `../traceability-matrix.md`.

**Review status:** Decision recorded in the project specification; final document approval remains with the project team.

### Finding F-02 — Quality Attribute Targets Are Not Yet Quantified

**Issue:** Performance, availability, recovery, workload capacity, usability, and audit-retention expectations are described qualitatively but do not yet have agreed numeric targets.

**Risk:** Without agreed targets, later architecture evaluation and quality verification could rely on arbitrary thresholds.

**Recommendation:** Keep the scenarios structured and testable, but label missing thresholds as TBD. Agree on values using university expectations, expected usage, technical constraints, and course requirements before treating them as acceptance thresholds.

**Current specification response:** `quality-attribute-scenarios.md` contains nine six-part scenarios and a pending-target table. `../requirements.md` and `../traceability-matrix.md` preserve the same TBD status.

**Review status:** Pending target definition.

### Finding F-03 — Concurrent Requests Can Cause Conflicting Locker Assignments

**Issue:** A simple availability check followed by a later reservation confirmation can allow two requests to compete for the last available locker unless assignment is protected against concurrent processing.

**Risk:** The same locker could be confirmed for multiple students for conflicting intervals, violating reservation consistency and potentially compromising student belongings.

**Recommendation:** Specify the business outcome independently of the implementation mechanism: under healthy service exactly one of two eligible students receives the last locker. Ensure that the assignment and confirmation process preserves this outcome under concurrent requests. Defer the exact transaction, locking, or database mechanism to the relevant design mission.

**Current specification response:** `business-rules.md` BR-06 and BR-07 and INV-01/INV-02; `quality-attribute-scenarios.md` QAS-01; Feature 4 of `../acceptance-criteria.md`; and FR-07 in `../traceability-matrix.md` cover this behavior.

**Review status:** Business requirement captured; implementation and concurrency evidence planned for later missions.

### Finding F-04 — Reservation Expiration Must Be Separate from Physical Locker Release

**Issue:** A reservation can reach its scheduled end while the locker still contains belongings. Treating reservation expiration as automatic locker release could make an occupied locker available to another student.

**Risk:** Students' belongings could be exposed to unauthorized access, and reservation/occupancy records could become inconsistent.

**Recommendation:** Store scheduled reservation end time separately from actual locker-release time. Keep occupied or unknown-occupancy lockers unavailable after expiration. Permit the original student limited retrieval access under the approved access process, without automatically extending the reservation. Require confirmation that the locker is empty before reassignment.

**Current specification response:** `business-rules.md` BR-10, BR-14, BR-15, BR-17 through BR-20, and BR-28; INV-04, INV-05, and INV-07; `../requirements.md` FR-11 and FR-17; Features 6 and 10; and QAS-03/QAS-08 capture this behavior. The prototype uses authorized inspection or controlled simulation. Production release evidence and retrieval enforcement remain open.

**Review status:** Business behavior captured; hardware/prototype enforcement method remains TBD.

### Finding F-05 — External Integration and Implementation Details Must Not Be Invented in Mission 00

**Issue:** The exact university identity provider, NFC reader, physical lock, occupancy sensor, credential exchange, and deployment design have not been confirmed.

**Risk:** Prematurely selecting specific hardware, identity protocols, service boundaries, or implementation mechanisms could create unsupported commitments and inconsistencies with later course missions.

**Recommendation:** Specify required outcomes and interfaces at the contract level where useful, mark provisional integration details clearly, and keep technology-specific decisions for their designated design and implementation missions. Distinguish the course technology stack from what has actually been implemented.

**Current specification response:** `../requirements.md` Sections 6, 12, and 14; `business-rules.md` Sections 8, 12, and 13; and `openapi.yaml` descriptions and `x-status: planned` markers state these limitations. The course stack is identified in `../../README.md` as a course direction, not as implemented infrastructure.

**Review status:** Planned for later development and integration stages.

## 6. Cross-Document Consistency Checks

| Check | Expected Consistency | Current Specification Result |
| :--- | :--- | :--- |
| No-show period | Thirty usable minutes, with verified interruptions and late evidence handled explicitly. | Revision 0.2 omitted the threshold from the API lifecycle note despite a previous alignment claim. Revision 0.3 records it. |
| QR fallback | Excluded from the initial version in SRS, BR, and AC. | Aligned. |
| Availability display | Count of available lockers only before assignment; assigned locker number shown after confirmation. | Aligned. |
| Automatic assignment | Student does not select a locker number; system assigns one. | Aligned in SRS, BR, AC, and OpenAPI request schema. |
| Reservation expiration | Does not prove actual locker release or permit occupied-locker reassignment. | Aligned in SRS, BR, AC, QAS, and API release contract. |
| NFC access | Primary initial access mechanism; QR is not a fallback in the initial scope. | Aligned; hardware/credential mechanism remains provisional. |
| Roles | Student, University Administrator, Locker Operator. | Canonical role names aligned across documents. |
| Occupancy vs operational status | Distinct concepts; unknown occupancy is not empty. | Aligned in BR, OpenAPI schemas, SRS glossary, and AC. |
| BR references | Every BR identifier resolves to the same rule in `business-rules.md`. | Aligned in `../traceability-matrix.md` and QAS references. |
| Implementation status | Draft API/specification does not imply code or tests exist. | All implementation and execution work remains Planned. |

## 7. Human Evaluation Worksheet

The project team should evaluate each finding and record a decision. A status of Pending means that AI assistance has not independently approved the finding or the resulting specification.

| Finding | Human Evaluation Question | Suggested Evidence | Human Decision | Reviewer Notes |
| :--- | :--- | :--- | :--- | :--- |
| F-01 | Are the 30-minute no-show rule and QR exclusion accurately recorded as project decisions? | SRS Section 4/14, BR-21/22, AC Feature 11. | Pending final document review | Pending |
| F-02 | Are the remaining TBD quality targets correctly left unresolved rather than assigned arbitrary values? | QAS pending-target table and SRS NFRs. | Pending target definition | Pending |
| F-03 | Does the stated concurrency outcome match the intended reservation behavior? | BR-06/07, INV-01/02, QAS-01, AC Feature 4. | Pending design/implementation validation | Pending |
| F-04 | Does the specification correctly protect occupied lockers after reservation expiration and require confirmed release? | BR-10/14/17–20/28, AC Features 6/10, QAS-03. | Pending hardware/process validation | Pending |
| F-05 | Are identity, NFC, hardware, occupancy sensing, and architecture decisions appropriately deferred? | SRS open questions, OpenAPI provisional descriptions, course mission plan. | Planned for later development stages | Pending |

### 7.1 Project Team Decisions

The project team agreed on the following decisions for Mission 00. These decisions are separate from sign-off on the full specification and from experimental evidence.

| Review topic | Team decision | Specification evidence |
| :--- | :--- | :--- |
| Prior occupant blocks handover | Reassign within the same location or cancel unavailable service without student fault. | BR-30, BR-31, US-13 |
| Grant versus unlock | Require actual confirmation, record incidents and handle failure automatically when safe. | BR-32, BR-33, US-07 |
| Duration policy | Students select 60–1,440 minutes (24 hours maximum) in 30-minute steps. Administrators may adjust future bounds within that range. | FR-04, FR-20, BR-03, US-03, US-14 |
| Booking horizon | Starts are permitted from now through seven days ahead, inclusive. | FR-19, BR-36, AC-03-04 |
| Lifecycle | Seven states, 30 usable minutes for first use, remaining allowance after recovery, and no adverse attribution of technical delay. | BR-21, BR-34, BR-40, business rules Section 9 |
| Traceability | Add scenario IDs, direct and reverse rule links and invariant coverage. | Traceability matrix Sections 4–7 |

### 7.2 Additional review findings

The reviewer found that rejecting every request could satisfy a weak contention test, that aggregate counts could not explain individual incidents, and that unknown occupancy lacked a safe retrieval path. AC-04-03, AC-12-04 and AC-06-06 specify the proposed outcomes. The instructor approved the research topic. The cancellation cutoff, overlapping-student policy, card recovery, reporting scope and supervised retrieval remain subject to final review.

### 7.3 Proposed repeat of the AI exercise

The [course exercise](https://advseproject.space-z.ai/#9) calls for an ambiguous brief followed by human critique. This new three-paragraph input is available if the original run cannot be recovered.

> A university offers lockers in several buildings. Students want to check whether space is available and reserve a locker for a period of time.
>
> Students should use their university cards to open lockers. Several people might request lockers at once, and some might return late.
>
> Staff should be able to check locker conditions and assist students with problems. Produce a complete specification with acceptance criteria for this service.

**Evidence pending.** Preserve the actual input, run date, unedited output, constraints and reviewer findings for any repeat. The reviewer should identify omissions, contradictions, ungrounded assumptions and invalid acceptance criteria, then record each decision and its supporting evidence. The brief above has no recorded run or human verdict. Do not backdate the exercise.

## 8. Limitations of the Review

- This review assesses the written Mission 00 specification; it does not prove that the proposed system works in practice.
- The normalized initial problem description in Section 3 is a reconstruction, not a verbatim record of an original prompt.
- The exact identity provider, NFC credential exchange, physical hardware, occupancy-confirmation mechanism, and retrieval-only enforcement mechanism remain unresolved.
- Numeric quality targets remain TBD until supported by university expectations or measured workload assumptions.
- Architecture decisions, implementation, automated tests, performance experiments, and hardware integration belong to later missions.

## 9. Document History and Review

| Version | Date | Changes | Status |
| :--- | :--- | :--- | :--- |
| 0.1 | 2026-12-27 | Initial AI-assisted specification review draft. | Superseded draft |
| 0.2 | 2026-12-28 | Consolidated findings, aligned cross-document decisions and identifiers, documented deferred decisions, and added human-evaluation worksheet. | Mission 00 Draft |
| 0.3 | 2026-12-28 | Recorded project team decisions, a repeatable exercise brief and remaining evidence gaps. | Pending final review |

**AI Assistance:** AI was used to identify ambiguity, gaps, consistency defects, and possible improvements. AI recommendations were checked against project team decisions and the current Mission 00 specification. AI output is not treated as approval.

**Human Review Status:** Pending final team review.<br>
**Reviewer:** Project Team<br>
**Review Date:** Pending  
**Review Notes:** Pending human evaluation.

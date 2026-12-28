# Acceptance Criteria

**Project:** University Locker Reservation and Smart Locker Management System  
**Document:** Acceptance Criteria  
**Version:** 0.3<br>
**Status:** Mission 00 revision for owner review<br>
**Last Updated:** 2026-12-28

---

## 1. Purpose

This document defines observable and testable acceptance criteria for the University Locker Reservation and Smart Locker Management System. Scenarios use Gherkin-style `Given / When / Then` statements and are linked to the functional requirements in `requirements.md`.

These scenarios describe expected behavior. They are not evidence that the functionality has already been implemented or tested. Implementation and execution status will be updated in later missions.

## 2. Scope

The acceptance criteria cover:

- Student authentication and role-based access.
- Location and count-only availability display.
- Reservation-duration selection.
- Automatic locker assignment and concurrent-request conflict handling.
- Student reservation history and cancellation requests.
- NFC-based locker access and post-expiration retrieval restrictions.
- Recording successful and unsuccessful access attempts.
- Locker and location administration, including operational status.
- Reservation expiration and early/late locker release.
- 30-minute no-show handling.
- Administrative reservation and usage information.

## 3. User stories and acceptance criteria

The 15 stories below contain 77 scenarios. Each AC tag is stable across revisions. The traceability matrix maps individual scenarios to requirements. Examples assume the initial policy unless otherwise specified.

### Feature 1: Student Access

**US-01** — As a Student, I want to sign in with my university identity so that only authorized functions are available.

**Related requirements and constraints:** FR-01

```gherkin
Feature: Student Access

  @AC-01-01
  Scenario: Authorized student accesses the reservation platform
    Given a student has a valid university identity
    When the student successfully authenticates through the configured identity process
    Then the system grants access to the student reservation functions

  @AC-01-02
  Scenario: Unauthenticated user attempts to access a protected function
    Given a user does not have a valid authenticated session
    When the user requests a protected function
    Then the system denies access

  @AC-01-03
  Scenario: Authenticated user has a non-student role
    Given a user is authenticated with a role other than Student
    When the user requests a student-only reservation function
    Then the system denies the student-only operation
```

### Feature 2: Locker Location and Availability

**US-02** — As a Student, I want to see capacity for an interval so that I can choose a suitable location.

**Related requirements and constraints:** FR-02, FR-03, FR-19

```gherkin
Feature: Locker Location and Availability

  @AC-02-01
  Scenario: Student views available university locations
    Given the system contains active university locker locations
    When an authenticated student requests the list of locations
    Then the system displays the locations available for student use

  @AC-02-02
  Scenario: Student views available locker capacity for a selected interval
    Given operational lockers exist at a selected university location
    When the student requests availability for a valid time interval
    Then the system displays the number of lockers available for that location and interval
    And the system does not display individual locker numbers for student selection

  @AC-02-03
  Scenario: No locker is available for the requested interval
    Given no locker at the selected location is eligible for the requested interval
    When the student requests availability
    Then the system reports that zero lockers are available

  @AC-02-04
  Scenario: Occupied or operationally ineligible lockers are excluded from availability
    Given a locker is occupied, has unknown occupancy, is inactive, or is under maintenance
    When the student requests availability for an interval that would otherwise use that locker
    Then the system does not include that locker in the available capacity count

  @AC-02-05
  Scenario Outline: Holiday bookings respect operating hours
    Given a holiday interval with capacity and a site that is <schedule>
    When a student submits an otherwise eligible booking
    Then the request is <outcome>

    Examples:
      | schedule | outcome |
      | open | confirmed |
      | closed | rejected |

  @AC-02-06
  Scenario: Adjacent bookings still require handover
    Given an empty locker was booked for 08:00 to 10:00 and 10:00 to 12:00
    When the first occupant has not released it at 10:00
    Then the second student cannot open it and replacement handling starts
```

### Feature 3: Reservation Duration

**US-03** — As a Student, I want to select a permitted duration so that I know when to return.

**Related requirements and constraints:** FR-04, FR-19, FR-20

```gherkin
Feature: Reservation Duration

  @AC-03-01
  Scenario Outline: Accept durations within the initial policy
    Given the full policy range of 60 to 1440 minutes in 30-minute steps and an eligible locker
    When a student requests <minutes> minutes
    Then the scheduled end is <minutes> minutes after the start

    Examples:
      | minutes |
      | 60 |
      | 90 |
      | 1440 |

  @AC-03-02
  Scenario Outline: Reject invalid durations under the initial policy
    Given the full policy range of 60 to 1440 minutes in 30-minute steps
    When a student requests <minutes> minutes
    Then the system rejects the request with RESERVATION_DURATION_OUT_OF_POLICY

    Examples:
      | minutes |
      | 30 |
      | 45 |
      | 75 |
      | 1470 |

  @AC-03-03
  Scenario Outline: Incomplete or invalid active policy blocks new bookings
    Given the stored reservation policy <defect>
    When a student submits an otherwise valid 90-minute reservation request
    Then the system returns HTTP 500 with RESERVATION_POLICY_UNAVAILABLE
    And it does not apply fallback limits, create a reservation or assign a locker
    And existing reservations remain unchanged

    Examples:
      | defect |
      | lacks a maximum duration |
      | has a minimum of 120 minutes and a maximum of 90 minutes |
      | specifies a 15-minute step |

  @AC-03-04
  Scenario Outline: The seven-day horizon is inclusive
    Given all other conditions are met at a fixed time T
    When a student requests a reservation starting at <start>
    Then the booking is <outcome>

    Examples:
      | start | outcome |
      | T minus 1 second | rejected |
      | T | confirmed |
      | T plus 7 days | confirmed |
      | T plus 7 days and 1 second | rejected |
```

### Feature 4: Automatic Locker Assignment

**US-04** — As a Student, I want to receive one confirmed locker number so that I can use a locker without a conflicting claim.

**Related requirements and constraints:** FR-05, FR-06, FR-07, BC-01

```gherkin
Feature: Automatic Locker Assignment

  @AC-04-01
  Scenario: System assigns an eligible locker
    Given an authenticated student submits a valid reservation request
    And at least one locker is eligible for the requested location and interval
    When the system confirms the reservation
    Then the system automatically assigns one eligible locker
    And stores the assigned locker with the reservation
    And displays the assigned locker number to the student

  @AC-04-02
  Scenario: Student cannot choose a locker number
    Given an authenticated student is creating a reservation
    When the student submits a requested locker number as a preferred assignment
    Then the system rejects the request without making an assignment

  @AC-04-03
  Scenario: Two students request the last available locker concurrently
    Given only one eligible locker is available for the requested interval
    When two eligible students concurrently submit valid conflicting requests under healthy service
    Then exactly one request is confirmed for that locker
    And the other request is rejected because the capacity is no longer available
    And the locker is associated with only one conflicting confirmed reservation

  @AC-04-04
  Scenario: System does not assign a locker that is already reserved for an overlapping interval
    Given a locker has a confirmed reservation for a time interval
    When another student requests a reservation that overlaps that interval
    Then the system does not assign that locker to the second reservation
    And the system may assign another eligible locker if one is available

  @AC-04-05
  Scenario: No charge for service
    Given an eligible student and locker
    When the booking succeeds
    Then no payment is requested and no debt is created

  @AC-04-06
  Scenario: Booking retries are safe
    Given a booking succeeded but the response was lost
    When the same student repeats the same request with the same retry key
    Then the original reservation is returned without a new assignment
    And changed content under that key is rejected

  @AC-04-07
  Scenario: One student submits overlapping requests at two sites
    Given two locations have capacity
    When one student submits simultaneous overlapping requests across them
    Then exactly one is confirmed under healthy service

  @AC-04-08
  Scenario: Multiple eligible lockers under contention
    Given 200 independent eligible students and 50 equivalent eligible lockers for one interval
    When all students submit concurrent requests under healthy service
    Then 50 distinct assignments succeed and 150 requests are rejected for conflict
    And no locker has two conflicting reservations
```

### Feature 5: Reservation Management

**US-05** — As a Student, I want to review and cancel my own future bookings so that unused capacity can be released.

**Related requirements and constraints:** FR-08, FR-09

```gherkin
Feature: Reservation Management

  @AC-05-01
  Scenario: Student views their current reservations
    Given an authenticated student has current reservations
    When the student requests their reservation list
    Then the system displays only reservations associated with that student

  @AC-05-02
  Scenario: Student views their reservation history
    Given an authenticated student has previous reservations
    When the student requests their reservation history
    Then the system displays the student's permitted historical reservation records

  @AC-05-03
  Scenario Outline: Voluntary cancellation ends at the scheduled start
    Given a student owns an unused reservation starting at 08:00:00
    When that student requests cancellation at <time>
    Then the request is <outcome>

    Examples:
      | time | outcome |
      | 07:59:59 | accepted |
      | 08:00:00 | rejected |
      | 08:00:01 | rejected |

  @AC-05-04
  Scenario: Student attempts to cancel another student's reservation
    Given a reservation belongs to another student
    When the authenticated student attempts to cancel that reservation
    Then the system rejects the request
    And does not modify the other student's reservation

  @AC-05-05
  Scenario: Cancelled reservation has an occupied or unconfirmed-empty locker
    Given a reservation is cancelled
    And the assigned locker is occupied or its empty state has not been confirmed
    When the system processes the cancellation
    Then the locker remains unavailable for new assignment

  @AC-05-06
  Scenario: No direct extension
    Given a student has a confirmed reservation
    When the student attempts to extend it
    Then the original end time remains unchanged
```

### Feature 6: NFC-Based Locker Access

**US-06** — As a Student, I want to use my registered card at my assigned locker so that my belongings remain protected.

**Related requirements and constraints:** FR-10, FR-11, FR-21, FR-22, FR-24

```gherkin
Feature: NFC-Based Locker Access

  @AC-06-01
  Scenario: Student accesses their assigned locker with a valid NFC card
    Given a student has a valid reservation for an assigned locker
    And the presented NFC card is registered to that student
    And the access request satisfies the permitted access conditions
    When the student presents the NFC card at the assigned locker
    Then the system authorizes access to that locker
    And the grant alone does not activate the reservation

  @AC-06-02
  Scenario: Student attempts to access a locker without a valid reservation
    Given a student has no valid reservation authorizing access to the requested locker
    When the student presents an NFC card
    Then the system denies access

  @AC-06-03
  Scenario: Student attempts to access another student's locker
    Given a locker is assigned to another student
    When the student presents their own NFC card at that locker
    Then the system denies access to that locker

  @AC-06-04
  Scenario: Student retrieves belongings after reservation expiration
    Given a student's reservation has reached its scheduled end time
    And the assigned locker still holds their belongings and supervised retrieval is authorized
    When the original student presents their registered NFC card
    Then the system allows only the access permitted for retrieval of belongings
    And the system does not extend the reservation automatically
    And the original reservation end time remains unchanged

  @AC-06-05
  Scenario: Different student attempts to access an expired but occupied locker
    Given a locker remains occupied after the original reservation expires
    When another student presents an NFC card
    Then the system denies access to that locker

  @AC-06-06
  Scenario: Unknown occupancy requires inspection
    Given the assigned locker has unknown occupancy after reservation expiry
    When the previous owner requests retrieval
    Then automatic access is denied and the request is referred for inspection

  @AC-06-07
  Scenario: Release terminates access
    Given release was confirmed
    When the former owner presents a card for the completed reservation
    Then access is denied
```

### Feature 7: Locker Access Event Recording

**US-07** — As a Locker Operator, I want to distinguish a grant from an actual unlock so that I can diagnose failures.

**Related requirements and constraints:** FR-12, FR-21

```gherkin
Feature: Locker Access Event Recording

  @AC-07-01
  Scenario: Successful access attempt is recorded
    Given a student submits an access request that satisfies the authorization rules
    When the grant is followed by a verified successful unlock
    Then the system records a successful access event
    And associates the event with the locker and related reservation when available

  @AC-07-02
  Scenario: Unsuccessful access attempt is recorded
    Given a student submits an access request that does not satisfy the authorization rules
    When the system denies access
    Then the system records an unsuccessful access event
    And records the denial reason or decision code

  @AC-07-03
  Scenario: Sensitive NFC credential data is protected
    Given an NFC access attempt is processed
    When the system writes the access event to its ordinary audit record
    Then the system does not store raw sensitive NFC credential data in that record

  @AC-07-04
  Scenario: A grant does not prove a physical unlock
    Given an authorized first command has been issued
    When the trusted device reports a mechanical failure
    Then the reservation enters PENDING_RESOLUTION and an incident is recorded

  @AC-07-05
  Scenario: An uncertain command is reconciled once
    Given an unlock command times out
    When the system records UNKNOWN and later receives duplicate valid outcomes
    Then one outcome takes effect and stale reports cannot alter a newer assignment
```

### Feature 8: Locker Administration

**US-08** — As a Locker Operator, I want to isolate faulty equipment so that students receive usable lockers.

**Related requirements and constraints:** FR-13, FR-15, FR-21

```gherkin
Feature: Locker Administration

  @AC-08-01
  Scenario: Authorized administrator registers a locker
    Given a University Administrator has permission to manage lockers
    When the administrator registers a new locker at a valid location
    Then the system stores the locker record

  @AC-08-02
  Scenario: Authorized personnel updates locker information
    Given a locker is registered
    And the actor has permission to update that locker
    When the actor updates permitted locker information
    Then the system saves the changes

  @AC-08-03
  Scenario: Authorized personnel deactivates a locker
    Given a locker is registered
    And the actor has permission to manage its operational status
    When the actor marks the locker as inactive
    Then the system prevents the locker from being assigned to new reservations

  @AC-08-04
  Scenario: Locker is marked under maintenance
    Given a locker is registered
    And a Locker Operator or University Administrator has the required permission
    When the actor marks the locker as under maintenance
    Then the system updates its operational status
    And excludes the locker from new reservation assignments

  @AC-08-05
  Scenario: Occupied locker is marked unavailable
    Given a locker contains belongings or its empty state is unknown
    When an authorized actor changes its operational status
    Then the status change does not make the locker available for reassignment

  @AC-08-06
  Scenario: A lock fails during use
    Given an ACTIVE reservation protects belongings
    When the lock fails before the scheduled end
    Then the reservation stays ACTIVE and an operator is notified
    And the locker is blocked from new assignments
```

### Feature 9: Location Administration

**US-09** — As a University Administrator, I want to manage locations so that students see only available sites.

**Related requirements and constraints:** FR-14

```gherkin
Feature: Location Administration

  @AC-09-01
  Scenario: Authorized administrator registers a university location
    Given a University Administrator has permission to manage locations
    When the administrator creates a new university locker location
    Then the system stores the location information

  @AC-09-02
  Scenario: Authorized administrator updates a university location
    Given a university locker location already exists
    And the administrator has permission to update it
    When the administrator deactivates the location
    Then the system saves the change and flags affected reservations for review

  @AC-09-03
  Scenario: Student cannot modify a university location
    Given a student is authenticated
    When the student attempts to modify a locker location
    Then the system denies the operation
```

### Feature 10: Reservation Expiration and Early/Late Returns

**US-10** — As a Student, I want to have my actual return recorded so that the university can distinguish early and delayed returns.

**Related requirements and constraints:** FR-03, FR-16, FR-17, BC-01

```gherkin
Feature: Reservation Expiration and Early/Late Returns

  @AC-10-01
  Scenario: Reservation reaches its scheduled end time
    Given an ACTIVE reservation has no confirmed release
    When its scheduled end time is reached
    Then the system identifies the reservation as expired
    And preserves the scheduled reservation end time
    And does not assume that the locker is empty

  @AC-10-02
  Scenario: Student releases a locker before the scheduled end time
    Given a student has an active reservation
    And the locker is confirmed empty and released before the scheduled end time
    When the system records the release
    Then the system records the actual release time
    And completes the reservation
    And makes the locker eligible for future reservations if its operational status permits

  @AC-10-03
  Scenario: Student releases a locker after the scheduled end time
    Given a reservation has expired
    And the locker remained unavailable pending release confirmation
    When the locker is confirmed empty and released
    Then the system records the actual locker-release time
    And calculates the late-return duration
    And stores the late-return information for potential future penalty calculation
    And does not automatically charge the student

  @AC-10-04
  Scenario: Locker is still occupied after reservation expiration
    Given a reservation has expired
    And the locker still contains belongings
    When the system processes availability for a new reservation
    Then the system excludes that locker from available capacity
    And does not assign it to another student

  @AC-10-05
  Scenario: Locker occupancy is unknown after reservation expiration
    Given a reservation has expired
    And the system cannot confirm whether the locker is empty
    When the system processes availability for a new reservation
    Then the system treats the locker as unavailable for reassignment

  @AC-10-06
  Scenario: Release exactly at the end
    Given an active reservation ends at 10:00
    When release is confirmed at exactly 10:00
    Then the reservation is COMPLETED with ON_TIME_RETURN and zero delay

  @AC-10-07
  Scenario: Only trusted release is effective
    Given the student requests release and closes the door
    When trusted confirmation has not arrived
    Then the locker stays unavailable
    And a subsequent valid confirmation replayed twice stores one release time

  @AC-10-08
  Scenario: Equipment fault causes a late release
    Given an incident prevents release until 10:15 for a 10:00 end
    When an authorized operator confirms the technical cause and release
    Then 15 minutes of delay are recorded without adverse student attribution
```

### Feature 11: No-Show Handling

**US-11** — As a Student, I want to have only usable time count toward attendance so that equipment failures do not count against me.

**Related requirements and constraints:** FR-16, FR-21

```gherkin
Feature: No-Show Handling

  @AC-11-01
  Scenario: No unlock within the 30-minute usable allowance
    Given a reservation is confirmed
    And its scheduled start time has passed
    And no successful NFC unlock has been recorded for the assigned locker
    And there are no unresolved device reports or interruptions
    When the 30-minute usable deadline has passed
    Then the system marks the reservation as NO_SHOW
    And the cancellation retains NO_SHOW as its terminal state
    And records exactly one no-show event with its event time and reason

  @AC-11-02
  Scenario: No-show locker is confirmed empty
    Given a reservation is marked as NO_SHOW
    And the assigned locker is confirmed empty and released
    And the locker is operationally eligible
    When the system processes locker availability
    Then the locker may be included in the available capacity for future intervals

  @AC-11-03
  Scenario: No-show locker is occupied or has unknown occupancy
    Given a reservation is marked as NO_SHOW
    And the assigned locker is occupied or its empty state is unknown
    When the system processes locker availability
    Then the locker remains unavailable for reassignment
    And occupied-locker protection takes precedence over no-show release

  @AC-11-04
  Scenario Outline: The first-use deadline is inclusive
    Given a confirmed reservation from 08:00 to 09:00 without interruptions
    When the first NFC attempt occurs at <time> with immediate device feedback
    Then the result is <outcome>

    Examples:
      | time | outcome |
      | 08:29:59 | ACTIVE |
      | 08:30:00 | ACTIVE |
      | 08:30:01 | NO_SHOW with access denied |

  @AC-11-05
  Scenario: The clock resumes after recovery
    Given a reservation starts at 08:00 and service is blocked from 08:20
    When service is restored and communicated at 08:35
    Then the first-use deadline is 08:45 and endAt is unchanged

  @AC-11-06
  Scenario: Delayed evidence of timely use
    Given an authorized command is unresolved at the deadline
    When a trusted report arrives later proving a timely successful unlock
    Then no no-show is recorded and lifecycle events are applied in occurrence order

  @AC-11-07
  Scenario: First use ends attendance processing
    Given a verified timely first unlock has activated the reservation
    When the attendance deadline passes
    Then no no-show event is created
```

### Feature 12: Administrative Reservation and Usage Information

**US-12** — As a University Administrator, I want to review scoped reports so that I can investigate service problems.

**Related requirements and constraints:** FR-18, FR-23

```gherkin
Feature: Administrative Reservation and Usage Information

  @AC-12-01
  Scenario: Authorized administrator views permitted reservation information
    Given a University Administrator is authenticated
    And the administrator has permission to view the requested records
    When the administrator requests reservation or usage information
    Then the administrator sees only permitted aggregates for bookings, technical cancellations, no-shows and returns

  @AC-12-02
  Scenario: Authorized Locker Operator views operational information
    Given a Locker Operator is authenticated
    And the operator has permission to view the requested operational records
    When the operator requests locker or usage information
    Then the system displays only operational records for assigned locations
    And access to other locations is denied

  @AC-12-03
  Scenario: Student attempts to view administrative reports
    Given a student is authenticated
    When the student attempts to access administrative reservation or usage reports
    Then the system denies access

  @AC-12-04
  Scenario: Sensitive event reads are audited
    Given an authorized reviewer has a limited location scope
    When the reviewer filters events by location and interval
    Then only permitted matching records are returned and the read is recorded
```

### Feature 13: Safe Locker Replacement

**US-13** — As a Student, I want to receive a safe replacement at the same location so that I can use my remaining reservation.

**Related requirements and constraints:** FR-05, FR-07, FR-16, FR-22

```gherkin
Feature: Safe Locker Replacement

  @AC-13-01
  Scenario: Replace a blocked assignment
    Given the previous occupant has not released the assigned locker
    When a suitable same-site alternative covers the remaining interval
    Then the new number is communicated and the obsolete entitlement is revoked
    And the previous occupant retains supervised retrieval rights

  @AC-13-02
  Scenario: No eligible replacement
    Given service is blocked before use and non-use is certain
    When no same-site locker covers the remaining interval
    Then the booking is CANCELLED for service failure with no adverse student record

  @AC-13-03
  Scenario: Concurrent replacement attempts
    Given two unused bookings require the last alternative for the same interval
    When both replacement checks run under healthy service
    Then one replacement succeeds and the other booking is cancelled without student fault

  @AC-13-04
  Scenario: Uncertain first use protects custody
    Given an authorized unlock may have succeeded but its result is unknown
    When replacement is evaluated
    Then the booking stays PENDING_RESOLUTION without automatic reassignment
    And ordinary access ends at endAt even if investigation is incomplete

  @AC-13-05
  Scenario Outline: Recovery respects the original end
    Given confirmed non-use and an interruption starting 20 minutes into a one-hour booking
    When service is <recovery>
    Then the reservation is <status> with <remaining>
    And the original end remains unchanged and no adverse record is created

    Examples:
      | recovery | status | remaining |
      | restored and communicated ten minutes later | CONFIRMED | ten usable minutes left |
      | unavailable through the scheduled end | CANCELLED | a service cancellation reason |
```

### Feature 14: Reservation Policy Management

**US-14** — As a University Administrator, I want to adjust duration limits so that new rules apply without disrupting existing bookings.

**Related requirements and constraints:** FR-20

```gherkin
Feature: Reservation Policy Management

  @AC-14-01
  Scenario: Changes are prospective
    Given an existing booking was made under a valid older policy
    When a University Administrator raises the minimum from 60 to 90 minutes
    Then a new 60-minute request is rejected and the existing booking is unchanged

  @AC-14-02
  Scenario Outline: Reject invalid policy bounds
    Given a University Administrator and a valid current policy
    When the administrator sets the bounds to <minimum> and <maximum> minutes
    Then the system rejects the update and retains the original policy version

    Examples:
      | minimum | maximum |
      | 30 | 1440 |
      | 120 | 90 |
      | 75 | 1440 |
      | 60 | 1450 |
      | 60 | 1470 |

  @AC-14-03
  Scenario: Policy management is restricted
    Given the actor has only a Student or Locker Operator role
    When the actor attempts to change duration bounds
    Then the change is denied and authorized changes remain auditable
```

### Feature 15: Card Recovery

**US-15** — As a Student, I want to deactivate a missing card so that I can recover my belongings safely.

**Related requirements and constraints:** FR-10, FR-11, FR-24

```gherkin
Feature: Card Recovery

  @AC-15-01
  Scenario: Replacement invalidates the previous credential
    Given a student reports a missing card and verifies identity
    When a replacement is bound to the same student
    Then the old credential is denied and the new card remains subject to reservation checks

  @AC-15-02
  Scenario: Emergency recovery requires evidence
    Given a student cannot present a working card
    When an authorized operator handles retrieval
    Then identity and entitlement must be verified before access and the result is logged
```

## 4. General Acceptance Conditions

The initial system behavior is acceptable when the implemented scope demonstrates all of the following:

- Students see an availability count, not a pre-assignment list of selectable locker numbers.
- Students cannot choose the locker number; the system assigns it automatically.
- Conflicting assignments are prevented, including when requests arrive concurrently.
- Operationally ineligible, occupied, or not-confirmed-empty lockers are excluded from new assignments.
- Students can access only their own assigned lockers under the applicable access rules.
- An expired reservation does not automatically release a locker that may still contain belongings.
- Actual locker release is confirmed and recorded separately from reservation expiration.
- Successful and unsuccessful access attempts are recorded without logging raw sensitive NFC credentials.
- No-show detection uses 30 minutes of usable time and does not override occupied-locker protection.
- Administrative functions are limited by role.
- Initial locker usage remains free; late-return data is recorded without automatic payment or penalty collection.

These conditions are acceptance expectations for implementation and testing. They are not a claim that the system is currently implemented or verified.

## 5. Scope for review

Apply FR-04, FR-19 and FR-20 in the [requirements](requirements.md) and review the remaining proposals in Section 14. Production devices, evidence timing tolerance, identity integration, operating schedules and numeric quality targets await confirmation. A simulator can supply trusted events in a controlled prototype only.

## 6. Traceability

Every feature is linked to the functional requirements in `requirements.md`. The authoritative cross-artifact mapping, including business rules, API operations, quality scenarios, and future implementation/testing references, is maintained in `traceability-matrix.md`.

## 7. Document History and Review

| Version | Date | Changes | Status |
| :--- | :--- | :--- | :--- |
| 0.1 | 2026-12-25 | Initial Gherkin acceptance criteria. | Superseded draft |
| 0.2 | 2026-12-28 | Corrected count-only availability, role names, 30-minute no-show behavior, occupied-locker safeguards, release confirmation, and FR mapping. | Mission 00 Draft |
| 0.3 | 2026-12-28 | Introduced 15 user stories and 77 stable scenario identifiers, including handover, deadlines, retry and role tests. | Pending final review |

**AI Assistance:** AI assistance was used to prepare and cross-check these scenarios against the requirements and business rules.

**Human Review Status:** Pending project-owner approval.  
**Reviewer:** Project Owner  
**Review Date:** Pending

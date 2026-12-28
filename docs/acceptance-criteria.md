# Acceptance Criteria

**Project:** University Locker Reservation and Smart Locker Management System  
**Document:** Acceptance Criteria  
**Version:** 0.2  
**Status:** Mission 00 Draft — Prepared for Project Owner Review  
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

## 3. Acceptance Criteria

### Feature 1: Student Access

**Related Requirements:** FR-01

```gherkin
Feature: Student Access

  Scenario: Authorized student accesses the reservation platform
    Given a student has a valid university identity
    When the student successfully authenticates through the configured identity process
    Then the system grants access to the student reservation functions

  Scenario: Unauthenticated user attempts to access a protected function
    Given a user does not have a valid authenticated session
    When the user requests a protected function
    Then the system denies access

  Scenario: Authenticated user has a non-student role
    Given a user is authenticated with a role other than Student
    When the user requests a student-only reservation function
    Then the system applies the permissions associated with that user's role
```

### Feature 2: Locker Location and Availability

**Related Requirements:** FR-02, FR-03

```gherkin
Feature: Locker Location and Availability

  Scenario: Student views available university locations
    Given the system contains active university locker locations
    When an authenticated student requests the list of locations
    Then the system displays the locations available for student use

  Scenario: Student views available locker capacity for a selected interval
    Given operational lockers exist at a selected university location
    When the student requests availability for a valid time interval
    Then the system displays the number of lockers available for that location and interval
    And the system does not display individual locker numbers for student selection

  Scenario: No locker is available for the requested interval
    Given no locker at the selected location is eligible for the requested interval
    When the student requests availability
    Then the system reports that zero lockers are available

  Scenario: Occupied or operationally ineligible lockers are excluded from availability
    Given a locker is occupied, has unknown occupancy, is inactive, or is under maintenance
    When the student requests availability for an interval that would otherwise use that locker
    Then the system does not include that locker in the available capacity count
```

### Feature 3: Reservation Duration

**Related Requirements:** FR-04

```gherkin
Feature: Reservation Duration

  Scenario: Student requests a duration allowed by the configured policy
    Given an authenticated student is creating a reservation
    And the requested duration is within the configured minimum and maximum limits
    When the student submits the reservation request
    Then the system uses the requested duration to determine the scheduled reservation end time

  Scenario: Student requests a duration outside the configured policy
    Given an authenticated student is creating a reservation
    When the student submits a duration below the minimum or above the maximum policy limit
    Then the system rejects the request
    And returns a clear duration-validation result

  Scenario: Reservation duration limits have not been configured
    Given the reservation-duration policy is not configured
    When a student submits a reservation request
    Then the system does not silently assume an arbitrary minimum or maximum duration
    And the request is handled as a configuration or validation issue
```

### Feature 4: Automatic Locker Assignment

**Related Requirements:** FR-05, FR-06, FR-07

```gherkin
Feature: Automatic Locker Assignment

  Scenario: System assigns an eligible locker
    Given an authenticated student submits a valid reservation request
    And at least one locker is eligible for the requested location and interval
    When the system confirms the reservation
    Then the system automatically assigns one eligible locker
    And stores the assigned locker with the reservation
    And displays the assigned locker number to the student

  Scenario: Student cannot choose a locker number
    Given an authenticated student is creating a reservation
    When the student submits a requested locker number as a preferred assignment
    Then the system does not accept that value as a locker-selection instruction
    And the system remains responsible for assigning the locker

  Scenario: Two students request the last available locker concurrently
    Given only one eligible locker is available for the requested interval
    When two students submit conflicting reservation requests at nearly the same time
    Then no more than one request is confirmed for that locker
    And the other request is rejected because the capacity is no longer available
    And the locker is associated with only one conflicting confirmed reservation

  Scenario: System does not assign a locker that is already reserved for an overlapping interval
    Given a locker has a confirmed reservation for a time interval
    When another student requests a reservation that overlaps that interval
    Then the system does not assign that locker to the second reservation
    And the system may assign another eligible locker if one is available
```

### Feature 5: Reservation Management

**Related Requirements:** FR-08, FR-09

```gherkin
Feature: Reservation Management

  Scenario: Student views their current reservations
    Given an authenticated student has current reservations
    When the student requests their reservation list
    Then the system displays only reservations associated with that student

  Scenario: Student views their reservation history
    Given an authenticated student has previous reservations
    When the student requests their reservation history
    Then the system displays the student's permitted historical reservation records

  Scenario: Student requests cancellation of their own reservation
    Given an authenticated student has a reservation that belongs to them
    When the student requests cancellation
    Then the system evaluates the request under the configured cancellation policy
    And accepts or rejects the request according to that policy

  Scenario: Student attempts to cancel another student's reservation
    Given a reservation belongs to another student
    When the authenticated student attempts to cancel that reservation
    Then the system rejects the request
    And does not modify the other student's reservation

  Scenario: Cancelled reservation has an occupied or unconfirmed-empty locker
    Given a reservation is cancelled
    And the assigned locker is occupied or its empty state has not been confirmed
    When the system processes the cancellation
    Then the locker remains unavailable for new assignment
```

### Feature 6: NFC-Based Locker Access

**Related Requirements:** FR-10, FR-11

```gherkin
Feature: NFC-Based Locker Access

  Scenario: Student accesses their assigned locker with a valid NFC card
    Given a student has a valid reservation for an assigned locker
    And the presented NFC card is registered to that student
    And the access request satisfies the permitted access conditions
    When the student presents the NFC card at the assigned locker
    Then the system authorizes access to that locker

  Scenario: Student attempts to access a locker without a valid reservation
    Given a student has no valid reservation authorizing access to the requested locker
    When the student presents an NFC card
    Then the system denies access

  Scenario: Student attempts to access another student's locker
    Given a locker is assigned to another student
    When the student presents their own NFC card at that locker
    Then the system denies access to that locker

  Scenario: Student retrieves belongings after reservation expiration
    Given a student's reservation has reached its scheduled end time
    And the assigned locker has not been confirmed empty and released
    When the original student presents their registered NFC card
    Then the system allows only the access permitted for retrieval of belongings
    And the system does not extend the reservation automatically
    And the original reservation end time remains unchanged

  Scenario: Different student attempts to access an expired but occupied locker
    Given a locker remains occupied after the original reservation expires
    When another student presents an NFC card
    Then the system denies access to that locker
```

### Feature 7: Locker Access Event Recording

**Related Requirements:** FR-12

```gherkin
Feature: Locker Access Event Recording

  Scenario: Successful access attempt is recorded
    Given a student submits an access request that satisfies the authorization rules
    When the locker access is granted
    Then the system records a successful access event
    And associates the event with the locker and related reservation when available

  Scenario: Unsuccessful access attempt is recorded
    Given a student submits an access request that does not satisfy the authorization rules
    When the system denies access
    Then the system records an unsuccessful access event
    And records the denial reason or decision code when available

  Scenario: Sensitive NFC credential data is protected
    Given an NFC access attempt is processed
    When the system writes the access event to its ordinary audit record
    Then the system does not store raw sensitive NFC credential data in that record
```

### Feature 8: Locker Administration

**Related Requirements:** FR-13, FR-15

```gherkin
Feature: Locker Administration

  Scenario: Authorized administrator registers a locker
    Given a University Administrator has permission to manage lockers
    When the administrator registers a new locker at a valid location
    Then the system stores the locker record

  Scenario: Authorized personnel updates locker information
    Given a locker is registered
    And the actor has permission to update that locker
    When the actor updates permitted locker information
    Then the system saves the changes

  Scenario: Authorized personnel deactivates a locker
    Given a locker is registered
    And the actor has permission to manage its operational status
    When the actor marks the locker as inactive
    Then the system prevents the locker from being assigned to new reservations

  Scenario: Locker is marked under maintenance
    Given a locker is registered
    And a Locker Operator or University Administrator has the required permission
    When the actor marks the locker as under maintenance
    Then the system updates its operational status
    And excludes the locker from new reservation assignments

  Scenario: Occupied locker is marked unavailable
    Given a locker contains belongings or its empty state is unknown
    When an authorized actor changes its operational status
    Then the status change does not make the locker available for reassignment
```

### Feature 9: Location Administration

**Related Requirements:** FR-14

```gherkin
Feature: Location Administration

  Scenario: Authorized administrator registers a university location
    Given a University Administrator has permission to manage locations
    When the administrator creates a new university locker location
    Then the system stores the location information

  Scenario: Authorized administrator updates a university location
    Given a university locker location already exists
    And the administrator has permission to update it
    When the administrator changes permitted location information
    Then the system saves the updated information

  Scenario: Student cannot modify a university location
    Given a student is authenticated
    When the student attempts to modify a locker location
    Then the system denies the operation
```

### Feature 10: Reservation Expiration and Early/Late Returns

**Related Requirements:** FR-16, FR-17

```gherkin
Feature: Reservation Expiration and Early or Late Returns

  Scenario: Reservation reaches its scheduled end time
    Given a reservation has not been completed or cancelled
    When its scheduled end time is reached
    Then the system identifies the reservation as expired
    And preserves the scheduled reservation end time
    And does not assume that the locker is empty

  Scenario: Student releases a locker before the scheduled end time
    Given a student has an active reservation
    And the locker is confirmed empty and released before the scheduled end time
    When the system records the release
    Then the system records the actual release time
    And completes the reservation
    And makes the locker eligible for future reservations if its operational status permits

  Scenario: Student releases a locker after the scheduled end time
    Given a reservation has expired
    And the locker remained unavailable pending release confirmation
    When the locker is confirmed empty and released
    Then the system records the actual locker-release time
    And calculates the late-return duration
    And stores the late-return information for potential future penalty calculation
    And does not automatically charge the student

  Scenario: Locker is still occupied after reservation expiration
    Given a reservation has expired
    And the locker still contains belongings
    When the system processes availability for a new reservation
    Then the system excludes that locker from available capacity
    And does not assign it to another student

  Scenario: Locker occupancy is unknown after reservation expiration
    Given a reservation has expired
    And the system cannot confirm whether the locker is empty
    When the system processes availability for a new reservation
    Then the system treats the locker as unavailable for reassignment
```

### Feature 11: No-Show Handling

**Related Requirements:** FR-16

```gherkin
Feature: No-Show Handling

  Scenario: Reservation is cancelled because the student does not unlock the locker within 30 minutes
    Given a reservation is confirmed
    And its scheduled start time has passed
    And no successful NFC unlock has been recorded for the assigned locker
    When 30 minutes have elapsed after the scheduled start time
    Then the system marks the reservation as NO_SHOW
    And cancels the reservation
    And records the no-show event with its event time and reason

  Scenario: No-show locker is confirmed empty
    Given a reservation is marked as NO_SHOW
    And the assigned locker is confirmed empty
    And the locker is operationally eligible
    When the system processes locker availability
    Then the locker may be included in the available capacity for future intervals

  Scenario: No-show locker is occupied or has unknown occupancy
    Given a reservation is marked as NO_SHOW
    And the assigned locker is occupied or its empty state is unknown
    When the system processes locker availability
    Then the locker remains unavailable for reassignment
    And occupied-locker protection takes precedence over no-show release
```

### Feature 12: Administrative Reservation and Usage Information

**Related Requirements:** FR-18

```gherkin
Feature: Administrative Reservation and Usage Information

  Scenario: Authorized administrator views permitted reservation information
    Given a University Administrator is authenticated
    And the administrator has permission to view the requested records
    When the administrator requests reservation or usage information
    Then the system displays the records permitted by that role

  Scenario: Authorized Locker Operator views operational information
    Given a Locker Operator is authenticated
    And the operator has permission to view the requested operational records
    When the operator requests locker or usage information
    Then the system displays only the records permitted by that role

  Scenario: Student attempts to view administrative reports
    Given a student is authenticated
    When the student attempts to access administrative reservation or usage reports
    Then the system denies access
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
- No-show detection uses the approved 30-minute threshold and does not override occupied-locker protection.
- Administrative functions are limited by role.
- Initial locker usage remains free; late-return data is recorded without automatic payment or penalty collection.

These conditions are acceptance expectations for implementation and testing. They are not a claim that the system is currently implemented or verified.

## 5. Assumptions and Pending Clarifications

The following details remain open and may require updates to the scenarios when approved:

- Minimum and maximum reservation durations.
- Whether one student may hold multiple active or overlapping reservations.
- Detailed cancellation conditions and time limits.
- Reservation-extension policy.
- The interaction between a reservation shorter than 30 minutes and the 30-minute no-show window.
- Procedures for lost, damaged, or replaced NFC cards.
- University identity-provider and NFC hardware integration details.
- The trusted method for confirming that a locker is empty and released.
- The exact implementation of retrieval-only access after scheduled expiration.
- Numeric performance, availability, capacity, recovery, usability, and audit-retention targets.

**Resolved decisions:** the no-show window is 30 minutes after scheduled start; QR-based access is excluded from the initial version; student locker usage is free; and locker numbers are assigned automatically.

## 6. Traceability

Every feature is linked to the functional requirements in `requirements.md`. The authoritative cross-artifact mapping, including business rules, API operations, quality scenarios, and future implementation/testing references, is maintained in `traceability-matrix.md`.

## 7. Document History and Review

| Version | Date | Changes | Status |
| :--- | :--- | :--- | :--- |
| 0.1 | 2026-12-25 | Initial Gherkin acceptance criteria. | Superseded draft |
| 0.2 | 2026-12-28 | Corrected count-only availability, role names, 30-minute no-show behavior, occupied-locker safeguards, release confirmation, and FR mapping. | Mission 00 Draft |

**AI Assistance:** AI assistance was used to prepare and cross-check these scenarios against the requirements and business rules.

**Human Review Status:** Pending project-owner approval.  
**Reviewer:** Project Owner  
**Review Date:** Pending

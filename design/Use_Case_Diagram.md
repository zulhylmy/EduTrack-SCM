
# EduTrack – UML Use Case Diagram

Document ID: DES-003
Version: 0.3
Status: Revised - Pending Review
Prepared by: Zulhylmy
Responsible Owner: Fatehah
Reference: REQ-001 (SRS Version 1.1)
Review Reference: Pull Request #3

## 1. Overview

The UML Use Case Diagram illustrates how students
and lecturers interact with the EduTrack system.

The diagram uses standard UML notation to represent
actors, use cases, associations, the system boundary
and an extend relationship.

## 2. UML Use Case Diagram

![EduTrack UML Use Case Diagram](./Use_Case_Diagram.svg)

## 3. Actors

### 3.1 Student

A student can:

- Log in to EduTrack.
- Add portfolio entries.
- View their own portfolio entries.

### 3.2 Lecturer

A lecturer can:

- Log in to EduTrack.
- Review student portfolio entries.
- Record assessment marks and feedback.
- Export completed assessment reports as PDF.

## 4. Use Case Descriptions

| ID | Use Case | Actor | Description |
|---|---|---|---|
| UC-001 | Log In | Student, Lecturer | Authenticate using valid account credentials. |
| UC-002 | Add Portfolio Entry | Student | Create a portfolio entry with a title and description. |
| UC-003 | View Own Portfolio | Student | Retrieve portfolio entries belonging to the authenticated student. |
| UC-004 | Review Student Portfolio | Lecturer | Retrieve and review a selected student portfolio entry. |
| UC-005 | Record Marks and Feedback | Lecturer | Record assessment marks and written feedback for a selected portfolio entry. |

| UC-006 | Export Assessment PDF | Lecturer | Download a selected completed assessment report. |

## 5. Use Case Relationships

### 5.1 Association

An association connects an actor to a use case
that the actor is authorized to perform.

### 5.2 Extend Relationship

UC-005 (Record Marks and Feedback) extends
UC-004 (Review Student Portfolio).

A lecturer may review a portfolio entry without
immediately recording an assessment.

When an assessment is required, the lecturer
can proceed to record marks and feedback.

The extension occurs during the review of the
selected portfolio entry.

### 5.3 System Boundary

The system boundary identifies the functions
provided by EduTrack.

Students and lecturers are external actors
who interact with these functions.

## 6. Preconditions and Postconditions

| Use Case | Preconditions | Postconditions |
|---|---|---|
| Log In | User account exists | Valid credentials create an authenticated session |
| Add Portfolio Entry | Authenticated student | Portfolio entry is saved |
| View Own Portfolio | Authenticated student | Own portfolio entries are displayed |
| Review Student Portfolio | Authenticated lecturer | Selected portfolio entry is displayed |
| Record Marks and Feedback | Authenticated lecturer and selected portfolio entry | Valid assessment is saved |

| Export Assessment PDF | Authenticated lecturer and existing assessment | PDF attachment returned |

## 7. Business Rules

- Users must authenticate before accessing protected functions.
- Students can only create and view their own portfolio entries.
- Only lecturers can review student portfolios and record assessments.
- Assessment marks must be integers between 0 and 100.
- Invalid credentials and invalid inputs must produce clear error messages.
- Each portfolio entry can have a maximum of one assessment.

## 8. Requirement Traceability

| Use Case ID | Use Case | User Requirement | Functional Requirement |
|---|---|---|---|
| UC-001 | Log In | UR-001 | FR-001, FR-002 |
| UC-002 | Add Portfolio Entry | UR-002 | FR-003 |
| UC-003 | View Own Portfolio | UR-003 | FR-004 |
| UC-004 | Review Student Portfolio | UR-004 | FR-005 |
| UC-005 | Record Marks and Feedback | UR-005 | FR-006, FR-007 |
| UC-006 | Export Assessment PDF | UR-006 | FR-008 |

All requirement IDs are referenced from REQ-001
(SRS Version 1.1).

## 9. Revision History

| Version | Date | Author | Description | Status |
|---|---|---|---|---|
| 0.1 | 2026-12-14 | Zulhylmy | Initial use case diagram | Draft |
| 0.2 | 2026-12-15 | Zulhylmy | Replaced Mermaid flowchart with UML notation, clarified use case relationships and verified requirement traceability based on PR #3 review | Pending Review |
| 0.3 | 2026-12-17 | Zulhylmy | Added UC-006 for CR-002 | Pending Review |

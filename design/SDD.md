
# EduTrack – Software Design Document

Document ID: DES-004
Version: 0.3
Status: Revised - Pending Review
Prepared by: Zulhylmy
Responsible Owner: Fatehah
Reference: REQ-001 (SRS Version 1.1)
Review Reference: Pull Request #3

## 1. Introduction

### 1.1 Purpose

This document describes the software design of EduTrack,
a Student Portfolio and Assessment Management System.

It defines the system architecture, module responsibilities,
module interactions, database design, user interface,
security mechanisms and requirement traceability.

### 1.2 Scope

The initial version of EduTrack supports two user roles:
Student and Lecturer.

Students can create and view their own portfolio entries.
Lecturers can review student portfolios and record
assessment marks and written feedback.

## 2. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| Flask | Web application framework |
| HTML and CSS | User interface |
| SQLite | Relational database |
| Werkzeug | Password hashing and verification |
| pytest | Automated software testing |
| GitHub Actions | CI/CD pipeline automation |

## 3. System Architecture

EduTrack follows a three-tier architecture.

### 3.1 Presentation Layer

Responsibilities:

- Display login forms and user dashboards.
- Display portfolio and assessment forms.
- Collect user input.
- Send HTTP requests to the Application Layer.
- Display validation errors and confirmation messages.
- Present information according to the authenticated role.

The Presentation Layer does not directly access
the database.

### 3.2 Application Layer

Responsibilities:

- Process HTTP requests using Flask.
- Authenticate users and manage sessions.
- Enforce role-based access control.
- Process portfolio and assessment operations.
- Validate user input.
- Enforce business rules.
- Coordinate database operations.
- Return appropriate responses to the Presentation Layer.

### 3.3 Data Layer

Responsibilities:

- Store user accounts and password hashes.
- Store portfolio entries.
- Store assessment marks and feedback.
- Execute parameterized SQL queries.
- Enforce primary and foreign key constraints.
- Maintain data integrity and persistence.

The detailed architecture is documented in
[System Architecture](System_Architecture.md).

## 4. Module Design

### 4.1 Authentication Module

Purpose:

Authenticate students and lecturers and manage
authenticated user sessions.

Inputs:

- Username
- Password

Processing:

1. Validate the submitted credentials.
2. Retrieve the corresponding user account.
3. Verify the password against the stored password hash.
4. Clear any previous session data.
5. Create an authenticated session if the credentials
   are valid.
6. Identify the user's authorized role.
7. Redirect the user to the appropriate dashboard.
8. Reject invalid credentials with an error message.

Outputs:

- Login success or failure.
- Authenticated user ID and role.
- Appropriate dashboard response.

Related Requirements: FR-001, FR-002, NFR-002.

### 4.2 Portfolio Module

Purpose:

Allow students to create and view their own portfolio
entries and lecturers to review student portfolios.

Inputs:

- Portfolio title
- Portfolio description
- Portfolio entry ID, when retrieving a specific entry

The student ID is obtained from the authenticated
session rather than trusted from user input.

Processing:

1. Verify the authenticated session.
2. Verify the user's role and access permissions.
3. Validate portfolio title and description.
4. Save new portfolio entries under the authenticated
   student's user ID.
5. Retrieve only the authenticated student's own entries
   when accessed by a student.
6. Allow authorized lecturers to retrieve student entries
   for assessment.

Outputs:

- Saved portfolio entry.
- Student portfolio list.
- Selected portfolio details.
- Confirmation or error message.

Related Requirements: FR-003, FR-004, FR-005.

### 4.3 Assessment Module

Purpose:

Allow authorized lecturers to record assessment marks
and feedback for student portfolio entries.

Inputs:

- Portfolio entry ID
- Assessment marks
- Written feedback

The lecturer ID is obtained from the authenticated
session.

Processing:

1. Verify that the user is authenticated.
2. Verify that the user has the Lecturer role.
3. Retrieve the selected portfolio entry.
4. Verify that the portfolio entry exists.
5. Validate the submitted marks and feedback.
6. Ensure marks are integers between 0 and 100.
7. Check whether an assessment already exists.
8. Save the assessment if no existing assessment is found.
9. Reject duplicate assessments and invalid inputs.
10. Return a confirmation or error message.

Outputs:

- Saved assessment record.
- Assessment confirmation.
- Validation or authorization error message.

Related Requirements: FR-005, FR-006, FR-007.

### 4.4 Assessment PDF Export

Related Requirement: FR-008
Change Request: CR-002

Endpoint:
GET /lecturer/assessments/<assessment_id>/pdf

Function: export_assessment_pdf()

Inputs:
- Selected assessment ID.
- Authenticated lecturer session.

Processing:
1. Verify the lecturer role.
2. Retrieve the assessment with a parameterized query.
3. Return HTTP 404 if the assessment does not exist.
4. Escape dynamic text for PDF rendering.
5. Generate the assessment PDF in memory.
6. Return a downloadable PDF attachment.

Security:
- Unauthenticated requests redirect to login.
- Student requests receive HTTP 403.
- Responses use private, no-store cache control.
- No PDF files are stored on the server.

Output:
- EduTrack_Assessment_<assessment_id>.pdf

## 5. Module Interactions

### 5.1 Module Interaction Diagram

```mermaid
flowchart TD
    UI[Presentation Layer]
    AUTH[Authentication Module]
    RBAC[Session and Access Control]
    PORT[Portfolio Module]
    ASSESS[Assessment Module]
    DB[Database Access Layer]
    SQLITE[(SQLite Database)]

    UI -->|Login request| AUTH
    AUTH -->|Establish session| RBAC
    AUTH -->|Retrieve account| DB

    UI -->|Portfolio request| PORT
    UI -->|Assessment request| ASSESS

    PORT -->|Verify permissions| RBAC
    ASSESS -->|Verify permissions| RBAC

    ASSESS -->|Retrieve portfolio details| PORT

    PORT -->|Save or retrieve entries| DB
    ASSESS -->|Save assessment| DB

    DB <--> SQLITE
```

### 5.2 Authentication and Portfolio Interaction

The Authentication Module establishes an authenticated
session after successful login.

The Portfolio Module uses the authenticated user ID
and role to determine which portfolio entries the user
is authorized to access.

Students can only create and retrieve their own
portfolio entries.

### 5.3 Authentication and Assessment Interaction

The Assessment Module verifies the authenticated session
and confirms that the user has the Lecturer role before
processing assessment requests.

Unauthorized users are prevented from recording
assessment marks and feedback.

### 5.4 Portfolio and Assessment Interaction

The Assessment Module retrieves portfolio information
through the Portfolio Module.

The lecturer reviews the selected portfolio entry before
recording assessment marks and feedback.

Each portfolio entry can have a maximum of one assessment
in the initial EduTrack version.

## 6. Database Design

The SQLite database contains three primary entities.

### 6.1 USERS

| Attribute | Constraint |
|---|---|
| user_id | Primary Key |
| username | Unique, Not Null |
| password_hash | Not Null |
| role | Student or Lecturer, Not Null |

### 6.2 PORTFOLIO_ENTRIES

| Attribute | Constraint |
|---|---|
| entry_id | Primary Key |
| student_id | Foreign Key, Not Null |
| title | Not Null |
| description | Not Null |
| created_at | Not Null |

### 6.3 ASSESSMENTS

| Attribute | Constraint |
|---|---|
| assessment_id | Primary Key |
| entry_id | Foreign Key, Unique, Not Null |
| lecturer_id | Foreign Key, Not Null |
| marks | INTEGER, 0–100, Not Null |
| feedback | Not Null |
| assessed_at | Not Null |

### 6.4 Foreign Key References

| Foreign Key | Reference |
|---|---|
| PORTFOLIO_ENTRIES.student_id | USERS.user_id |
| ASSESSMENTS.lecturer_id | USERS.user_id |
| ASSESSMENTS.entry_id | PORTFOLIO_ENTRIES.entry_id |

### 6.5 Database Relationships

- One student may create multiple portfolio entries.
- One lecturer may record multiple assessments.
- Each portfolio entry belongs to exactly one student.
- Each portfolio entry may have zero or one assessment.
- Each assessment belongs to exactly one portfolio entry
  and one lecturer.
- ASSESSMENTS.entry_id must be unique.

Foreign key enforcement must be enabled for every
SQLite database connection.

The detailed database design is documented in
[Entity Relationship Diagram](ERD.md).

## 7. User Interface Design

### 7.1 Login Page

Components:

- Username field.
- Password field.
- Login button.
- Error message.

### 7.2 Student Portfolio Page

Components:

- Student dashboard.
- Portfolio title field.
- Portfolio description field.
- Submit button.
- List of the student's own portfolio entries.
- Confirmation and validation messages.
- Logout button.

### 7.3 Lecturer Assessment Page

Components:

- Lecturer dashboard.
- Student portfolio list.
- Selected portfolio details.
- Assessment marks field.
- Written feedback field.
- Save assessment button.
- Confirmation and validation messages.
- Logout button.

The user interactions are documented in
[UML Use Case Diagram](Use_Case_Diagram.md).

## 8. Security Design

### 8.1 Password Security

- Passwords must be stored as salted hashes.
- Werkzeug password hashing and verification functions
  will be used.
- Plain-text passwords must not be stored.
- Invalid credentials must produce an error message.

### 8.2 Session Management

Flask session management will maintain authenticated
user sessions.

The proposed session mechanism includes:

- Clear previous session data during successful login.
- Store the authenticated user ID in the session.
- Retrieve and verify the user's role from the database.
- Validate the session before accessing protected routes.
- Redirect unauthenticated users to the login page.
- Clear the session when the user logs out.
- Apply an appropriate session expiration policy.
- Use a securely configured application secret key.
- Enable HTTP-only session cookies.
- Enable Secure cookies when deployed over HTTPS.
- Configure an appropriate SameSite cookie policy.

Application secrets must not be committed to GitHub.

### 8.3 Role-Based Access Control (RBAC)

| Function | Student | Lecturer |
|---|---|---|
| Login | Allowed | Allowed |
| Create portfolio entry | Allowed | Denied |
| View own portfolio entries | Allowed | Not applicable |
| Review student portfolios | Denied | Allowed |
| Record marks and feedback | Denied | Allowed |
| Export assessment PDF | Denied | Allowed |
| Logout | Allowed | Allowed |

All access control checks must be enforced
on the server side.

Unauthorized requests must be rejected even if a user
attempts to access a protected URL directly.

### 8.4 Input Validation

- Validate required input fields.
- Validate portfolio title and description.
- Reject non-numeric assessment marks.
- Reject marks outside the range of 0 to 100.
- Reject non-integer marks according to the proposed
  database design.
- Validate portfolio entry references.
- Display clear validation messages.

### 8.5 Additional Security Controls

- Parameterized SQL queries.
- CSRF protection for state-changing forms.
- Portfolio ownership verification.
- Database integrity constraints.
- Secure management of application configuration.

## 9. Proposed Source Code Structure

```text
EduTrack/
|-- src/
|   |-- authentication/
|   |-- portfolio/
|   |-- assessment/
|-- database/
|-- tests/
|-- design/
|-- .github/
|   |-- workflows/
|-- app.py
|-- requirements.txt
|-- README.md
```

The structure separates authentication, portfolio,
assessment and testing responsibilities to improve
maintainability.

## 10. Requirement Traceability

| Requirement ID | Design Component |
|---|---|
| FR-001 | Authentication Module |
| FR-002 | Credential Validation |
| FR-003 | Portfolio Creation |
| FR-004 | Portfolio Ownership Verification |
| FR-005 | Lecturer Portfolio Review |
| FR-006 | Assessment Module and RBAC |
| FR-007 | Assessment Input Validation |
| FR-008 | Assessment PDF Export and RBAC |
| NFR-001 | Portfolio Retrieval and Database Access |
| NFR-002 | Salted Password Hashing |
| NFR-003 | SQLite Persistent Storage |
| NFR-004 | User Interface and Validation Messages |
| NFR-005 | Modular Source Code Structure |

All requirement IDs are referenced from REQ-001
(SRS Version 1.1).

## 11. Design Consistency

This document is designed to remain consistent with:

- DES-001: System Architecture.
- DES-002: Entity Relationship Diagram.
- DES-003: UML Use Case Diagram.
- REQ-001: Software Requirements Specification.

The system uses three architecture layers, three main
application modules, three primary database entities
and two authorized user roles.

## 12. Design Status

This document is a revised draft prepared in response
to the peer review feedback recorded in Pull Request #3.

All proposed design changes require review and approval
before inclusion in the official Design Baseline
v1.0.0-des.

### 12.1 CR-002 Revision Status

The original design remains frozen in v1.0.0-des.
Version 0.3 implements the authorized FR-008 design
change for target release v1.1.0.

The revised document requires technical review
before final release promotion.

## 13. Revision History

| Version | Date | Author | Description | Status |
|---|---|---|---|---|
| 0.1 | 2026-12-14 | Zulhylmy | Initial software design document | Draft |
| 0.2 | 2026-12-15 | Zulhylmy | Expanded layer responsibilities, module interactions, session management, RBAC and ERD consistency based on PR #3 review | Pending Review |
| 0.3 | 2026-12-17 | Zulhylmy | Added FR-008 PDF export design | Pending Review |


## 14. CR-003 Portfolio Query Optimization

Related requirement: NFR-001
Change Request: CR-003 / Issue #14

The SQLite schema includes a composite index:

    idx_portfolio_student_created
    (student_id, created_at DESC, entry_id DESC)

The index improves portfolio lookup and ordering.

No entity, foreign key relationship or existing
record is changed. The logical ERD remains valid.

The recorded synthetic benchmark demonstrated
an 81.04% reduction in median query execution time.

Database integrity and regression testing passed.

Integration reference: PR #16, commit 683632d.

This physical design update is included in the
Version 0.3 release candidate documentation.

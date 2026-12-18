
# EduTrack – System Architecture

Document ID: DES-001
Version: 0.3
Status: Revised - Pending Review
Prepared by: Zulhylmy
Responsible Owner: Fatehah
Reference: REQ-001 (SRS Version 1.1)
Review Reference: Pull Request #3

## 1. Architecture Overview

EduTrack uses a three-tier architecture consisting of the
Presentation Layer, Application Layer and Data Layer.

This architecture separates the user interface, business
logic and database operations to improve maintainability,
security and system reliability.

## 2. Technology Stack

| Technology | Purpose |
|---|---|
| HTML and CSS | User interface |
| Python | Application logic |
| Flask | Web application framework |
| SQLite | Database management |
| pytest | Automated software testing |
| GitHub Actions | CI/CD automation |
| ReportLab | In-memory PDF generation |
| pypdf | Automated PDF content verification |

## 3. System Architecture Diagram

```mermaid
flowchart TD
    U[Student / Lecturer]

    subgraph PL[Presentation Layer]
        UI[HTML and CSS Interface]
        F[Login, Portfolio and Assessment Forms]
    end

    subgraph AL[Application Layer - Flask]
        R[Request Routing]
        A[Authentication Module]
        P[Portfolio Module]
        S[Assessment Module]
        V[Input Validation and Access Control]
    end

    subgraph DL[Data Layer - SQLite]
        D[Database Access]
        T1[(Users)]
        T2[(Portfolio Entries)]
        T3[(Assessments)]
    end

    U <--> UI
    UI <--> F
    F <--> R
    R <--> A
    R <--> P
    R <--> S
    A <--> V
    P <--> V
    S <--> V
    V <--> D
    D <--> T1
    D <--> T2
    D <--> T3
```

## 4. Layer Responsibilities

### 4.1 Presentation Layer

The Presentation Layer provides the user interface
for students and lecturers.

Responsibilities:

- Display login forms and dashboards.
- Allow students to submit portfolio entries.
- Display portfolio entries to authorized users.
- Allow lecturers to enter marks and feedback.
- Display validation errors and confirmation messages.
- Send user requests to the Application Layer.

The Presentation Layer does not directly access
the database.

### 4.2 Application Layer

The Application Layer processes user requests using
the Python Flask framework.

Responsibilities:

- Authenticate users and manage login sessions.
- Verify user roles and access permissions.
- Process portfolio submissions and retrieval.
- Process assessment marks and feedback.
- Validate user inputs.
- Enforce business rules.
- Communicate with the Data Layer.
- Return appropriate responses to the Presentation Layer.

The Application Layer contains three main modules:

| Module | Responsibility |
|---|---|
| Authentication | Login, logout and access control |
| Portfolio | Create and retrieve portfolio entries |
| Assessment | Record and retrieve assessment information |

### 4.3 Data Layer

The Data Layer manages persistent data using SQLite.

Responsibilities:

- Store student and lecturer accounts.
- Store securely hashed passwords.
- Store portfolio entries.
- Store assessment marks and feedback.
- Execute parameterized SQL queries.
- Maintain primary and foreign key relationships.
- Maintain data integrity and persistence.

## 5. Data Flow Between Layers

### 5.1 User Authentication

1. The user enters a username and password.
2. The Presentation Layer submits the login request.
3. The Authentication Module validates the input.
4. The Data Layer retrieves the matching user account.
5. The Application Layer verifies the password hash.
6. If valid, a login session is created.
7. The system displays the appropriate dashboard.
8. Invalid credentials produce an error message.

### 5.2 Portfolio Submission

1. The student enters a portfolio title and description.
2. The Presentation Layer submits the information.
3. The Portfolio Module verifies the session and user role.
4. The Application Layer validates the submitted data.
5. The Data Layer saves the portfolio entry with the
   authenticated student's user ID.
6. The system returns a confirmation message.

### 5.3 Portfolio Review and Assessment

1. The lecturer selects a student's portfolio entry.
2. The Application Layer verifies lecturer permissions.
3. The Data Layer retrieves the selected portfolio entry.
4. The lecturer enters marks and feedback.
5. The Assessment Module validates the submitted data.
6. Marks must be numeric and between 0 and 100.
7. The Data Layer saves the assessment information.
8. The system returns a confirmation message.

### 5.4 Assessment PDF Export (FR-008)

1. The lecturer selects Export PDF.
2. Flask verifies authentication and the lecturer role.
3. The Assessment Module retrieves the selected
   assessment using a parameterized SQL query.
4. ReportLab generates the PDF in memory.
5. The system returns a private, non-cacheable
   PDF attachment.
6. Missing assessment records return HTTP 404.

Students cannot access the export endpoint.
No new database entity is required.

## 6. Authentication and Session Management

EduTrack will use username and password authentication.

The proposed authentication mechanism includes:

- Password hashing using Werkzeug security functions
  with a salted password-hashing algorithm.
- Password verification during login.
- Flask session management.
- A securely configured application secret key.
- Session clearing during login and logout.
- Authentication checks for protected routes.
- HTTP-only session cookies and HTTPS secure cookies
  in the production environment.

Passwords will never be stored as plain text.

## 7. Role-Based Access Control (RBAC)

The system supports two user roles: Student and Lecturer.

| Function | Student | Lecturer |
|---|---|---|
| Login | Allowed | Allowed |
| Create portfolio entry | Allowed | Denied |
| View own portfolio entries | Allowed | Not applicable |
| Review student portfolios | Denied | Allowed |
| Record marks and feedback | Denied | Allowed |
| Export assessment PDF | Denied | Allowed |
| Logout | Allowed | Allowed |

Access control will be enforced on the server side.

Students can only retrieve portfolio entries associated
with their own authenticated user ID.

Only authenticated lecturers can record assessment
marks and feedback.

Unauthorized requests will be rejected even when a
user attempts to access a protected URL directly.

## 8. Security Considerations

- Secure password hashing.
- Server-side input validation.
- Role-based access control.
- Portfolio ownership verification.
- Parameterized SQL queries to prevent SQL injection.
- CSRF protection for state-changing forms.
- Secure session management.
- Application secrets excluded from version control.
- Foreign key enforcement to maintain data integrity.

## 9. Requirement Traceability

| Requirement ID | Architecture Component |
|---|---|
| FR-001 | Authentication Module |
| FR-002 | Authentication and Input Validation |
| FR-003 | Portfolio Module |
| FR-004 | Portfolio Module and Ownership Verification |
| FR-005 | Portfolio Review and Access Control |
| FR-006 | Assessment Module and RBAC |
| FR-007 | Assessment Input Validation |
| FR-008 | Assessment Module, RBAC and PDF generation |
| NFR-001 | Portfolio Retrieval and Database Access |
| NFR-002 | Password Hashing |
| NFR-003 | SQLite Persistent Storage |
| NFR-004 | Presentation Layer and Validation Messages |
| NFR-005 | Modular Application Architecture |

## 10. Revision History

| Version | Date | Author | Description | Status |
|---|---|---|---|---|
| 0.1 | 2026-12-14 | Zulhylmy | Initial architecture draft | Draft |
| 0.2 | 2026-12-15 | Zulhylmy | Expanded layer responsibilities, data flow, authentication and RBAC based on PR #3 review | Pending Review |
| 0.3 | 2026-12-17 | Zulhylmy | FR-008 PDF export architecture (CR-002) | Pending Review |


# EduTrack – Entity Relationship Diagram

Document ID: DES-002
Version: 0.2
Status: Revised Draft
Prepared by: Zulhylmy
Responsible Owner: Fatehah
Reference: REQ-001 (SRS Version 1.0)
Review Reference: Pull Request #3

## 1. Database Overview

EduTrack uses SQLite as its relational database.

The database consists of three main entities:

- USERS
- PORTFOLIO_ENTRIES
- ASSESSMENTS

The database maintains relationships between users,
portfolio entries and assessments using primary keys,
foreign keys and integrity constraints.

## 2. Entity Relationship Diagram

```mermaid
erDiagram
    USERS ||--o{ PORTFOLIO_ENTRIES : creates
    USERS ||--o{ ASSESSMENTS : records
    PORTFOLIO_ENTRIES ||--o| ASSESSMENTS : receives

    USERS {
        int user_id PK
        string username UK
        string password_hash
        string role
    }

    PORTFOLIO_ENTRIES {
        int entry_id PK
        int student_id FK
        string title
        string description
        datetime created_at
    }

    ASSESSMENTS {
        int assessment_id PK
        int entry_id FK,UK
        int lecturer_id FK
        int marks
        string feedback
        datetime assessed_at
    }
```

## 3. Entity Descriptions

### 3.1 USERS

Stores account information for students and lecturers.

| Attribute | Data Type | Constraint |
|---|---|---|
| user_id | INTEGER | Primary Key |
| username | TEXT | Unique, Not Null |
| password_hash | TEXT | Not Null |
| role | TEXT | Student or Lecturer, Not Null |

Passwords are stored as salted hashes instead of
plain text.

### 3.2 PORTFOLIO_ENTRIES

Stores portfolio entries submitted by students.

| Attribute | Data Type | Constraint |
|---|---|---|
| entry_id | INTEGER | Primary Key |
| student_id | INTEGER | Foreign Key, Not Null |
| title | TEXT | Not Null |
| description | TEXT | Not Null |
| created_at | DATETIME | Not Null |

Each portfolio entry belongs to one student.

### 3.3 ASSESSMENTS

Stores marks and feedback recorded by lecturers.

| Attribute | Data Type | Constraint |
|---|---|---|
| assessment_id | INTEGER | Primary Key |
| entry_id | INTEGER | Foreign Key, Unique, Not Null |
| lecturer_id | INTEGER | Foreign Key, Not Null |
| marks | INTEGER | 0–100, Not Null |
| feedback | TEXT | Not Null |
| assessed_at | DATETIME | Not Null |

Each portfolio entry can have a maximum of one
assessment in the initial system version.

## 4. Foreign Key References

| Foreign Key | Referenced Primary Key |
|---|---|
| PORTFOLIO_ENTRIES.student_id | USERS.user_id |
| ASSESSMENTS.lecturer_id | USERS.user_id |
| ASSESSMENTS.entry_id | PORTFOLIO_ENTRIES.entry_id |

SQLite foreign key enforcement must be enabled
for each database connection.

## 5. Database Relationships

### 5.1 Users and Portfolio Entries

Relationship: One-to-Many (1:N)

- One student may create zero or multiple portfolio entries.
- Each portfolio entry belongs to exactly one student.
- student_id references USERS.user_id.

### 5.2 Users and Assessments

Relationship: One-to-Many (1:N)

- One lecturer may record zero or multiple assessments.
- Each assessment belongs to exactly one lecturer.
- lecturer_id references USERS.user_id.

### 5.3 Portfolio Entries and Assessments

Relationship: One-to-Zero-or-One (1:0..1)

- A portfolio entry may exist without an assessment.
- A portfolio entry may receive a maximum of one assessment.
- Each assessment belongs to exactly one portfolio entry.
- A UNIQUE constraint on ASSESSMENTS.entry_id prevents
  duplicate assessments.

This design simplifies assessment management and
supports the scope of the initial EduTrack release.

## 6. Data Integrity and Business Rules

- Usernames must be unique.
- User roles must be either Student or Lecturer.
- Only students can create portfolio entries.
- Students can only view their own portfolio entries.
- Only lecturers can record assessment marks and feedback.
- Assessment marks must be integers between 0 and 100.
- Foreign keys must reference existing records.
- Each portfolio entry can have only one assessment.
- Role and ownership checks must be enforced by the
  Application Layer.

## 7. Requirement Traceability

| Requirement ID | Database Component |
|---|---|
| FR-001 | USERS |
| FR-002 | USERS |
| FR-003 | PORTFOLIO_ENTRIES |
| FR-004 | PORTFOLIO_ENTRIES.student_id |
| FR-005 | PORTFOLIO_ENTRIES |
| FR-006 | ASSESSMENTS |
| FR-007 | ASSESSMENTS.marks |
| NFR-002 | USERS.password_hash |
| NFR-003 | SQLite Persistent Storage |

## 8. Revision History

| Version | Date | Author | Description | Status |
|---|---|---|---|---|
| 0.1 | 2026-12-14 | Zulhylmy | Initial ERD draft | Draft |
| 0.2 | 2026-12-15 | Zulhylmy | Clarified foreign keys, cardinality and data integrity constraints based on PR #3 review | Pending Review |

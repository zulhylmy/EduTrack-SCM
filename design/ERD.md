
# EduTrack – Entity Relationship Diagram

Document ID: DES-002
Version: 0.1
Status: Draft
Prepared by: Zulhylmy
Responsible Owner: Fatehah

## 1. Database Overview

The EduTrack database consists of three main entities:
Users, Portfolio Entries and Assessments.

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
        int entry_id FK
        int lecturer_id FK
        int marks
        string feedback
        datetime assessed_at
    }
```

## 3. Entity Descriptions

### USERS
Stores the account details of students and lecturers.

### PORTFOLIO_ENTRIES
Stores portfolio entries created by students.

### ASSESSMENTS
Stores marks and feedback recorded by lecturers.

## 4. Database Relationships

- One student may create multiple portfolio entries.
- One lecturer may record multiple assessments.
- Each portfolio entry may have zero or one assessment.
- Each assessment belongs to one portfolio entry and one lecturer.


# EduTrack – Software Design Document

Document ID: DES-004
Version: 0.1
Status: Draft
Prepared by: Zulhylmy
Responsible Owner: Fatehah

## 1. Introduction

### 1.1 Purpose

This document describes the software design of EduTrack,
a Student Portfolio and Assessment Management System.

### 1.2 Scope

The system allows students to manage portfolio entries
and lecturers to review entries, record marks and
provide feedback.

## 2. System Architecture

EduTrack follows a three-tier architecture:

1. Presentation Layer
2. Application Layer
3. Data Layer

The detailed architecture is documented in
[System Architecture](System_Architecture.md).

## 3. Module Design

### 3.1 Authentication Module

**Purpose:** Authenticate students and lecturers.

**Inputs:**
- Username
- Password

**Processing:**
1. Validate the submitted credentials.
2. Retrieve the corresponding user account.
3. Verify the password against the stored password hash.
4. Create an authenticated session if valid.
5. Reject invalid credentials with an error message.

**Outputs:**
- Login success or failure
- Authenticated user role

**Related Requirements:** FR-001, FR-002

### 3.2 Portfolio Module

**Purpose:** Manage student portfolio entries.

**Inputs:**
- Student ID
- Portfolio title
- Portfolio description

**Processing:**
1. Verify that the user is an authenticated student.
2. Validate the portfolio details.
3. Save the portfolio entry under the student's account.
4. Retrieve only the authenticated student's entries.

**Outputs:**
- Saved portfolio entry
- Student portfolio list

**Related Requirements:** FR-003, FR-004

### 3.3 Assessment Module

**Purpose:** Allow lecturers to assess student portfolios.

**Inputs:**
- Lecturer ID
- Portfolio entry ID
- Marks (0–100)
- Written feedback

**Processing:**
1. Verify that the user is an authenticated lecturer.
2. Retrieve the selected portfolio entry.
3. Validate the assessment marks.
4. Save marks and written feedback.
5. Display an error for invalid marks.

**Outputs:**
- Saved assessment record
- Assessment confirmation or error message

**Related Requirements:** FR-005, FR-006, FR-007

## 4. Database Design

The database contains three primary entities:

- USERS
- PORTFOLIO_ENTRIES
- ASSESSMENTS

The relationships and attributes are documented in
[Entity Relationship Diagram](ERD.md).

## 5. User Interface Design

### 5.1 Login Page

Provides username and password fields for authentication.

### 5.2 Student Portfolio Page

Allows students to create and view their portfolio entries.

### 5.3 Lecturer Assessment Page

Allows lecturers to review portfolio entries and
record marks and feedback.

## 6. Security Design

- Passwords must be stored as salted hashes.
- Authentication is required for protected functions.
- Students may only access their own portfolio entries.
- Only lecturers may record marks and feedback.
- Input validation is required for assessment marks.

## 7. Requirement Traceability

| Module | Functional Requirements |
|---|---|
| Authentication | FR-001, FR-002 |
| Portfolio | FR-003, FR-004 |
| Assessment | FR-005, FR-006, FR-007 |

## 8. Design Status

This document is currently a draft and requires
review and approval before inclusion in the official
Design Baseline v1.0.0-des.

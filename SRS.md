# EduTrack – Software Requirements Specification

- **Document ID:** REQ-001
- **Version:** 1.1
- **Status:** Revised - Pending Document Review
- **Prepared by:** Zulhylmy
- **Approved by:** Zulhylmy (Project Manager)
- **Approval date:** 2026-12-10
- **Approval record:** [Issue #2](https://github.com/zulhylmy/EduTrack-SCM/issues/2)

## Change Authorization

- Original Requirement Baseline: v1.0.0-req
- Original Product Baseline: v1.0.0-prod
- Approved Change Request: CR-002
- Target Release: v1.1.0
- CCB approval: https://github.com/zulhylmy/EduTrack-SCM/issues/13#issuecomment-7803394056

The original approval record applies to SRS Version 1.0.
The FR-008 requirement is authorized by CR-002.

## 1. Project Scope

EduTrack is a student portfolio and assessment management system.
The first version supports two types of users: students and lecturers.

- Students and lecturers can log in to their accounts.
- Students can add and view their own portfolio entries.
- Lecturers can review portfolio entries and record marks and feedback.

## 2. User Requirements

- **UR-001** As a student or lecturer, I want to log in to my account so that I can access my work.
- **UR-002** As a student, I want to add a portfolio entry so that I can document my work.
- **UR-003** As a student, I want to view my own portfolio entries so that I can review my previous work.
- **UR-004** As a lecturer, I want to review a student's portfolio entry so that I can assess the work.
- **UR-005** As a lecturer, I want to record marks and feedback for an entry so that I can document my assessment.

- **UR-006** As a lecturer, I want to download
a completed student assessment as a PDF report so
that I can retain an assessment record.

## 3. Functional Requirements

- **FR-001** The system shall allow students and lecturers with valid accounts to log in using a username and password. (UR-001)

- **FR-002** The system shall reject incorrect login details and display an error message. (UR-001)

- **FR-003** The system shall allow a logged-in student to create and save a portfolio entry containing a title and a description. Each entry shall be linked to the student's account. (UR-002)

- **FR-004** The system shall allow students to view only their own portfolio entries. (UR-003)

- **FR-005** The system shall allow lecturers to view students' portfolio entries for assessment. (UR-004)

- **FR-006** The system shall allow only lecturers to save a mark between 0 and 100 and written feedback for a selected portfolio entry. (UR-005)

- **FR-007** The system shall reject non-numeric marks and marks outside the range of 0 to 100, and display an error message. (UR-005)

- **FR-008** The system shall allow authenticated
lecturers to download a selected completed assessment
as a PDF containing the student username, portfolio
title, lecturer username, marks, written feedback
and assessment date. Unauthorized users shall not
receive the PDF. (UR-006, CR-002)

## 4. Non-Functional Requirements

- **NFR-001 — Performance** The portfolio list shall be displayed within 2 seconds when tested locally with 100 portfolio entries and one active user.

- **NFR-002 — Security** Passwords shall be stored as salted hashes using a dedicated password-hashing library.

- **NFR-003 — Reliability** Successfully saved portfolio entries, marks and feedback shall remain available after the application is restarted.

- **NFR-004 — Usability** Each form shall display a label for every input field and a clear error message when invalid data is submitted.

- **NFR-005 — Maintainability** The source code shall organise authentication, portfolio and assessment logic into separate, clearly named modules.

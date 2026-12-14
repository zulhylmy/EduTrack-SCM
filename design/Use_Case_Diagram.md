
# EduTrack – UML Use Case Diagram

Document ID: DES-003
Version: 0.1
Status: Draft
Prepared by: Zulhylmy
Responsible Owner: Fatehah

## 1. Overview

This diagram illustrates how Students and Lecturers
interact with the EduTrack system.

## 2. Use Case Diagram

```mermaid
flowchart LR
    Student["👤 Student"]
    Lecturer["👤 Lecturer"]

    subgraph EduTrack["EduTrack System"]
        direction TB
        UC1(["Log In"])
        UC2(["Add Portfolio Entry"])
        UC3(["View Own Portfolio"])
        UC4(["Review Student Portfolio"])
        UC5(["Record Marks and Feedback"])
    end

    Student --- UC1
    Student --- UC2
    Student --- UC3

    Lecturer --- UC1
    Lecturer --- UC4
    Lecturer --- UC5
```

## 3. Actors

### Student
- Log in to EduTrack.
- Add portfolio entries.
- View their own portfolio entries.

### Lecturer
- Log in to EduTrack.
- Review student portfolios.
- Record assessment marks and feedback.

## 4. Requirement Traceability

| Use Case | Related Requirements |
|---|---|
| Log In | UR-001, FR-001, FR-002 |
| Add Portfolio Entry | UR-002, FR-003 |
| View Own Portfolio | UR-003, FR-004 |
| Review Student Portfolio | UR-004, FR-005 |
| Record Marks and Feedback | UR-005, FR-006, FR-007 |

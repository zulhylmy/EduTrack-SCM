
# EduTrack – System Architecture

Document ID: DES-001
Version: 0.1
Status: Draft
Prepared by: Zulhylmy
Responsible Owner: Fatehah

## 1. Architecture Overview

EduTrack uses a three-tier architecture consisting of the
Presentation Layer, Application Layer and Data Layer.

## 2. System Architecture Diagram

```mermaid
flowchart TD
    A["Presentation Layer<br/>Student and Lecturer Interface"]
    B["Application Layer<br/>Authentication Module<br/>Portfolio Module<br/>Assessment Module"]
    C["Data Layer<br/>Users<br/>Portfolio Entries<br/>Assessments"]

    A <--> B
    B <--> C
```

## 3. Layer Descriptions

### Presentation Layer
Provides interfaces for students and lecturers to access
the EduTrack system.

### Application Layer
Handles authentication, portfolio management and
assessment processing.

### Data Layer
Stores user accounts, portfolio entries, assessment
marks and feedback.

## 4. Security Considerations

- Users must authenticate before accessing protected functions.
- Students may only access their own portfolio entries.
- Only lecturers may record assessment marks and feedback.
- Passwords must be securely hashed before storage.

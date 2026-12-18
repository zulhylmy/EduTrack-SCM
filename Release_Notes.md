# EduTrack - Release Notes

Document ID: REL-001
Document Version: 0.2
Target Product Version: 1.1.0
Status: v1.1.0 Candidate - Pending Final Approval
Prepared by: Zulhylmy - Project Manager
Responsible Owner: Shazariza - Configuration Manager
Preparation Date: 17 December 2026

## Historical Record Notice

Sections 1-14 retain the initial Version 1.0.0
release preparation history.

The original Product Baseline was established
through PR #11 on 17 December 2026.

Official tag: v1.0.0-prod
Commit: 48c17495762301a2496abf62d91e7e3eff4a0360

Sections 15-16 describe Version 1.1.0 preparation.

## 1. Release Overview

EduTrack Version 1.0.0 is the initial planned
release of the Student Portfolio and Assessment
Management System.

The release provides the core functionality
defined in the approved Software Requirements
Specification Version 1.0.

This document supports Product Baseline
preparation and configuration verification.

## 2. Product Information

| Item | Details |
|---|---|
| Product Name | EduTrack |
| Target Release Version | 1.0.0 |
| Previous Development Version | 0.1.0 |
| Application Type | Web Application |
| Backend | Python and Flask |
| Frontend | HTML, CSS and Jinja2 |
| Database | SQLite |
| Version Control | Git and GitHub |
| Automated Testing | pytest |
| CI Pipeline | GitHub Actions |
| Release Status | Pending Final Verification |

## 3. Implemented Features

### 3.1 Authentication Module

- Student and lecturer login.
- Username and password authentication.
- Secure password hashing.
- Invalid credential rejection.
- Role-based access control.
- Session management and logout.
- CSRF protection.

### 3.2 Portfolio Management Module

- Student portfolio submission.
- Portfolio title and description.
- Retrieval of personal portfolio entries.
- Portfolio ownership verification.
- Required input validation.
- Persistent database storage.

### 3.3 Assessment Management Module

- Lecturer review of student portfolios.
- Recording of assessment marks and feedback.
- Assessment marks validation.
- Duplicate assessment prevention.
- Assessment history retrieval.
- Lecturer-only access control.

### 3.4 Supporting Components

- SQLite database schema.
- Database initialization scripts.
- Test account setup.
- Modular Flask application structure.
- Automated regression tests.
- QA documentation.
- Requirement Traceability Matrix.
- Automated CI workflow.

## 4. Requirement Coverage

| Requirement Category | Total | Developer Verification |
|---|---|---|
| User Requirements | 5 | Mapped |
| Functional Requirements | 7 | 7 passed selected tests |
| Non-Functional Requirements | 5 | 5 passed selected checks |

The verification results refer to the documented
initial product development tests.

Local integrated regression testing has passed.
Final CI verification and release approval remain pending.

## 5. Quality Assurance Results

### 5.1 Recorded Automated Testing

| Test Module | Total Tests | Passed | Failed |
|---|---|---|---|
| Authentication | 8 | 8 | 0 |
| Portfolio Management | 9 | 9 | 0 |
| Assessment Management | 16 | 16 | 0 |
| Total | 33 | 33 | 0 |

Developer regression execution:
15 December 2026

Developer regression execution time:
10.37 seconds

Independent QA regression:
33 passed, 0 failed, as reported by Haziqah
during the review of PR #5.

### 5.2 Recorded Non-Functional Verification

| Requirement | Verification Result |
|---|---|
| NFR-001 Performance | 400 ms screenshot-supported trial |
| NFR-002 Security | 13/13 checks passed |
| NFR-003 Reliability | Persistence after restart verified |
| NFR-004 Usability | 6/6 checks passed |
| NFR-005 Maintainability | 20/20 checks passed |

Performance Trials 2 and 3 were recorded
as tester-reported measurements without
individual screenshot evidence.

### 5.3 CI Pipeline

Workflow:
.github/workflows/ci.yml

Reviewed product revision:
d81270c

Successful CI execution:
https://github.com/zulhylmy/EduTrack-SCM/actions/runs/49988385429

The integrated release candidate requires
additional regression and CI verification.

### 5.4 Integrated Regression Verification

| Item | Result |
|---|---|
| Tested Commit | 7bd2a09e57e616c5bbe38b72eff3e5815f7c4a66 |
| Test Date | 17 December 2026 |
| Tester | Zulhylmy |
| Total Tests | 33 |
| Passed | 33 |
| Failed | 0 |
| Errors | 0 |
| Skipped | 0 |
| Pytest Execution Time | 10.63 seconds |
| XML Execution Time | 10.565 seconds |
| Exit Code | 0 |
| Result | PASS |

Test evidence:
[Integrated Test Results](reports/integrated_test_results.xml)

Screenshot reference:
Evidence_FT_06F4_Integrated_Regression_Testing.webp

The original developer test report is retained separately.

The integrated regression result applies to the
tested commit above. Final release candidate CI
verification and release authorization remain pending.

## 6. Configuration Baseline References

| Baseline | Official Tag | Commit | Status |
|---|---|---|---|
| Requirement | v1.0.0-req | e1ba6f5 | Established |
| Design | v1.0.0-des | 34a09f0 | Established |
| Product | v1.0.0-prod | TBD | Pending Establishment |

The existing requirement and design baselines
must be preserved during subsequent development.

## 7. Configuration Items Included

- REQ-001: Software Requirements Specification.
- DOC-001: Project README.
- CM-001: Configuration Item Register.
- CM-002: Baseline Management Plan.
- CM-003: Requirement Baseline Record.
- DES-001: System Architecture.
- DES-002: Entity Relationship Diagram.
- DES-003: UML Use Case Diagram.
- DES-004: Software Design Document.
- SRC-001 to SRC-005: Product source components.
- CFG-001 to CFG-003: Configuration files.
- TST-001 to TST-003: Testing documents.
- DB-001: Database scripts.
- REL-001: Release Notes.

## 8. Installation Requirements

- Python 3.12 environment.
- Dependencies listed in requirements.txt.
- A locally initialized SQLite database.
- EDUTRACK_SECRET_KEY environment variable.
- A supported web browser.

Refer to the repository documentation and
database initialization scripts for setup.

Real passwords, secret keys and local database
files are excluded from the release repository.

## 9. Known Limitations

- The initial release supports Student and
  Lecturer user roles only.
- Each portfolio entry supports a maximum
  of one assessment.
- Assessment marks are restricted to integers
  between 0 and 100.
- Performance verification was conducted
  using a local testing environment.
- Concurrent load testing and comprehensive
  penetration testing were not performed.
- PDF report export is outside the initial
  approved product scope.

## 10. Review and Integration References

| Activity | Reference |
|---|---|
| Requirement Approval | Issue #2 |
| Project Documentation | PR #1 |
| System Design Review | PR #3 |
| Initial Product Review | PR #5 |
| CI Register Integration | PR #6 |
| CI Workflow Integration | PR #7 |
| Requirement Baseline Promotion | PR #8 |
| Design Baseline Promotion | PR #9 |

Initial product reviewed commit:
d81270c

Controlled Library integration commit:
ea2fee778772e3fac338d01a359df8bfe744d70a

Repository:
https://github.com/zulhylmy/EduTrack-SCM

## 11. Release Approval Checklist

- [x] Requirement Baseline established.
- [x] Design Baseline established.
- [x] Lead Developer technical approval recorded.
- [x] Independent QA approval for integration recorded.
- [x] Initial product integrated into develop.
- [x] Previous product CI verification completed.
- [ ] Release Notes reviewed.
- [x] Configuration records updated.
- [x] Integrated regression testing completed.
- [ ] Final release candidate CI verified.
- [ ] Project Manager release authorization recorded.
- [ ] Product promoted to protected main branch.
- [ ] Official Product Baseline tag created.

## 12. Release Decision

Target Release: EduTrack 1.0.0
Target Baseline: v1.0.0-prod

Configuration Manager Review: Pending
Final Integrated QA Verification: Pending
Project Manager Authorization: Pending

Release Decision: Pending

The official Product Baseline must not be
established until the outstanding release
verification and approval activities are completed.

## 13. Post-Release Change Control

After the official Product Baseline is frozen,
all proposed changes must be managed through
formal Configuration Change Control.

The subsequent development cycle will include
the four simulated Change Requests required
by the DEQ3093 assignment.

The established baseline tags must not be
overwritten or moved.

## 14. Revision History

| Version | Date | Author | Description |
|---|---|---|---|
| 0.1 | 2026-12-17 | Zulhylmy | Initial release candidate documentation |

## 15. Version 1.1.0 Release Preparation

This section is a working draft for the subsequent release.

### Verification Summary

- Integrated regression testing completed with 44 of 44 tests passed.
- Configuration review and final release authorization remain pending.

## 16. Version 1.1.0 Release Candidate

Preparation date: 18 December 2026
Previous release: v1.0.0-prod
Target release: v1.1.0

### 16.1 Implemented Changes

| Change Request | Improvement | Integration |
|---|---|---|
| CR-001 | Centralized credential verification and additional authentication tests | PR #17 |
| CR-002 | Lecturer-only PDF assessment report export (FR-008) | PR #18 |
| CR-003 | Composite database index for portfolio retrieval | PR #16 |
| CR-004 | Facial recognition login rejected | Issue #15 |

All four Change Requests are closed.

### 16.2 Verification Results

- Authentication tests: 13/13 passed.
- Portfolio tests: 9/9 passed.
- Assessment tests: 16/16 passed.
- PDF export tests: 6/6 passed.
- Integrated regression: 44/44 passed.
- Failures, errors and skipped tests: 0.
- Requirements mapped: 13/13.
- Configuration items: 25.
- Change Request closure rate: 100%.

CR-003 recorded an 81.04% reduction in median query
execution time in an isolated synthetic benchmark.

Latest approved product integration:
1abfbca1803e483864cbe68762a36cb55d7d903b

Post-merge CI:
https://github.com/zulhylmy/EduTrack-SCM/actions/runs/50274760995

### 16.3 Installation and Database Update

Install the pinned dependencies from requirements.txt.

For an existing database, create a backup before
applying the updated schema.

Preserve existing records and verify database
integrity after initialization.

### 16.4 Supporting Configuration Records

- [CI Register](CI_Register.md)
- [SRS](SRS.md)
- [Traceability Matrix](reports/Requirement_Traceability_Matrix.md)
- [Final CSA Report](reports/csa/CSA_Report_v1.1.0.md)
- [Configuration Change Log](reports/csa/Configuration_Change_Log.csv)
- [CR Status History](reports/csa/CR_Status_History.csv)

### 16.5 Known Limitations

- Authentication defect reproduction was simulated.
- The query benchmark does not measure overall website latency.
- Historical non-functional checks were not all repeated.
- PDF standard fonts may have limited Unicode support.
- Comprehensive penetration and concurrent load testing
  were not performed.

### 16.6 Release Approval Checklist

- [x] Original baselines preserved.
- [x] All Change Requests formally decided and closed.
- [x] Three approved changes integrated into develop.
- [x] Integrated regression completed.
- [x] Controlled merge conflict resolved locally.
- [x] CSA Report generated.
- [ ] Final release candidate CI verified.
- [ ] Final release peer approval recorded.
- [ ] PM release authorization recorded.
- [ ] Release promoted to protected main.
- [ ] Official v1.1.0 tag established.

Release decision: Pending final approval.

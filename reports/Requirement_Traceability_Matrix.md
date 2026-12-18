
# EduTrack - Requirement Traceability Matrix (RTM)

## Document Information

| Item | Details |
|---|---|
| Project | EduTrack - Student Portfolio & Assessment Management System |
| Document | Requirement Traceability Matrix |
| Version | 0.4 |
| Product Version | 1.1.0 (Target release) |
| Prepared by | Zulhylmy - Project Manager |
| Responsible Reviewer | Haziqah - QA Lead |
| Date | 17 December 2026 |
| Reference | REQ-001 (SRS Version 1.1) |
| Development Branch | feature/release-v1.1.0-preparation |
| Status | Pending QA Review |

## Historical Record Notice

Sections 1-15 preserve the original development
verification and review history.

The official baselines v1.0.0-req,
v1.0.0-des and v1.0.0-prod are now established.

Section 16 records the current CR-002 update.
Final consolidated traceability and regression
results will be recorded during release preparation.

## 1. Purpose

The Requirement Traceability Matrix establishes
traceability between the approved software
requirements, source code implementation,
test cases and verification evidence.

It ensures that each requirement is addressed
during software development and verified before
establishing the official Product Baseline.

The RTM also supports configuration identification,
change impact analysis, quality assurance and
configuration status accounting.

## 2. Reference Documents

| Reference | Document |
|---|---|
| REQ-001 | Software Requirements Specification Version 1.0 |
| DES-001 | System Architecture Document |
| DES-002 | Entity Relationship Diagram |
| DES-003 | UML Use Case Diagram |
| DES-004 | Software Design Document |
| QA Test Report | QA_Test_Report.md |
| Automated Test Results | test_results.xml |

The design documents are referenced as development
design artifacts. Their formal baseline approval
must be verified separately.

## 3. User Requirement Traceability

| User Requirement ID | Description | Functional Requirement | Use Case |
|---|---|---|---|
| UR-001 | Student and lecturer login | FR-001, FR-002 | UC-001 |
| UR-002 | Add portfolio entry | FR-003 | UC-002 |
| UR-003 | View own portfolio | FR-004 | UC-003 |
| UR-004 | Review student portfolio | FR-005 | UC-004 |
| UR-005 | Record marks and feedback | FR-006, FR-007 | UC-005 |

## 4. Functional Requirement Traceability Matrix

| Requirement ID | Requirement Description | Implementation File | Function | Test Case ID | Result |
|---|---|---|---|---|---|
| FR-001 | Allow students and lecturers with valid accounts to log in | src/authentication/auth.py | login(), dashboard() | TC-AUTH-001, TC-AUTH-002 | PASS |
| FR-002 | Reject incorrect login details and display an error message | src/authentication/auth.py | login() | TC-AUTH-003 | PASS |
| FR-003 | Allow authenticated students to create and save portfolio entries linked to their accounts | src/portfolio/portfolio.py | add_portfolio() | TC-PORT-001, TC-PORT-003, TC-PORT-004, TC-PORT-005, TC-PORT-006, TC-PORT-007, TC-PORT-008 | PASS |
| FR-004 | Allow students to view only their own portfolio entries | src/portfolio/portfolio.py | my_portfolio() | TC-PORT-002, TC-PORT-005, TC-PORT-006 | PASS |
| FR-005 | Allow lecturers to review student portfolio entries | src/assessment/assessment.py | review_portfolios(), assess_portfolio() | TC-ASS-001, TC-ASS-010, TC-ASS-011, TC-ASS-013 | PASS |
| FR-006 | Allow only lecturers to record marks between 0 and 100 and written feedback | src/assessment/assessment.py | assess_portfolio() | TC-ASS-002, TC-ASS-008, TC-ASS-009, TC-ASS-010, TC-ASS-011, TC-ASS-012, TC-ASS-014, TC-ASS-015 | PASS |
| FR-007 | Reject non-numeric marks and marks outside the range of 0 to 100 | src/assessment/assessment.py | assess_portfolio() | TC-ASS-003, TC-ASS-004, TC-ASS-005, TC-ASS-006, TC-ASS-007 | PASS |

## 5. Non-Functional Requirement Traceability Matrix

| Requirement ID | Requirement Description | Implementation | Verification Method | Actual Result | Status |
|---|---|---|---|---|---|
| NFR-001 | Display the portfolio list within 2 seconds with 100 entries and one active user during local testing | portfolio.py, my_portfolio.html, db.py | Browser performance testing using Chrome DevTools | Average: 410.67 ms; Maximum: 433 ms | PASS |
| NFR-002 | Store passwords as salted hashes using a dedicated password-hashing library | database/seed.py, src/authentication/auth.py | Werkzeug password hash and salt verification | 13/13 checks passed; scrypt algorithm | PASS |
| NFR-003 | Retain saved portfolio entries, marks and feedback after application restart | database/db.py, database/schema.sql, portfolio.py, assessment.py | Application restart and SQLite persistence verification | Portfolio, marks and feedback retained | PASS |
| NFR-004 | Display labels for input fields and clear error messages for invalid input | login.html, add_portfolio.html, assess_portfolio.html and corresponding backend modules | Automated HTML label and validation message verification | 6/6 checks passed | PASS |
| NFR-005 | Organise authentication, portfolio and assessment logic into separate, clearly named modules | app.py, src/authentication/, src/portfolio/, src/assessment/ | Modular architecture, import and syntax verification | 20/20 checks passed; 14 Python files checked | PASS |

## 6. Automated Test Case Traceability

### 6.1 Authentication Module

Test file: tests/test_auth.py

| Test Case ID | Test Scenario | Related Requirement or Control | Result |
|---|---|---|---|
| TC-AUTH-001 | Valid student login | FR-001 | PASS |
| TC-AUTH-002 | Valid lecturer login | FR-001 | PASS |
| TC-AUTH-003 | Invalid password | FR-002 | PASS |
| TC-AUTH-004 | Unauthenticated access | Authentication access control | PASS |
| TC-AUTH-005 | Student access to lecturer dashboard | Role-based access control | PASS |
| TC-AUTH-006 | Lecturer access to student dashboard | Role-based access control | PASS |
| TC-AUTH-007 | Logout and session clearance | Session management | PASS |
| TC-AUTH-008 | Invalid CSRF token | CSRF protection | PASS |

### 6.2 Portfolio Management Module

Test file: tests/test_portfolio.py

| Test Case ID | Test Scenario | Related Requirement or Control | Result |
|---|---|---|---|
| TC-PORT-001 | Create valid portfolio | FR-003 | PASS |
| TC-PORT-002 | View own portfolio only | FR-004 | PASS |
| TC-PORT-003 | Empty portfolio title | FR-003, NFR-004 | PASS |
| TC-PORT-004 | Empty portfolio description | FR-003, NFR-004 | PASS |
| TC-PORT-005 | Lecturer access restriction | FR-003, FR-004 | PASS |
| TC-PORT-006 | Unauthenticated portfolio access | FR-003, FR-004 | PASS |
| TC-PORT-007 | Invalid CSRF token | CSRF protection | PASS |
| TC-PORT-008 | Student ID manipulation | FR-003 | PASS |
| TC-PORT-009 | Database persistence | NFR-003 (Supporting Test) | PASS |

### 6.3 Assessment Management Module

Test file: tests/test_assessment.py

| Test Case ID | Test Scenario | Related Requirement or Control | Result |
|---|---|---|---|
| TC-ASS-001 | Review student portfolios | FR-005 | PASS |
| TC-ASS-002 | Save valid assessment | FR-006 | PASS |
| TC-ASS-003 | Negative marks (-1) | FR-007 | PASS |
| TC-ASS-004 | Marks above 100 (101) | FR-007 | PASS |
| TC-ASS-005 | Non-numeric marks | FR-007 | PASS |
| TC-ASS-006 | Decimal marks | Integer marks design rule | PASS |
| TC-ASS-007 | Empty marks | FR-007, NFR-004 | PASS |
| TC-ASS-008 | Empty feedback | FR-006, NFR-004 | PASS |
| TC-ASS-009 | Duplicate assessment | One-assessment-per-entry design rule | PASS |
| TC-ASS-010 | Student access restriction | FR-005, FR-006 | PASS |
| TC-ASS-011 | Unauthenticated access | FR-005, FR-006 | PASS |
| TC-ASS-012 | Invalid CSRF token | CSRF protection | PASS |
| TC-ASS-013 | Non-existent portfolio | FR-005, FR-006 | PASS |
| TC-ASS-014 | Minimum valid marks (0) | FR-006 | PASS |
| TC-ASS-015 | Maximum valid marks (100) | FR-006 | PASS |
| TC-ASS-016 | Assessment history and persistence | FR-006, NFR-003 (Supporting Test) | PASS |

The integer marks rule and the maximum of one
assessment per portfolio entry are design
decisions documented in the revised design.

These decisions remain subject to formal
design review and approval.

## 7. Non-Functional Verification Traceability

| Verification ID | Requirement | Verification Activity | Actual Result |
|---|---|---|---|
| VT-PERF-001 | NFR-001 | Local portfolio page performance with 100 entries and one active user | PASS |
| VT-SEC-001 | NFR-002 | Password hashing and salt verification | 13/13 PASS |
| VT-REL-001 | NFR-003 | Portfolio and assessment retrieval after application restart | PASS |
| VT-USAB-001 | NFR-004 | Input labels and clear validation messages | 6/6 PASS |
| VT-MAIN-001 | NFR-005 | Modular structure, imports and syntax | 20/20 PASS |

The independent database connection tests
provide additional persistence evidence.

The application restart verification is the
primary evidence for NFR-003.

## 8. Requirement Evidence Matrix

| Requirement ID | Supporting Evidence |
|---|---|
| FR-001 | Evidence_65_07_Authentication_Test_Verification.webp |
| FR-002 | Evidence_65_07_Authentication_Test_Verification.webp |
| FR-003 | Evidence_66_04B_Portfolio_Submission_Success.webp; Evidence_66_06_Portfolio_Regression_Testing.webp |
| FR-004 | Evidence_66_06_Portfolio_Regression_Testing.webp |
| FR-005 | Evidence_67_04C_Assessment_Success.webp; Evidence_67_07_Assessment_Regression_Testing.webp |
| FR-006 | Evidence_67_04C_Assessment_Success.webp; Evidence_67_04D_View_Assessment.webp; Evidence_67_07_Assessment_Regression_Testing.webp |
| FR-007 | Evidence_67_07_Assessment_Regression_Testing.webp |
| NFR-001 | Evidence_68_03A_Performance_Test_Setup.webp; Evidence_68_03B_Performance_Test_Result.webp |
| NFR-002 | Evidence_68_04_Password_Security_Verification.webp |
| NFR-003 | Evidence_68_05A_Portfolio_Persistence.webp; Evidence_68_05B_Assessment_Persistence.webp |
| NFR-004 | Evidence_68_06_Usability_Verification.webp |
| NFR-005 | Evidence_68_07_Maintainability_Verification.webp |

Additional final regression evidence:

- Evidence_68_08_Final_Regression_Testing.webp
- [JUnit XML Test Report](test_results.xml)
- [Quality Assurance Test Report](QA_Test_Report.md)

Evidence filenames are references to the
screenshots collected for the assignment report.

They do not imply that the screenshots have
already been uploaded to the GitHub repository.

## 9. Requirement Verification Summary

| Requirement Type | Total | Implemented | Tested | Passed |
|---|---|---|---|---|
| Functional Requirements | 7 | 7 | 7 | 7 |
| Non-Functional Requirements | 5 | 5 | 5 | 5 |
| Total | 12 | 12 | 12 | 12 |

Requirement traceability coverage:

    (Requirements mapped to verification / Total requirements) x 100
    = (12 / 12) x 100
    = 100%

Requirement verification pass rate:

    (Requirements passing selected tests / Total requirements) x 100
    = (12 / 12) x 100
    = 100%

These percentages refer to requirement
traceability and verification results.

They do not represent complete source code
coverage or guarantee defect-free software.

## 10. Automated Regression Testing Summary

| Module | Total Tests | Passed | Failed |
|---|---|---|---|
| Authentication | 8 | 8 | 0 |
| Portfolio Management | 9 | 9 | 0 |
| Assessment Management | 16 | 16 | 0 |
| Total | 33 | 33 | 0 |

Final regression execution time: 10.37 seconds

Pytest exit code: 0

Test execution date: 15 December 2026

## 11. Configuration Change Impact Analysis

The RTM supports Configuration Change Control
by identifying affected requirements,
implementation files and test cases.

For any proposed change after baseline approval:

1. Submit a formal Change Request.
2. Identify the affected requirement IDs.
3. Review the affected design documents.
4. Identify the affected source code modules.
5. Identify existing test cases requiring updates.
6. Assess security and database impacts.
7. Obtain the required change approval.
8. Implement the approved change.
9. Execute relevant tests and regression testing.
10. Update the RTM and related configuration items.
11. Record the approved configuration changes.

No change to an established baseline should
be made without following the defined
configuration control procedure.

## 12. Verification Limitations

- Performance verification was conducted locally
  using one active user and 100 portfolio entries.
- The first performance trial has screenshot
  evidence, while the remaining two trial values
  were reported by the tester.
- Security testing was limited to selected
  authentication, authorization, password hashing
  and CSRF scenarios.
- Usability verification focused on form labels
  and validation messages.
- Maintainability verification focused on
  modular structure, imports and syntax.
- Formal QA approval is not yet recorded.
- Design baseline approval is not yet verified.

## 13. Review and Approval

| Role | Name | Decision | Date |
|---|---|---|---|
| Project Manager | Zulhylmy | RTM prepared | 2026-12-15 |
| QA Lead | Haziqah | Pending Review | Pending |
| Product Baseline Approval - PM | Zulhylmy | Pending QA Approval | Pending |

QA review reference: https://github.com/zulhylmy/EduTrack-SCM/pull/5#pullrequestreview-6373939926

Reviewed product commit: Pending

Product Baseline tag: v1.0.0-prod (Planned)

Baseline status: Not Established

## 14. Revision History

| Version | Date | Author | Description | Status |
|---|---|---|---|---|
| 0.1 | 2026-12-15 | Zulhylmy | Initial traceability matrix mapping all 12 SRS requirements to implementation, test cases and verification evidence | Pending QA Review |
| 0.2 | 2026-12-17 | Zulhylmy | Addressed QA review findings | Pending QA Review |


## 15. QA Review Clarifications

Review date: 17 December 2026

### 15.1 Requirement Version

The approved requirement document is REQ-001,
SRS Version 1.0.

The product branch previously contained Version 0.1.
The approved revision has now been synchronized
from the project documentation branch.

Source revision: 6c79b50

PM approval evidence:
https://github.com/zulhylmy/EduTrack-SCM/issues/2#issuecomment-7584176376

The official Requirement Baseline tag remains pending.

### 15.2 Regression Testing Records

| Testing Activity | Tester | Date | Result |
|---|---|---|---|
| Local development regression | Zulhylmy | 2026-12-15 | 33 passed, 0 failed |
| Independent QA regression | Haziqah | 2026-12-16 | 33 passed, 0 failed |
| Automated CI verification | GitHub Actions | 2026-12-17 | Success |

The existing test_results.xml and execution time
of 10.37 seconds represent the original local
development regression test.

Independent QA review evidence:
https://github.com/zulhylmy/EduTrack-SCM/pull/5#pullrequestreview-6373939926

The exact independent QA tested commit and execution
duration require confirmation from the QA Lead.

### 15.3 Performance Evidence

| Trial | Load Time | Evidence |
|---|---|---|
| Trial 1 | 400 ms | Screenshot |
| Trial 2 | 399 ms | Tester-reported measurement |
| Trial 3 | 433 ms | Tester-reported measurement |
| Average | 410.67 ms | Calculated average |

Only Trial 1 has individual screenshot evidence.
Trials 2 and 3 have no separate screenshots.

The screenshot-supported result of 400 ms meets
the NFR-001 limit of 2000 ms under the documented
test conditions of 100 entries and one active user.

Independent performance verification may be
conducted if required by the QA Lead.

### 15.4 CI Pipeline Verification

Workflow: .github/workflows/ci.yml
Contributor: Haziqah
Integration commit: 90f8e5b

Merged workflow PR:
https://github.com/zulhylmy/EduTrack-SCM/pull/7

Successful CI execution:
https://github.com/zulhylmy/EduTrack-SCM/actions/runs/49985281884

The latest release candidate must undergo CI
verification before Product Baseline establishment.

### 15.5 Approval Status

This document revision addresses the QA review
findings and remains pending formal QA re-review.

The Product Baseline is not yet established.


## 16. CR-002 Traceability Update

Approval record: https://github.com/zulhylmy/EduTrack-SCM/issues/13#issuecomment-7803394056

### Requirement Mapping

| Item | Reference |
|---|---|
| Change Request | CR-002 / Issue #13 |
| User Requirement | UR-006 |
| Functional Requirement | FR-008 |
| Use Case | UC-006 |
| Design | DES-001, DES-003, DES-004 |
| Implementation | src/assessment/assessment.py |
| Function | export_assessment_pdf() |
| Interface | templates/assessment_history.html |
| Dependencies | requirements.txt |
| Test File | tests/test_assessment.py |
| Test Evidence | cr002_pdf_test_results.xml |
| Local Verification | 6/6 PASS |
| QA Review | Pending |

### PDF Test Case Traceability

| Test ID | Scenario | Result |
|---|---|---|
| TC-PDF-001 | Lecturer PDF download | PASS |
| TC-PDF-002 | PDF content accuracy | PASS |
| TC-PDF-003 | Unauthenticated access | PASS |
| TC-PDF-004 | Student access denied | PASS |
| TC-PDF-005 | Missing assessment | PASS |
| TC-PDF-006 | Export PDF button | PASS |

### Updated Requirement Count

- Functional requirements: 8
- Non-functional requirements: 5
- Total identified requirements: 13

FR-008 has passed targeted local verification.
Final integrated verification remains pending.


## 17. Consolidated Release Traceability

Target release: v1.1.0

Sections 1-16 retain historical development
and verification records. This section records
the current integrated release candidate.

| Requirement | Design CI | Implementation | Verification Evidence | Related CR |
|---|---|---|---|---|
| FR-001 | DES-001, DES-003, DES-004 | src/authentication/auth.py | Valid login and additional login recovery tests | CR-001 |
| FR-002 | DES-004 | src/authentication/auth.py | Invalid password, unknown user, empty password and whitespace tests | CR-001 |
| FR-003 | DES-002, DES-003, DES-004 | src/portfolio/portfolio.py | Portfolio creation and validation tests | None |
| FR-004 | DES-002, DES-003, DES-004 | src/portfolio/portfolio.py | Portfolio ownership tests | CR-003 supporting regression |
| FR-005 | DES-001, DES-003, DES-004 | src/assessment/assessment.py | Lecturer portfolio review tests | None |
| FR-006 | DES-002, DES-003, DES-004 | src/assessment/assessment.py | Assessment creation and access tests | None |
| FR-007 | DES-004 | src/assessment/assessment.py | Invalid and boundary marks tests | None |
| FR-008 | DES-001, DES-003, DES-004 | src/assessment/assessment.py, templates/assessment_history.html | TC-PDF-001 to TC-PDF-006 | CR-002 |
| NFR-001 | DES-001, DES-004 | database/schema.sql, src/portfolio/portfolio.py | Baseline page timing and CR-003 query benchmark | CR-003 |
| NFR-002 | DES-001, DES-004 | database/seed.py, src/authentication/auth.py | Baseline hash verification and authentication regression | CR-001 |
| NFR-003 | DES-002, DES-004 | database/db.py, database/schema.sql | Persistence tests and database integrity evidence | CR-003 |
| NFR-004 | DES-004 | templates/ | Baseline usability checks and validation regression | CR-001, CR-002 |
| NFR-005 | DES-001, DES-004 | app.py, src/ | Baseline modular structure checks and regression | CR-001, CR-002 |

### Current Automated Regression Results

| Module | Tests | Passed | Failed |
|---|---:|---:|---:|
| Authentication | 13 | 13 | 0 |
| Portfolio | 9 | 9 | 0 |
| Assessment | 16 | 16 | 0 |
| PDF Export | 6 | 6 | 0 |
| Total | 44 | 44 | 0 |

Evidence: [Integrated Test Results](cr002_integrated_results.xml)

Pytest duration: 13.75 seconds.
JUnit duration: 13.665 seconds.

PR #18 CI:
https://github.com/zulhylmy/EduTrack-SCM/actions/runs/50046231602

### Change Request Traceability

| CR | Requirement | Integration / Decision Evidence |
|---|---|---|
| CR-001 | FR-001, FR-002, NFR-002 | PR #17 / Issue #12 |
| CR-002 | UR-006, FR-008 | PR #18 / Issue #13 |
| CR-003 | NFR-001, NFR-003 | PR #16 / Issue #14 |
| CR-004 | Proposed enhancement excluded | Issue #15 - Rejected |

### Traceability Summary

- Functional requirements identified: 8
- Non-functional requirements identified: 5
- Total requirements mapped: 13
- Requirement traceability mapping: 13/13 (100%)
- Integrated automated tests: 44/44 passed locally

The mapping rate is not a source-code coverage rate.

Historical non-functional verification results
remain supporting evidence. The entire original
non-functional verification procedure has not
been independently repeated for this release.

Final release verification remains pending.

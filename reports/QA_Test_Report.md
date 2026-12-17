
# EduTrack - Quality Assurance Test Report

## Document Information

| Item | Details |
|---|---|
| Project | EduTrack - Student Portfolio & Assessment Management System |
| Document | Quality Assurance Test Report |
| Version | 0.2 |
| Product Version | 0.1.0 (Development) |
| Prepared by | Zulhylmy - Project Manager |
| Responsible Reviewer | Haziqah - QA Lead |
| Date | 17 December 2026 |
| Status | Pending QA Review |
| Reference | REQ-001 (SRS Version 1.0) |
| Development Branch | feature/initial-product |

## 1. Purpose

This report documents the software verification
and testing activities conducted for EduTrack.

The purpose is to verify that the system meets
the functional and non-functional requirements
specified in the Software Requirements
Specification (SRS) Version 1.0.

The report supports the preparation of the
official Product Baseline after formal
QA verification and approval.

## 2. Testing Scope

The following application modules were tested:

- Authentication Module
- Portfolio Management Module
- Assessment Management Module
- Database Integration
- User Interface
- Role-Based Access Control
- Session Management
- Input Validation
- CSRF Protection

## 3. Testing Environment

| Component | Details |
|---|---|
| Operating System | Windows |
| Python | 3.12.1 |
| Flask | 3.1.3 |
| SQLite | 3.43.1 |
| pytest | 9.2.0 |
| Werkzeug | 3.1.9 |
| IDE | Visual Studio Code |
| Browser | Google Chrome |
| Development Server | Localhost:5000 |
| Performance Test Server | Localhost:5001 |
| Automated Test Database | Isolated temporary SQLite database |

## 4. Testing Methods

The following testing methods were applied:

1. Functional Testing
2. Automated Testing
3. Regression Testing
4. Negative Testing
5. Boundary Value Analysis
6. Authorization Testing
7. Database Persistence Testing
8. Performance Testing
9. Password Security Verification
10. Usability Verification
11. Modular Architecture Verification
12. Static Analysis

## 5. Functional Testing Results

### 5.1 Authentication Module

Test source: tests/test_auth.py

| Test Case ID | Test Scenario | Result |
|---|---|---|
| TC-AUTH-001 | Valid student login | PASS |
| TC-AUTH-002 | Valid lecturer login | PASS |
| TC-AUTH-003 | Invalid password rejection | PASS |
| TC-AUTH-004 | Unauthenticated access | PASS |
| TC-AUTH-005 | Student access restriction | PASS |
| TC-AUTH-006 | Lecturer access restriction | PASS |
| TC-AUTH-007 | Logout and session clearance | PASS |
| TC-AUTH-008 | Invalid CSRF token | PASS |

Total: 8 test cases

Passed: 8

Failed: 0

### 5.2 Portfolio Management Module

Test source: tests/test_portfolio.py

| Test Case ID | Test Scenario | Result |
|---|---|---|
| TC-PORT-001 | Create valid portfolio | PASS |
| TC-PORT-002 | View own portfolio | PASS |
| TC-PORT-003 | Empty portfolio title | PASS |
| TC-PORT-004 | Empty portfolio description | PASS |
| TC-PORT-005 | Lecturer access restriction | PASS |
| TC-PORT-006 | Unauthenticated access | PASS |
| TC-PORT-007 | Invalid CSRF token | PASS |
| TC-PORT-008 | Student ID manipulation | PASS |
| TC-PORT-009 | Database persistence | PASS |

Total: 9 test cases

Passed: 9

Failed: 0

### 5.3 Assessment Management Module

Test source: tests/test_assessment.py

| Test Case ID | Test Scenario | Result |
|---|---|---|
| TC-ASS-001 | Review student portfolios | PASS |
| TC-ASS-002 | Save valid assessment | PASS |
| TC-ASS-003 | Negative marks (-1) | PASS |
| TC-ASS-004 | Marks above 100 (101) | PASS |
| TC-ASS-005 | Non-numeric marks | PASS |
| TC-ASS-006 | Decimal marks | PASS |
| TC-ASS-007 | Empty marks | PASS |
| TC-ASS-008 | Empty feedback | PASS |
| TC-ASS-009 | Duplicate assessment prevention | PASS |
| TC-ASS-010 | Student access restriction | PASS |
| TC-ASS-011 | Unauthenticated access | PASS |
| TC-ASS-012 | Invalid CSRF token | PASS |
| TC-ASS-013 | Non-existent portfolio | PASS |
| TC-ASS-014 | Minimum valid marks (0) | PASS |
| TC-ASS-015 | Maximum valid marks (100) | PASS |
| TC-ASS-016 | Assessment history and persistence | PASS |

Total: 16 test cases

Passed: 16

Failed: 0

### 5.4 Functional Requirements Summary

| Requirement ID | Description | Result |
|---|---|---|
| FR-001 | Valid user login | PASS |
| FR-002 | Invalid login rejection | PASS |
| FR-003 | Create and save portfolio entries | PASS |
| FR-004 | View own portfolio entries | PASS |
| FR-005 | Review student portfolio entries | PASS |
| FR-006 | Record marks and written feedback | PASS |
| FR-007 | Reject invalid assessment marks | PASS |

All seven functional requirements passed
the selected verification tests.

## 6. Non-Functional Testing Results

### 6.1 NFR-001 - Performance

Requirement:

The portfolio list shall be displayed within
2 seconds when tested locally with 100
portfolio entries and one active user.

Testing conditions:

- Portfolio entries: 100
- Active users: 1
- Environment: Localhost
- Browser cache: Disabled
- Network throttling: None
- Measurement: Browser page load time

| Trial | Actual Load Time | Maximum Limit | Result |
|---|---|---|---|
| Trial 1 | 400 ms | 2000 ms | PASS |
| Trial 2 | 399 ms | 2000 ms | PASS |
| Trial 3 | 433 ms | 2000 ms | PASS |
| Average | 410.67 ms | 2000 ms | PASS |

Minimum load time: 399 ms

Maximum load time: 433 ms

The first trial was captured in a screenshot.
The second and third trials were recorded
from the tester's reported measurements.

Overall Result: PASS

### 6.2 NFR-002 - Security

Requirement:

Passwords shall be stored as salted hashes
using a dedicated password-hashing library.

Password hashing library: Werkzeug

Hashing algorithm: scrypt

The following checks were completed:

- Passwords are not stored as plaintext.
- Salt values are present.
- Correct passwords can be verified.
- Incorrect passwords are rejected.
- Identical passwords generate different hashes
  when independently salted.

Checks passed: 13/13

Overall Result: PASS

### 6.3 NFR-003 - Reliability

Requirement:

Successfully saved portfolio entries, marks
and feedback shall remain available after
the application is restarted.

The Flask application was restarted and
existing records were retrieved.

| Verification Item | Result |
|---|---|
| Portfolio title retained | PASS |
| Portfolio description retained | PASS |
| Student account association retained | PASS |
| Lecturer account association retained | PASS |
| Assessment marks (85/100) retained | PASS |
| Written feedback retained | PASS |

Overall Result: PASS

### 6.4 NFR-004 - Usability

Requirement:

Each form shall display a label for every
input field and a clear error message
when invalid data is submitted.

| Test Case ID | Verification | Result |
|---|---|---|
| TC-USAB-001 | Login form input labels | PASS |
| TC-USAB-002 | Login error message | PASS |
| TC-USAB-003 | Portfolio form input labels | PASS |
| TC-USAB-004 | Portfolio error messages | PASS |
| TC-USAB-005 | Assessment form input labels | PASS |
| TC-USAB-006 | Assessment error messages | PASS |

Checks passed: 6/6

Overall Result: PASS

### 6.5 NFR-005 - Maintainability

Requirement:

The source code shall organise authentication,
portfolio and assessment logic into separate,
clearly named modules.

| Verification Area | Checks Passed |
|---|---|
| Authentication Module | 5/5 |
| Portfolio Module | 5/5 |
| Assessment Module | 5/5 |
| Supporting Architecture | 5/5 |
| Total | 20/20 |

Python source files checked: 14

All checked Python source files
had valid syntax.

The application uses separate Flask Blueprints
for authentication, portfolio management
and assessment management.

Overall Result: PASS

### 6.6 Non-Functional Requirements Summary

| Requirement ID | Description | Result |
|---|---|---|
| NFR-001 | Performance | PASS |
| NFR-002 | Security | PASS |
| NFR-003 | Reliability | PASS |
| NFR-004 | Usability | PASS |
| NFR-005 | Maintainability | PASS |

## 7. Code Quality Verification

During development, Visual Studio Code
reported 16 Pylance import warnings.

The warnings were resolved by opening the
correct project workspace and selecting
the project's Python virtual environment.

| Metric | Before | After |
|---|---|---|
| Errors displayed | 0 | 0 |
| Warnings displayed | 16 | 0 |

No application source code changes were
required to resolve these import warnings.

Zero displayed warnings do not guarantee
that the software is free from defects.

## 8. Final Regression Testing

Final test execution date: 15 December 2026

Command:

    python -m pytest tests/ -v --junitxml=reports/test_results.xml

| Module | Total | Passed | Failed |
|---|---|---|---|
| Authentication | 8 | 8 | 0 |
| Portfolio Management | 9 | 9 | 0 |
| Assessment Management | 16 | 16 | 0 |
| Total | 33 | 33 | 0 |

Test pass rate: 100%

Execution time: 10.37 seconds

Pytest exit code: 0

JUnit XML Report: [test_results.xml](test_results.xml)

The XML report was generated from the
actual local regression testing session.

## 9. Defect and Issue Summary

| Issue | Resolution | Status |
|---|---|---|
| Missing authentication Blueprint registration | Restored authentication Blueprint | Resolved |
| Pylance import warnings | Corrected workspace and interpreter configuration | Resolved |
| Failed final automated tests | None observed | No failures |

HTTP 403 responses during unauthorized
access testing were expected behaviour
and were not classified as defects.

No unresolved failures were observed in
the final automated test suite.

## 10. Testing Evidence

The following evidence references support
the recorded verification results.

| Verification Activity | Evidence Filename |
|---|---|
| Authentication Testing | Evidence_65_07_Authentication_Test_Verification.webp |
| Portfolio Regression Testing | Evidence_66_06_Portfolio_Regression_Testing.webp |
| Assessment Regression Testing | Evidence_67_07_Assessment_Regression_Testing.webp |
| Code Quality Before | Evidence_68_01_Code_Quality_Before.webp |
| Code Quality After | Evidence_68_02_Code_Quality_After.webp |
| Performance Test Setup | Evidence_68_03A_Performance_Test_Setup.webp |
| Performance Test Result | Evidence_68_03B_Performance_Test_Result.webp |
| Password Security Verification | Evidence_68_04_Password_Security_Verification.webp |
| Portfolio Persistence | Evidence_68_05A_Portfolio_Persistence.webp |
| Assessment Persistence | Evidence_68_05B_Assessment_Persistence.webp |
| Usability Verification | Evidence_68_06_Usability_Verification.webp |
| Maintainability Verification | Evidence_68_07_Maintainability_Verification.webp |
| Final Regression Testing | Evidence_68_08_Final_Regression_Testing.webp |

These screenshots are referenced for
inclusion in the assignment report.

## 11. Testing Limitations

- Performance testing was conducted locally
  using one active user.
- Concurrent user load testing was not performed.
- Security verification focused on password
  hashing, authentication, access control
  and selected CSRF scenarios.
- A comprehensive penetration test
  was not performed.
- Database recovery after file corruption
  was not tested.
- Usability verification focused on form
  labels and validation messages.
- Maintainability verification focused on
  modular structure, imports and syntax.
- Automated test results do not establish
  complete source code coverage.

## 12. Test Conclusion

EduTrack passed all 33 automated functional
and regression test cases.

The selected verification activities also
supported all five non-functional requirements.

All seven functional requirements and five
non-functional requirements passed the
tests conducted under the documented conditions.

The development version is ready for formal
QA review.

The official Product Baseline must not
be established until the required reviews,
approvals and configuration control
procedures have been completed.

## 13. QA Review and Approval

| Role | Name | Decision | Date |
|---|---|---|---|
| Prepared by - Project Manager | Zulhylmy | Report prepared | 2026-12-15 |
| QA Lead | Haziqah | Pending Review | Pending |
| Product Baseline Approval - PM | Zulhylmy | Pending QA Approval | Pending |

QA review reference: https://github.com/zulhylmy/EduTrack-SCM/pull/5#pullrequestreview-6373939926

Reviewed product commit: Pending

Product Baseline tag: v1.0.0-prod (Planned)

Baseline status: Not Established

## 14. Revision History

| Version | Date | Author | Description | Status |
|---|---|---|---|---|
| 0.1 | 2026-12-15 | Zulhylmy | Initial QA test report based on actual functional and non-functional verification results | Pending QA Review |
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

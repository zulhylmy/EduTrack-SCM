# EduTrack - Configuration Status Accounting Report

Document ID: CM-006
Document Version: 0.2
Target Product Version: v1.1.0
Prepared by: Zulhylmy - Project Manager
Responsible Owner: Shazariza - Configuration Manager
Reporting Date: 18 December 2026
Status: Release Candidate - Pending Final Review

## 1. Executive Summary

All four Change Requests have been evaluated and closed.

Three approved changes were implemented, reviewed,
integrated and verified. One high-risk enhancement
was rejected and retained for configuration auditing.

The final integrated local regression suite recorded
44 passed tests with zero failures, errors or skips.

## 2. Change Request Statistics

| Metric | Result |
|---|---:|
| Total requests | 4 |
| Approved | 3 |
| Rejected | 1 |
| Implemented | 3 |
| Verified | 3 |
| Closed | 4 |
| Open | 0 |
| Approval rate | 75% |
| Closure rate | 100% |
| Lifecycle events | 22 |

## 3. Final Change Request Status

| CR | Decision | Status | PR | Integration |
|---|---|---|---|---|
| CR-001 | Approved | Closed | #17 | a19c846 |
| CR-002 | Approved | Closed | #18 | 1abfbca |
| CR-003 | Approved | Closed | #16 | 683632d |
| CR-004 | Rejected | Closed | N/A | N/A |

Detailed records:

- [Configuration Change Log](Configuration_Change_Log.csv)
- [CR Status History](CR_Status_History.csv)

All recorded lifecycle timestamps use UTC.

## 4. Configuration Item Status

| CI ID | Configuration Item | Owner | Version | Status |
|---|---|---|---|---|
| REQ-001 | Software Requirements Specification | Zulhylmy | 1.1 | FR-008 approved and integrated |
| DOC-001 | Project README | Zulhylmy | 0.3 | Release documentation updated |
| CM-001 | Configuration Item Register | Shazariza | 0.6 | 25 items - Pending final review |
| CM-002 | Baseline Management Plan | Shazariza | 0.4 | Release control updated |
| CM-003 | Requirement Baseline Record | Zulhylmy | 0.4 | FR-008 change history recorded |
| DES-001 | System Architecture Diagram | Fatehah | 0.3 | CR-002 reviewed and integrated |
| DES-002 | Entity Relationship Diagram | Fatehah | 0.2 | Unchanged from v1.0.0 baseline |
| DES-003 | UML Use Case Diagram | Fatehah | 0.3 | UC-006 reviewed and integrated |
| DES-004 | Software Design Document | Fatehah | 0.3 | FR-008 approved; CR-003 supplement pending final review |
| SRC-001 | Authentication Module | Irfan | 1.1.0 candidate | CR-001 integrated and closed |
| SRC-002 | Portfolio Module | Irfan | 0.1.0 | Unchanged from v1.0.0 baseline |
| SRC-003 | Assessment Module | Irfan | 1.1.0 candidate | CR-002 integrated and closed |
| SRC-004 | Main Flask Application | Irfan | 0.1.0 | Unchanged from v1.0.0 baseline |
| SRC-005 | User Interface Templates | Irfan | 1.1.0 candidate | PDF export UI integrated |
| CFG-001 | CI Workflow Configuration | Haziqah | 0.3 | Automated configuration logging pending CI |
| CFG-002 | Software Dependencies | Irfan | 1.1.0 candidate | PDF dependencies integrated |
| CFG-003 | Git Ignore Configuration | Shazariza | 0.1.0 | Unchanged from v1.0.0 baseline |
| TST-001 | Automated Test Cases | Haziqah | 1.1.0 candidate | 44 automated tests passed locally |
| TST-002 | QA Test Results | Haziqah | 1.1.0 candidate | Integrated test evidence recorded |
| TST-003 | Requirement Traceability Matrix | Haziqah | 0.4 | 13 requirements mapped |
| DB-001 | Database Scripts | Irfan | 1.1.0 candidate | CR-003 integrated and closed |
| REL-001 | Release Notes | Shazariza | 0.2 | Release candidate documentation prepared |
| CM-004 | Configuration Change Log | Shazariza | 0.1 | All four CR records closed |
| CM-005 | CR Status History | Shazariza | 0.1 | 22 lifecycle events recorded |
| CM-006 | CSA Report | Shazariza | 0.2 | Final CSA prepared |


Total identified configuration items: 25.

Full register: [CI Register](../../CI_Register.md)

## 5. Baseline Status

| Baseline | Commit | Status |
|---|---|---|
| v1.0.0-req | e1ba6f5dcb30a9e4bd5de2306d5ac7c74d159e7b | Established |
| v1.0.0-des | 34a09f0f5878a34e7b583f73048f322cc2908310 | Established |
| v1.0.0-prod | 48c17495762301a2496abf62d91e7e3eff4a0360 | Established |

| v1.1.0 | Pending | Not yet established |

The original baseline tags remain unchanged.

## 6. End-to-End Traceability

- Functional requirements: 8
- Non-functional requirements: 5
- Requirements mapped: 13/13
- Traceability mapping: 100%

Mapping connects requirements, design, implementation,
verification evidence and Change Requests.

The mapping percentage is not code coverage.

[Requirement Traceability Matrix](../Requirement_Traceability_Matrix.md)

## 7. Integrated Regression Verification

| Module | Passed |
|---|---:|
| Authentication | 13 |
| Portfolio management | 9 |
| Assessment management | 16 |
| PDF export | 6 |
| Total | 44 |

Failures: 0
Errors: 0
Skipped: 0

Original baseline tests: 33
Updated integrated tests: 44
Test count increase: 33.33%

Pytest duration: 13.75 seconds.

[Integrated XML Evidence](../cr002_integrated_results.xml)

## 8. Performance Verification

CR-003 synthetic database benchmark:

| Metric | Before | After |
|---|---:|---:|
| Median query time (ms) | 0.832760 | 0.157917 |
| Returned records | 100 | 100 |

Median query time reduction: 81.04%.

Query result consistency and database integrity passed.

This was a controlled benchmark involving 10,000
synthetic records, not full website response time.

## 9. CI Pipeline Verification

Selected CR integration-related executions:

| CR | PR CI Run | Post-Merge CI Run | Result |
|---|---|---|---|
| CR-001 | [Run 50040580202](https://github.com/zulhylmy/EduTrack-SCM/actions/runs/50040580202) | [Run 50044294150](https://github.com/zulhylmy/EduTrack-SCM/actions/runs/50044294150) | Success |
| CR-002 | [Run 50046231602](https://github.com/zulhylmy/EduTrack-SCM/actions/runs/50046231602) | [Run 50274760995](https://github.com/zulhylmy/EduTrack-SCM/actions/runs/50274760995) | Success |
| CR-003 | [Run 50032893167](https://github.com/zulhylmy/EduTrack-SCM/actions/runs/50032893167) | [Run 50036551808](https://github.com/zulhylmy/EduTrack-SCM/actions/runs/50036551808) | Success |


Selected successful CI executions: 6/6.

This statistic covers the six listed executions,
not the complete repository workflow history.

## 10. Merge Conflict Resolution

Conflicted CI: REL-001 - Release Notes

- Common revision: 93c0b98
- Simulated CM revision: c856c27
- Simulated QA revision: 3fa75ab
- Resolution commit: 81408a6

Both simulated changes were preserved.
Conflict markers were removed and both merge parents
were verified.

The simulation was performed by the Project Manager
and does not represent separate member contributions.

## 11. Known Limitations

- The authentication defect was a controlled simulation.
- Historical non-functional checks were not all repeated.
- Comprehensive penetration and concurrent load testing
  were not performed.
- Final release candidate CI and approval remain pending.

## 12. Final Release Status

All approved changes are integrated into develop.

Latest integrated develop commit:
1abfbca1803e483864cbe68762a36cb55d7d903b

Outstanding activities:

- Final release documentation consolidation.
- Release branch synchronization and verification.
- Final peer review and PM authorization.
- Promotion into protected main.
- Establishment and verification of v1.1.0.

The release is not yet officially baselined.

## 13. Automated Configuration Logging Update

The CI workflow was extended to trigger on
feature and hotfix branch pushes and relevant
pull requests.

Each execution generates a JSON configuration
status artifact containing the commit, actor,
event, branch, run ID and test results.

The workflow requires successful remote execution
before this new logging capability is considered
verified.

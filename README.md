# EduTrack

Document ID: DOC-001
Version: 0.3
Status: Pending Review
Prepared by: Zulhylmy
Responsible Owner: Zulhylmy


## Project Overview

EduTrack is a Student Portfolio and Assessment Management System
for the DEQ3093 Software Configuration Management assignment.

The project uses GitHub to manage configuration items, branches,
baselines, change requests, reviews and automated testing.

## Initial System Scope

- Students and lecturers can log in to their accounts.
- Students can create and view their own portfolio entries.
- Lecturers can review portfolio entries and record marks and feedback.

## Team Roles

| Member | SCM Role | Main Responsibilities |
| --- | --- | --- |
| Zulhylmy | Project Manager | Manage requirements, schedule, PM approvals and report coordination. |
| Irfan | Lead Developer | Implement features, fix defects, manage pull requests and resolve merge conflicts. |
| Shazariza | Configuration Manager | Maintain the CI Register, baselines, branch controls, change log and CSA report. |
| Haziqah | QA Lead | Prepare test cases, perform regression testing and configure automated checks. |
| Fatehah | System / Security Architect | Prepare system designs and analyse the technical and security impacts of changes. |

## System Library Architecture

| Library | Branch | Purpose |
| --- | --- | --- |
| Dynamic | `feature/*` and `hotfix/*` | Individual development and document changes. |
| Controlled | `develop` | Integration and QA testing. |
| Static | `main` | Protected storage for approved releases. |

## Working Process

1. Create a working branch from `develop`.
2. Commit changes with a clear message.
3. Open a pull request to `develop` for peer review.
4. Test the integrated changes and record the tested commit.
5. Merge approved releases into `main` after QA verification.

The four Change Requests were submitted after the initial Product Baseline was frozen.

## Project Documents

- [Software Requirements Specification](SRS.md)

## Configuration Management References

- [Configuration Item Register](CI_Register.md)
- [Baseline Management Plan](Baseline_Plan.md)
- [Requirement Baseline Record](Requirement_Baseline_Record.md)
- [Requirement Approval - Issue #2](https://github.com/zulhylmy/EduTrack-SCM/issues/2)
- [Design Review - PR #3](https://github.com/zulhylmy/EduTrack-SCM/pull/3)
- [Initial Product Review - PR #5](https://github.com/zulhylmy/EduTrack-SCM/pull/5)

## Configuration Status

A completed document, successful test or merged feature
does not automatically establish an official baseline.

Baseline establishment requires formal approval,
integration and verification of the relevant Git tag.

## Version 1.1.0 Release Candidate

Three approved changes have been integrated:

- Authentication improvement and regression tests.
- PDF assessment export for lecturers.
- Database query optimization.

Facial recognition login was rejected by the CCB.

## Configuration and QA Records

- [Release Notes](Release_Notes.md)
- [Configuration Change Log](reports/csa/Configuration_Change_Log.csv)
- [CR Status History](reports/csa/CR_Status_History.csv)
- [CSA Report v1.1.0](reports/csa/CSA_Report_v1.1.0.md)
- [Requirement Traceability Matrix](reports/Requirement_Traceability_Matrix.md)

## Established Baselines

- v1.0.0-req
- v1.0.0-des
- v1.0.0-prod

The subsequent v1.1.0 release awaits final
approval, promotion and tag verification.

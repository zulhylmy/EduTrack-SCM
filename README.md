# EduTrack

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

The four simulated change requests will begin after the initial
product baseline, `v1.0.0-prod`, has been frozen.

## Project Documents

- [Software Requirements Specification](SRS.md)
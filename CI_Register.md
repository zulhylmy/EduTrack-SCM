
# EduTrack - Configuration Item Register

Document ID: CM-001
Version: 0.2
Status: Pending PM Review
Initial draft prepared by: Zulhylmy
Responsible Owner: Shazariza
Last Updated: 17 December 2026

## 1. Purpose

This register identifies and tracks the configuration
items of the EduTrack project, including requirements,
design documents, source code, configuration files,
database scripts and testing documents.

## 2. Identification and Versioning Conventions

- Each configuration item has a unique CI ID.
- CI IDs remain unchanged when items are revised.
- Repository paths are recorded relative to the root.
- Draft documents use 0.x versions.
- The first approved document version is 1.0.
- Development product versions use 0.x.y.
- Official product releases use major.minor.patch.
- TBD means To Be Determined.

## 3. Configuration Item Register

| CI ID | Configuration Item | Repository Path | Responsible Owner | Version | Status |
|---|---|---|---|---|---|
| REQ-001 | Software Requirements Specification | SRS.md | Zulhylmy | 1.0 | PM Approved |
| DOC-001 | Project README | README.md | Zulhylmy | 0.2 | Peer Reviewed |
| CM-001 | Configuration Item Register | CI_Register.md | Shazariza | 0.2 | Pending PM Review |
| CM-002 | Baseline Management Plan | Baseline_Plan.md | Shazariza | 0.2 | Peer Reviewed |
| CM-003 | Requirement Baseline Record | Requirement_Baseline_Record.md | Zulhylmy | 0.2 | Pending Baseline Tagging |
| DES-001 | System Architecture Diagram | design/System_Architecture.md | Fatehah | 0.2 | Peer Reviewed |
| DES-002 | Entity Relationship Diagram | design/ERD.md | Fatehah | 0.2 | Peer Reviewed |
| DES-003 | UML Use Case Diagram | design/Use_Case_Diagram.md, design/Use_Case_Diagram.svg | Fatehah | 0.2 | Peer Reviewed |
| DES-004 | Software Design Document | design/SDD.md | Fatehah | 0.2 | Peer Reviewed |
| SRC-001 | Authentication Module | src/authentication/ | Irfan | 0.1.0 | Tested - Pending Final Review |
| SRC-002 | Portfolio Module | src/portfolio/ | Irfan | 0.1.0 | Tested - Pending Final Review |
| SRC-003 | Assessment Module | src/assessment/ | Irfan | 0.1.0 | Tested - Pending Final Review |
| SRC-004 | Main Flask Application | app.py, src/__init__.py | Irfan | 0.1.0 | Tested - Pending Final Review |
| SRC-005 | User Interface Templates | templates/ | Irfan | 0.1.0 | Tested - Pending Final Review |
| CFG-001 | CI Workflow Configuration | .github/workflows/ci.yml | Haziqah | 0.1 | PM Approved - CI Passed |
| CFG-002 | Software Dependencies | requirements.txt | Irfan | 0.1.0 | Verified |
| CFG-003 | Git Ignore Configuration | .gitignore | Shazariza | 0.1.0 | Verified |
| TST-001 | Automated Test Cases | tests/ | Haziqah | 0.1 | 33 Tests Passed |
| TST-002 | QA Test Results | reports/QA_Test_Report.md, reports/test_results.xml | Haziqah | 0.2 (report) | Pending Final QA Approval |
| TST-003 | Requirement Traceability Matrix | reports/Requirement_Traceability_Matrix.md | Haziqah | 0.2 | Pending Final QA Approval |
| DB-001 | Database Scripts | database/ | Irfan | 0.1.0 | Tested - Pending Final Review |
| REL-001 | Release Notes | TBD | Shazariza | TBD | Planned |

## 4. Configuration Item Summary

| Category | Total |
|---|---|
| Requirement | 1 |
| Project Documentation | 1 |
| Configuration Management | 3 |
| System Design | 4 |
| Source Code | 5 |
| Configuration Files | 3 |
| Testing Documents | 3 |
| Database Scripts | 1 |
| Release Documentation | 1 |
| Total | 22 |

## 5. Configuration Status Definitions

- Planned: Scheduled for development.
- Draft: Prepared but not formally reviewed.
- Pending Review: Awaiting formal review.
- Peer Reviewed: Reviewed and approved by the
  relevant peer reviewer, pending integration.
- Tested: Recorded verification activities passed.
- Verified: Relevant configuration checks completed.
- Approved: Required approval has been recorded.
- Baselined: Included in an official verified
  baseline tag.

Testing and peer review do not automatically
establish an official baseline.

## 6. Repository Location References

The listed paths refer to configuration items
across the current project working branches.

| Configuration Group | Current Branch |
|---|---|
| Requirements and Project Documentation | feature/project-documentation |
| Configuration Item Register | feature/ci-register-update |
| System Design | feature/system-design |
| Product Source Code | feature/initial-product |
| CI Workflow | feature/initial-product |
| QA Documents and Tests | feature/initial-product |

These items will be integrated into the
Controlled Library after the required approvals.

## 7. Review and Verification References

- Requirement approval: Issue #2
- Project documentation review: PR #1
- System design review: PR #3
- Initial product review: PR #5
- CI Register review: PR #6
- CI workflow integration: PR #7

Repository:
https://github.com/zulhylmy/EduTrack-SCM

Latest verified product revision:
d81270c

Latest successful CI execution:
https://github.com/zulhylmy/EduTrack-SCM/actions/runs/49988385429

## 8. Baseline Tracking

| Baseline | Planned Tag | Status | Commit |
|---|---|---|---|
| Requirement | v1.0.0-req | Pending Establishment | TBD |
| Design | v1.0.0-des | Pending Establishment | TBD |
| Product | v1.0.0-prod | Pending Establishment | TBD |

Official baseline status must only be updated
after the baseline tags and target commits
have been verified.

## 9. Configuration Control Rules

- Maintain unique configuration item IDs.
- Record all changes through Git commits.
- Use controlled working branches.
- Obtain required approval before merging.
- Maintain accurate versions and statuses.
- Preserve established baseline tags.
- Record approved and rejected change requests.
- Exclude local databases, passwords, secrets
  and temporary development files.

The responsible owner maintains each item.
Git commit history records actual contributors.

## 10. Revision History

| Version | Author | Description | Status |
|---|---|---|---|
| 0.1 | Zulhylmy | Initial CI Register | Draft |
| 0.2 | Shazariza | Updated CI paths, versions, statuses and verification references | Pending PM Review |

## 11. Approval Record

Configuration Manager: Shazariza
Approval Authority: Zulhylmy - Project Manager
Review Reference: Pull Request #6
Decision: Pending

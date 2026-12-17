# EduTrack - Configuration Item Register

Document ID: CM-001
Version: 0.3
Status: Updated - Pending Release Review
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
- The first approved final document version is 1.0.
- Development product versions use 0.x.y.
- Official product releases use major.minor.patch.
- TBD means To Be Determined.

## 3. Configuration Item Register

| CI ID | Configuration Item | Repository Path | Responsible Owner | Version | Status |
|---|---|---|---|---|---|
| REQ-001 | Software Requirements Specification | SRS.md | Zulhylmy | 1.0 | Baselined - v1.0.0-req |
| DOC-001 | Project README | README.md | Zulhylmy | 0.2 | Baselined - v1.0.0-req |
| CM-001 | Configuration Item Register | CI_Register.md | Shazariza | 0.3 | Updated - Pending Release Review |
| CM-002 | Baseline Management Plan | Baseline_Plan.md | Shazariza | 0.3 | Updated - Pending Release Review |
| CM-003 | Requirement Baseline Record | Requirement_Baseline_Record.md | Zulhylmy | 0.3 | Baseline Verified - Record Pending Review |
| DES-001 | System Architecture Diagram | design/System_Architecture.md | Fatehah | 0.2 | Baselined - v1.0.0-des |
| DES-002 | Entity Relationship Diagram | design/ERD.md | Fatehah | 0.2 | Baselined - v1.0.0-des |
| DES-003 | UML Use Case Diagram | design/Use_Case_Diagram.md, design/Use_Case_Diagram.svg | Fatehah | 0.2 | Baselined - v1.0.0-des |
| DES-004 | Software Design Document | design/SDD.md | Fatehah | 0.2 | Baselined - v1.0.0-des |
| SRC-001 | Authentication Module | src/authentication/ | Irfan | 0.1.0 | Approved for Integration - Product Baseline Pending |
| SRC-002 | Portfolio Module | src/portfolio/ | Irfan | 0.1.0 | Approved for Integration - Product Baseline Pending |
| SRC-003 | Assessment Module | src/assessment/ | Irfan | 0.1.0 | Approved for Integration - Product Baseline Pending |
| SRC-004 | Main Flask Application | app.py, src/__init__.py | Irfan | 0.1.0 | Approved for Integration - Product Baseline Pending |
| SRC-005 | User Interface Templates | templates/ | Irfan | 0.1.0 | Approved for Integration - Product Baseline Pending |
| CFG-001 | CI Workflow Configuration | .github/workflows/ci.yml | Haziqah | 0.2 | Trigger Update - Pending Review |
| CFG-002 | Software Dependencies | requirements.txt | Irfan | 0.1.0 | Verified |
| CFG-003 | Git Ignore Configuration | .gitignore | Shazariza | 0.1.0 | Verified |
| TST-001 | Automated Test Cases | tests/ | Haziqah | 0.1 | 33 Tests Passed - Integrated Regression Passed |
| TST-002 | QA Test Results | reports/QA_Test_Report.md, reports/test_results.xml, reports/integrated_test_results.xml | Haziqah | 0.2 (report) | QA Approved for Integration - Release Verification Pending |
| TST-003 | Requirement Traceability Matrix | reports/Requirement_Traceability_Matrix.md | Haziqah | 0.2 | QA Approved for Integration - Release Verification Pending |
| DB-001 | Database Scripts | database/ | Irfan | 0.1.0 | Approved for Integration - Product Baseline Pending |
| REL-001 | Release Notes | Release_Notes.md | Shazariza | 0.1 | Prepared - Pending Review |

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
- PM Approved for Integration: The Project Manager
  has authorized the item for integration.
- Approved: Required approval has been recorded.
- Baselined: Included in an official verified
  baseline tag.

Testing, peer review and integration approval do
not automatically establish an official baseline.

## 6. Repository Location References

| Configuration Group | Current Location |
|---|---|
| Approved Requirements | main - v1.0.0-req |
| Approved System Design | main - v1.0.0-des |
| Integrated Product | develop |
| CI Register and Baseline Record Updates | feature/release-preparation |
| Release Notes | feature/release-preparation |
| QA Documents and Tests | develop |
| CI Workflow | develop |

Integration references:

- Requirement documentation: PR #1, commit 1ce3a11.
- CI Register: PR #6, commit 1f2b7ee.
- Requirement promotion: PR #8, commit e1ba6f5.
- System design integration: PR #3, commit 352eaca.
- Design promotion: PR #9, commit 34a09f0.
- Initial product integration: PR #5, commit ea2fee7.
- Release Notes preparation: commit 40c3853.

The previously tagged baseline snapshots remain
unchanged. Current document revisions are managed
separately through controlled release preparation.

## 7. Review and Verification References

| Reference | Description |
|---|---|
| Issue #2 | PM requirement approval |
| PR #1 | Project documentation peer review |
| PR #3 | System design peer review |
| PR #5 | Initial product technical and QA review |
| PR #6 | CI Register PM approval and integration |
| PR #7 | CI workflow approval and integration |

Repository:
https://github.com/zulhylmy/EduTrack-SCM

Requirement Approval:
https://github.com/zulhylmy/EduTrack-SCM/issues/2

Project Documentation:
https://github.com/zulhylmy/EduTrack-SCM/pull/1

System Design:
https://github.com/zulhylmy/EduTrack-SCM/pull/3

Initial Product:
https://github.com/zulhylmy/EduTrack-SCM/pull/5

CI Register Approval:
https://github.com/zulhylmy/EduTrack-SCM/pull/6

CI Workflow Integration:
https://github.com/zulhylmy/EduTrack-SCM/pull/7

Latest verified product revision at the time
of this register update:

d81270c

Successful CI execution:
https://github.com/zulhylmy/EduTrack-SCM/actions/runs/49988385429

## 8. Baseline Tracking

| Baseline | Planned Tag | Status | Commit |
|---|---|---|---|
| Requirement | v1.0.0-req | Established | e1ba6f5dcb30a9e4bd5de2306d5ac7c74d159e7b |
| Design | v1.0.0-des | Established | 34a09f0f5878a34e7b583f73048f322cc2908310 |
| Product | v1.0.0-prod | Pending Establishment | TBD |

Official baseline status must only be updated
after the baseline tags and target commits
have been verified.

The approval and integration of the Configuration
Item Register do not establish any official
requirement, design or product baseline.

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
| 0.2 | Shazariza | Updated CI paths, versions, statuses and verification references | Reviewed |
| 0.2 - Approval Record | Zulhylmy | Recorded PM approval and integration of the revised CI Register through PR #6 | PM Approved for Integration |

| 0.3 | Zulhylmy | Recorded established requirement and design baselines and integrated product status | Pending Release Review |

## 11. Approval Record

Configuration Manager: Shazariza

Approval Authority: Zulhylmy - Project Manager

Review Reference: Pull Request #6

Approval Date: 17 December 2026

Reviewed Document Version: 0.2

This historical approval applies to Version 0.2. Version 0.3 remains pending release review.

Decision: Approved for Integration

Integration Status: Merged into feature/project-documentation

Merge Commit: 1f2b7ee

Approval Evidence:
https://github.com/zulhylmy/EduTrack-SCM/pull/6

### Approval Justification

The revised Configuration Item Register has
been reviewed by the Project Manager.

All 22 configuration items have been identified,
existing CI IDs have been retained, and repository
paths, versions and configuration statuses have
been updated.

Review references and CI verification evidence
have also been recorded.

The register is approved for integration into
the project documentation branch.

The final register version and baseline records
will be updated after the remaining formal
reviews and baseline verification procedures
have been completed.

## 12. Outstanding Activities

- Review updated configuration records.
- Review Release Notes.
- Integrated regression testing completed (33/33 PASS).
- Verify the release candidate CI pipeline.
- Record Project Manager release authorization.
- Promote the approved product to main.
- Establish and verify v1.0.0-prod.
- Execute formal Change Requests after Product Baseline establishment.

# EduTrack - Baseline Management Plan

Document ID: CM-002
Version: 0.4
Status: Updated - Pending Release Review
Prepared by: Zulhylmy
Responsible Owner: Shazariza

## 1. Purpose

This document defines how configuration baselines are established, approved and maintained for the EduTrack project.

## 2. System Library Architecture

| Library | Branch | Purpose |
|---|---|---|
| Dynamic | feature/* and hotfix/* | Development and modification of configuration items. |
| Controlled | develop | Integration, peer review and QA verification. |
| Static | main | Storage of approved and protected releases. |

## 3. Official Configuration Baselines

### 3.1 Requirement Baseline

- Tag: v1.0.0-req
- Configuration Items: Approved User Requirements, Functional Requirements and Non-Functional Requirements.
- Main Document: SRS.md
- Approval Authority: Project Manager
- Status: Established
- Baseline commit: e1ba6f5dcb30a9e4bd5de2306d5ac7c74d159e7b

### 3.2 Design Baseline

- Tag: v1.0.0-des
- Configuration Items: System Architecture Diagram, ERD, UML Use Case Diagram and Software Design Document.
- Approval Authority: Project Manager and relevant reviewers
- Status: Established
- Baseline commit: 34a09f0f5878a34e7b583f73048f322cc2908310

### 3.3 Product Baseline

- Tag: v1.0.0-prod
- Configuration Items: Source Code, Database Scripts, QA Test Results and Release Notes.
- Approval Authority: Project Manager after QA verification
- Status: Established
- Baseline commit: 48c17495762301a2496abf62d91e7e3eff4a0360
- Promotion reference: PR #11

## 4. Baseline Control Procedure

1. Complete the required configuration items.
2. Submit the changes through a Pull Request.
3. Perform peer review and QA verification as appropriate.
4. Record the approval decision.
5. Merge approved changes into the controlled branch.
6. Promote the approved baseline contents to the protected main branch.
7. Create the official baseline tag on the approved commit.
8. Record the baseline tag and commit ID in the CI Register.

## 5. Change Control

After the Product Baseline v1.0.0-prod is frozen, all proposed changes must be submitted through formal Change Requests.

Approved changes must follow the appropriate branching, peer review and verification process before integration.


## 6. Approval and Verification Criteria

### Requirement Baseline

- Verify the approved SRS revision.
- Confirm the PM approval record.
- Complete document peer review.
- Integrate the approved requirement documentation.
- Verify the official baseline tag and target commit.

### Design Baseline

- Complete the architecture, ERD, UML and SDD reviews.
- Resolve outstanding technical review findings.
- Record the architect and PM decisions.
- Verify the official design baseline tag.

### Product Baseline

- Complete source code peer review.
- Complete independent QA verification.
- Verify successful CI execution on the release candidate.
- Include database scripts, QA results and Release Notes.
- Record formal PM authorization.
- Verify the official product baseline tag.

## 7. Configuration Status Definitions

Planned:
The configuration item has not yet been completed.

Draft:
The item exists but is still being prepared.

Pending Review:
The item is awaiting formal review and approval.

Approved:
The required approval has been recorded.

Baselined:
The approved item is included in a verified,
officially tagged baseline.

## 8. Baseline Integrity

Official baseline tags must identify specific
approved commits.

Established baseline tags must not be moved
or overwritten during subsequent development.

All approved changes after the initial Product
Baseline must follow formal change control.

Rejected and deferred changes must remain
in the configuration status records.

## 9. Revision History

| Version | Description | Status |
|---|---|---|
| 0.1 | Initial baseline management plan | Draft |
| 0.2 | Clarified approval criteria and baseline integrity rules | Pending Review |


| 0.3 | Recorded established requirement and design baselines | Pending Release Review |

## 10. Current Baseline Summary

| Baseline | Tag | Status |
|---|---|---|
| Requirement | v1.0.0-req | Established |
| Design | v1.0.0-des | Established |
| Product | v1.0.0-prod | Established |
| Subsequent Release | v1.1.0 | Pending final approval |

Existing official tags must remain unchanged.

## 11. Version 1.1.0 Release Control

The three approved Change Requests have been
integrated into the Controlled Library (develop).

Release preparation includes the consolidated
configuration records, regression evidence and
merge conflict resolution history.

The final promotion PR requires peer approval,
successful CI and PM authorization before merging
into protected main.

Create the annotated v1.1.0 tag only after
post-merge verification succeeds.

Never move or overwrite the original baseline tags.

Revision 0.4: Updated release control on
18 December 2026.

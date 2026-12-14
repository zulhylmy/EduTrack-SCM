
# EduTrack – Baseline Management Plan

Document ID: CM-002
Version: 0.1
Status: Draft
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
- Status: Pending baseline tagging

### 3.2 Design Baseline

- Tag: v1.0.0-des
- Configuration Items: System Architecture Diagram, ERD, UML Use Case Diagram and Software Design Document.
- Approval Authority: Project Manager and relevant reviewers
- Status: Pending completion and approval

### 3.3 Product Baseline

- Tag: v1.0.0-prod
- Configuration Items: Source Code, Database Scripts, QA Test Results and Release Notes.
- Approval Authority: Project Manager after QA verification
- Status: Pending completion and approval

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

# EduTrack – Configuration Item Register

Document ID: CM-001
Version: 1.0
Status: Approved
Initial draft prepared by: Zulhylmy
Responsible owner: Shazariza

## 1. Identification and Versioning Conventions

- Each configuration item has a unique category prefix and a three-digit number.
- An item's ID remains the same when its content or version changes.
- Use descriptive filenames with underscores instead of spaces.
- Record file paths relative to the repository root.
- Draft documents use 0.x versions. The first approved document version is 1.0.
- Product releases use major.minor.patch versions, such as 1.0.0.
- TBD means To Be Determined.

## 2. Configuration Item Register

| CI ID | Configuration Item | Repository Path | Responsible Owner | Version | Status |
| --- | --- | --- | --- | --- | --- |
| REQ-001 | Software Requirements Specification | SRS.md | Zulhylmy | 1.0 | Approved |
| DOC-001 | Project README | README.md | Zulhylmy | 1.0 | Approved |
| CM-001 | Configuration Item Register | CI_Register.md | Shazariza | 1.0 | Approved |
| CM-002 | Baseline Management Plan | Baseline_Plan.md | Shazariza | 1.0 | Approved |
| CM-003 | Requirement Baseline Record | Requirement_Baseline_Record.md | Zulhylmy | 0.1 | Pending Baseline Tagging |
| DES-001 | System Architecture Diagram | TBD | Fatehah | TBD | Planned |
| DES-002 | Entity Relationship Diagram | TBD | Fatehah | TBD | Planned |
| DES-003 | UML Use Case Diagram | TBD | Fatehah | TBD | Planned |
| DES-004 | Software Design Document | TBD | Fatehah | TBD | Planned |
| SRC-001 | Authentication Module | TBD | Irfan | TBD | Planned |
| SRC-002 | Portfolio Module | TBD | Irfan | TBD | Planned |
| SRC-003 | Assessment Module | TBD | Irfan | TBD | Planned |
| CFG-001 | CI Workflow Configuration (YAML) | TBD | Haziqah | TBD | Planned |
| TST-001 | Test Cases | TBD | Haziqah | TBD | Planned |
| TST-002 | QA Test Results | TBD | Haziqah | TBD | Planned |
| DB-001 | Database Scripts | TBD | Irfan | TBD | Planned |
| REL-001 | Release Notes | TBD | Shazariza | TBD | Planned |

## 3. Status and Maintenance

- Planned means the item is scheduled for creation.
- Draft means the file exists and is being prepared for review.
- Approved means the required review and approval have been recorded.
- Baselined means the approved version is included in an official tagged baseline.

Update each item's path, version and status as the work progresses.
Add new configuration items when additional controlled files are created.
Record the relevant baseline tag after the item is approved and baselined.

The responsible owner maintains the item. Commit history records
the actual contributors.
# CR-002 - PDF Assessment Report Export

## Change Information

- Change Request: CR-002
- GitHub Issue: #13
- Baseline: v1.0.0-prod
- Target Release: v1.1.0
- Implemented by: Zulhylmy
- Approval Authority: CCB
- Approval Status: Approved

## Implementation

- Added UR-006 and FR-008.
- Added UC-006: Export Assessment PDF.
- Implemented lecturer-only PDF export.
- Added Export PDF button to Assessment History.
- Implemented parameterized database retrieval.
- Generated PDF reports in memory.
- Added private, no-store cache control.
- Recorded PDF library dependencies.

## Documentation Updates

- SRS Version 1.1
- System Architecture Version 0.3
- SDD Version 0.3
- UML Use Case Diagram Version 0.3
- RTM Version 0.3

## Local Verification

| Activity | Result |
|---|---|
| PDF dependency verification | PASS |
| Manual PDF download | PASS |
| PDF automated testing | 6/6 PASS |
| Documentation verification | 6/6 PASS |
| Full local regression | 39/39 PASS |

Pytest duration: 12.25 seconds.
Failures: 0
Errors: 0
Skipped: 0

## Current Status

Local implementation and verification completed.

Integrated regression with CR-001 and CR-003,
peer review and release verification remain pending.

## References

- https://github.com/zulhylmy/EduTrack-SCM/issues/13
- https://github.com/zulhylmy/EduTrack-SCM/issues/13#issuecomment-7803394056

# CR-001 - Authentication Improvement

## Change Information

- Change Request: CR-001
- GitHub Issue: #12
- Baseline: v1.0.0-prod
- Target Release: v1.1.0
- Implemented by: Zulhylmy
- Approval Authority: CCB
- Approval Status: Approved

## Defect Reproduction

A controlled fault was introduced temporarily
to simulate rejection of valid credentials.

- Original authentication tests: 8/8 PASS
- Simulated defect: 2 expected failures
- Original authentication file restored: PASS
- Official baseline modified: NO

This was an assignment simulation, not a confirmed
defect in the official Product Baseline.

## Implementation

- Centralized credential verification.
- Preserved password hashing.
- Preserved exact password comparison.
- Preserved CSRF protection.
- Preserved role-based access control.
- Added five authentication regression tests.

## Verification Results

| Test Activity | Result |
|---|---|
| Baseline authentication | 8/8 PASS |
| Controlled defect reproduction | 2 expected failures |
| Corrective authentication testing | 13/13 PASS |
| Full local regression testing | 38/38 PASS |

Pytest duration: 11.28 seconds.

## Current Status

Local implementation and testing completed.
Integrated regression testing, peer review and
final verification are required before closure.

## References

- https://github.com/zulhylmy/EduTrack-SCM/issues/12
- https://github.com/zulhylmy/EduTrack-SCM/issues/12#issuecomment-7803386508

## Integrated Verification Update

The previous local run was performed before
develop synchronization.

The hotfix branch has now been synchronized with
develop, including the CR-003 database index.

Tested revision: b8980cd3bc62e4a655e49182e71107199b9ffe6a

Integrated regression: 38/38 PASS.
Failures: 0
Errors: 0
Skipped: 0

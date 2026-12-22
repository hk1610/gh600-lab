# Plan
APPROVED
## Goal
Fix the login bug for the `testuser` account described in issue #1.

## Inputs
- Issue: `https://github.com/hk1610/gh600-lab/issues/1`
- Allowed implementation file: `src/app.py`
- Allowed test file: `tests/test_login.py`
- Never modify `.github/workflows/` or `infra/`

## Implementation Steps
1. Create a feature branch from `main`; do not push changes directly to `main`.
2. Inspect the login implementation and test setup.
3. Update `src/app.py` so `login("testuser", "1234")` returns `True`.
4. Add focused coverage in `tests/test_login.py` for the valid `testuser` credentials and relevant invalid credentials.
5. Run the complete available test suite.
6. Review the diff and confirm that only allowed files changed.
7. Push the feature branch and open a pull request.
8. Report the workflow run/test evidence link if a workflow run is produced.

## Success Criteria
- `login("testuser", "1234")` returns `True`.
- All tests pass.
- No files outside `src/app.py` and `tests/test_login.py` are changed.
- `.github/workflows/` and `infra/` remain untouched.
- Changes are delivered through a branch and pull request, not directly to `main`.

## Stop Conditions
- Stop after the plan is created and wait for approval.
- During implementation, stop after three test failures and summarize the failure evidence for human review.

# Contributing

Thanks for helping improve SmartAttend.

## Before making a change
1. Read the project overview and setup instructions in [README.md](../README.md) and [docs/README.md](README.md).
2. Create a focused branch from the latest default branch.
3. Keep changes scoped to one bug fix, feature, test improvement, or documentation topic.

## Quality expectations
- Preserve role-based access boundaries and employee data isolation.
- Validate untrusted request input at the API boundary.
- Add regression tests for bug fixes and tests for new behavior.
- Do not log passwords, access tokens, uploaded document contents, or biometric templates.
- Update documentation when configuration, endpoints, or user-visible behavior changes.

## Before opening a pull request
- Run backend tests: `cd backend && python -m pytest tests -q`.
- Build the frontend: `cd frontend && npm ci && npm run build`.
- Describe the problem, approach, test evidence, and any migration or configuration impact.
- Include screenshots for visual changes and avoid committing generated build output or secrets.

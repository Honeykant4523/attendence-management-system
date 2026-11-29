# Testing guide

## Backend
From the repository root:

```bash
python -m venv .venv
# Activate the environment
python -m pip install -r backend/requirements.txt
cd backend
python -m pytest tests -q
```

The API test fixture uses an isolated in-memory SQLite database. Keep tests independent: create the app with test configuration, seed only the records required by the test, and clean up sessions after use.

For a focused test:

```bash
python -m pytest tests/test_validation.py -q
```

## Frontend
From the repository root:

```bash
cd frontend
npm ci
npm run build
```

The build command checks that Vite can resolve and bundle the application. Run the development server with `npm run dev` for manual browser checks.

## Regression test checklist
- Verify unauthenticated requests are rejected.
- Verify employees cannot read other employees' records or organization-wide reports.
- Verify invalid dates and timestamps produce client errors rather than server errors.
- Verify attendance duplicate and check-out rules.
- Verify leave overlap and approval/balance rules.
- Verify the frontend production build after UI or dependency changes.

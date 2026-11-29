# SmartAttend

A full-stack attendance management system with a React/Vite frontend and a Flask REST API.

## Project structure

- `backend/` — Flask API, SQLAlchemy models, authentication, attendance and leave workflows.
- `frontend/` — React application built with Vite.
- `database/` — SQL schema and seed data.
- `ml_models/` — optional analytics/ML components.
- `docs/README.md` — detailed setup, architecture, configuration, privacy and deployment guide.

## Quick start

See the [complete setup guide](docs/README.md) for prerequisites and environment configuration.

Backend (from the repository root):

```bash
python -m venv .venv
# Activate the virtual environment, then:
python -m pip install -r backend/requirements.txt
python backend/app.py
```

Frontend (in a separate terminal):

```bash
cd frontend
npm install
npm run dev
```

The frontend uses the local API configuration in `frontend/.env.example`. Copy the environment examples before running the application and replace all development secrets before deployment.

## Tests

Run backend tests from the backend directory:

```bash
python -m pytest tests -q
```

Build the frontend:

```bash
cd frontend
npm ci
npm run build
```

## Security note

Do not commit real `.env` files, database dumps, uploaded documents, biometric data, or production secrets. Review the biometric privacy guidance in [docs/README.md](docs/README.md) before enabling biometric features.

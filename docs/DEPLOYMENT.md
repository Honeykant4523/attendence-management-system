# Deployment checklist

This guide is a checklist, not a turnkey hosting recipe. Adapt it to the chosen platform.

## Application configuration
- Provide production `SECRET_KEY`, `JWT_SECRET_KEY`, and `DATABASE_URL` through the hosting platform's secret manager.
- Set `CORS_ORIGINS` to the exact deployed frontend origin.
- Use a managed database with automated backups and a tested restore procedure.
- Configure private persistent storage for uploaded leave documents.
- Keep biometric recognition disabled unless the organization has completed its consent, privacy, security, and fallback review.

## Backend
- Install pinned/reviewed dependencies in a reproducible build.
- Run Flask behind Gunicorn or another production WSGI server.
- Terminate TLS at a trusted reverse proxy and forward only expected headers.
- Add edge rate limits for authentication and password-reset endpoints.
- Configure structured logs, error monitoring, health checks, and alerting.

## Frontend
- Set `VITE_API_URL` to the public HTTPS API base URL before building.
- Run `npm ci` followed by `npm run build`.
- Serve the generated static assets through a CDN or web server with SPA route fallback.

## Release verification
1. Apply reviewed database migrations before deploying code that depends on them.
2. Confirm the health endpoint and a test login.
3. Check employee/admin access boundaries.
4. Verify report exports and private document downloads.
5. Confirm backups, rollback steps, and monitoring are operational.

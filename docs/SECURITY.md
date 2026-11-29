# Security guide

## Configuration
- Set unique, high-entropy `SECRET_KEY` and `JWT_SECRET_KEY` values in the backend environment.
- Keep environment files out of version control; rotate secrets immediately if exposed.
- Use HTTPS in every non-local environment and restrict `CORS_ORIGINS` to trusted frontend origins.

## Accounts and authorization
- The first account is the bootstrap super administrator. Protect initial deployment and remove public access to onboarding after setup.
- Use the least-privilege role for daily work. HR routes and employee self-service routes have different access rules.
- Disable accounts promptly when staff leave. Do not share administrator credentials.

## Uploads and biometric data
- Keep uploaded leave documents in private storage and serve them only through authenticated routes.
- Biometric recognition is disabled by default. Enable it only after documented consent, key management, retention and deletion procedures, and a tested fallback process are in place.
- Never commit biometric templates, uploaded documents, database files, or production keys.

## Production checklist
- Put Flask behind a production WSGI server and reverse proxy.
- Configure request-size limits, rate limiting at the edge, backups, monitoring, and dependency updates.
- Review audit events regularly and test account deactivation and access revocation.

# Privacy considerations

SmartAttend can process employee identity, attendance, leave, and (when explicitly enabled) biometric information. Organizations deploying it are responsible for determining their legal obligations and communicating clearly with employees.

## Data minimization
- Collect only the profile and attendance fields needed for the stated workplace purpose.
- Limit access to employee records by role and job responsibility.
- Avoid placing personal data in application logs, analytics events, screenshots, or issue reports.

## Biometric processing
- Biometric recognition is disabled by default.
- Do not enable it without a documented lawful basis, clear notice and consent where required, a retention/deletion policy, encryption-key ownership, and an accessible non-biometric alternative.
- Restrict template access and protect the encryption key separately from the database.
- Define how templates are deleted when consent is withdrawn or an employee leaves.
- Validate recognition and liveness performance across the actual workforce before operational use.

## Retention and employee rights
Establish retention periods for attendance records, leave documents, audit events, and biometric templates. Document processes for access requests, corrections, deletion where applicable, and incident response. Obtain jurisdiction-specific legal and privacy review before production use.

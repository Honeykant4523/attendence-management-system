# API error handling

The API uses conventional HTTP status codes and JSON error messages to help clients respond consistently.

| Status | Meaning | Client behavior |
|---|---|---|
| 400 | Invalid request body, missing fields, or malformed date/time | Correct the submitted input |
| 401 | Missing or invalid authentication | Sign in again |
| 403 | Authenticated account lacks access or is inactive | Do not retry with the same role |
| 404 | Requested resource does not exist | Refresh the resource list or correct the identifier |
| 409 | Request conflicts with existing data, such as a duplicate account or overlapping leave | Explain the conflict and ask the user to review existing data |
| 413 | Uploaded file exceeds the configured request limit | Reduce the file size |
| 500 | Unexpected server failure | Show a generic message and log a correlation identifier if available |

Validation and permission errors should be safe to display to end users. Never return stack traces, password hashes, tokens, database connection strings, or private uploaded-file paths in an API response.

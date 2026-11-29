# API reference

The backend exposes JSON endpoints below the `/api` prefix. Protected endpoints require an access token in the header:

```http
Authorization: Bearer <access-token>
```

## Authentication
| Method | Path | Purpose |
|---|---|---|
| POST | `/auth/register` | Bootstrap the first administrator; later account creation requires super-admin authorization |
| POST | `/auth/login` | Authenticate and receive an access token |
| GET | `/auth/me` | Read the current account and employee profile |
| POST | `/auth/forgot-password` | Start a password-reset request |
| POST | `/auth/reset-password` | Redeem a valid reset token |

## Core resources
| Method | Path | Purpose |
|---|---|---|
| GET | `/employees` | Search and paginate employees (admin roles) |
| POST | `/employees` | Create an employee (admin roles) |
| GET | `/attendance` | Read attendance within the caller's access scope |
| POST | `/attendance/admin/check-in` | Record an administrator check-in |
| POST | `/attendance/admin/check-out` | Record an administrator check-out |
| POST | `/attendance/manual-request` | Submit a manual attendance request |
| GET / POST | `/leaves` | List or apply for leave |
| GET | `/reports/attendance` | Read attendance report data |
| GET | `/reports/attendance/export/csv` | Export CSV |
| GET | `/reports/attendance/export/xlsx` | Export XLSX |
| GET | `/reports/attendance/export/pdf` | Export PDF |
| GET | `/dashboard` | Read role-scoped dashboard data |
| GET | `/health` | Basic service health response |

## Request conventions
- Send JSON bodies with `Content-Type: application/json`, except multipart leave requests with an optional document.
- Date filters use ISO `YYYY-MM-DD`; timestamps use ISO 8601.
- Validation failures return a 400 response with an `error` message. Unauthorized and forbidden requests return 401 or 403.
- Employee accounts are restricted to their own profile, attendance, leave and report data. Admin access is role-gated.

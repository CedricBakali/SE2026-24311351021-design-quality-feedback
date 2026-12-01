# DesignScore Operations Runbook

**Document status:** As-built operational procedure  
**Environment owner:** ______________________________  
**Last reviewed:** ______________________________

## 1. Start the application

From the project root in Windows PowerShell:

```powershell
.\.venv\Scripts\python.exe app.py
```

The app listens on the Flask development server address printed at startup. A normal local address is `http://127.0.0.1:5000`.

Production deployment settings are not supplied by this project. Do not expose the Flask development server as a production internet service.

## 2. Startup dependencies

The process requires:

- Python environment with `requirements.txt` installed
- Read/write access to `app/models/designscore.db`
- Read/write access to `static/uploads/`
- Read/write access to `.designscore_secret` or a valid `DESIGNSCORE_SECRET`
- Optional CLIP/NIMA model caches/weight downloads

Startup calls `database.init_db()`, may create the upload directory and may start CLIP background warm-up.

## 3. Environment variables

| Variable | Purpose |
|---|---|
| `DESIGNSCORE_SECRET` | Flask session-signing key |
| `FLASK_DEBUG=1` | Enables debugger; normally leave unset |
| `DESIGNSCORE_CLIP_WARMUP=0` | Skip background CLIP warm-up |
| `DESIGNSCORE_W_CV` | CV component weight |
| `DESIGNSCORE_W_CLIP` | CLIP component weight |
| `DESIGNSCORE_W_NIMA` | NIMA component weight |
| `CSRF_ENABLED=false` | Disables CSRF only for explicitly controlled conditions; not recommended |

Set weights consistently before each process start. The combination code normalises positive weights. Negative values are clamped to zero.

## 4. Health checks

Perform read-only checks first:

```powershell
Invoke-WebRequest -Uri 'http://127.0.0.1:5000/login'
Test-Path '.\app\models\designscore.db'
Test-Path '.\static\uploads'
```

The login endpoint should return a response. Log in with a known test account before approving a new deployment.

Operational smoke test:

1. Register or use a test account.
2. Log in.
3. Open `/dashboard`.
4. Upload a small valid PNG/JPG.
5. Confirm a result route opens.
6. Open the full report.
7. Download the PDF.
8. Find the result under `/history`.
9. Log out.

Do not use real production/user designs for operational smoke tests unless retention and privacy controls permit it.

## 5. Stop the application

Stop the terminal process with Ctrl+C or stop the approved Windows service/process by its exact process or service identifier. Wait for SQLite operations and PDF/report operations to finish. Do not kill unrelated Python processes.

## 6. Deployment/change procedure

1. Record the current branch/HEAD and configuration.
2. Stop or drain the application.
3. Back up `designscore.db`, `static/uploads/`, and `.designscore_secret` as applicable.
4. Apply only the approved source/configuration change.
5. Install changed requirements if explicitly approved.
6. Start the application.
7. Check login, registration, one upload, report/PDF, history and admin access.
8. Record verification evidence.

Do not edit, commit or migrate the database unless the change is an approved database operation.

## 7. Backup schedule

Minimum: take backups before application/configuration changes and database migrations. Recommended: document a recurring schedule approved by the system owner.

Use the procedure in `DATABASE_BACKUP_RESTORE.md`. Back up uploads and the database together or record the same backup identifier for both.

## 8. Monitoring

Record and review:

- Application process status
- HTTP 413/500/403 responses
- Database disk errors
- Upload disk usage
- Model download or cache failures
- Password/login failures
- Admin account enable/disable/delete activity

The source has limited application logging and no identified metrics/export system. Console output and host monitoring are the available operational sources.

## 9. Incident response

1. Stop new uploads if database or upload storage is failing.
2. Preserve the process log and relevant timestamps.
3. Capture route, account ID and error text; do not collect passwords or secrets.
4. Back up database/uploads before attempted repair.
5. Restore or restart only with owner approval.
6. Re-run the smoke test.
7. Record evidence and resolution.

## 10. Service recovery

### Application will not start

- Verify the virtual environment and dependencies.
- Verify `app/models/designscore.db` is accessible.
- Verify `static/uploads/` is writable.
- Verify `DESIGNSCORE_SECRET`/`.designscore_secret` is not unreadable.
- Check Flask startup output.

### Login does not work

- Confirm account exists and `is_active` is 1.
- Confirm CSRF is functioning.
- Confirm no session-secret rotation occurred unexpectedly.
- Check for account disabled/deleted state.

### Upload fails

- Confirm extension is allowed.
- Confirm file size is below 10 MB.
- Confirm the file is readable and `static/uploads/` is writable.
- Confirm a valid session and CSRF token.

### Reports fail

- Confirm the assessment exists and belongs to the user or the viewer is admin.
- Confirm `reportlab` is installed.
- Confirm image files and database fields remain available.

## 11. Security precautions

- Never commit `DESIGNSCORE_SECRET` or `.designscore_secret`.
- Keep `FLASK_DEBUG` unset in normal operation.
- Restrict database and backup access.
- Restrict `static/uploads/`.
- Use HTTPS and explicit cookie settings in a production web deployment; these are deployment concerns not supplied by the source.
- `/logout` is a GET route; warn users not to follow third-party logout links.

## 12. Sign-off

| Check | Evidence |
|---|---|
| Login smoke test | ______________________________ |
| Upload/result smoke test | ______________________________ |
| Report/PDF smoke test | ______________________________ |
| Admin smoke test | ______________________________ |
| Backup verified | ______________________________ |
| Operator | ______________________________ |
| Date/time | ______________________________ |

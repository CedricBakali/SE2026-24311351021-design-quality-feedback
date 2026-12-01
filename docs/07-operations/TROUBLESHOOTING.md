# DesignScore Troubleshooting

**Document status:** As-built diagnosis guide  
**Operator:** ______________________________  
**Date:** ______________________________

## 1. Collection format

Before escalation, collect:

- Timestamp
- Route/path
- Authenticated role (user/admin)
- Account ID, not password
- Application log excerpt
- Screenshot or evidence path
- Whether database/uploads changed

Do not collect or send password values or session-secret values.

## 2. Application does not start

**Checks**

1. Activate or identify the correct virtual environment.
2. Confirm dependencies: `python -m pip show flask werkzeug opencv-python-headless pillow numpy`.
3. Confirm `app/models/` is writable.
4. Confirm `static/uploads/` is writable.
5. Confirm the session key file or environment variable is accessible.
6. Read startup exceptions from the console.

**Likely source areas**

- Missing requirements
- SQLite directory permission
- Upload directory permission
- Secret/key file permission
- Model warm-up failure, if `DESIGNSCORE_CLIP_WARMUP` is enabled

CLIP warm-up failure should not prevent the application itself from starting if the source loader handles optional model failure; treat it as a feature degradation.

## 3. Login redirect or session loop

**Checks**

- Confirm `/login` is reachable.
- Confirm browser cookies are accepted.
- Confirm account is active.
- Confirm account exists and password is correct.
- Confirm `DESIGNSCORE_SECRET` is stable between processes.

If a process uses a random key file and loses it or is unable to persist it, existing sessions may become invalid after restart. Set a deployment secret for stable sessions.

## 4. Account is disabled or deleted

The login route rejects `is_active=0`. Route guards also clear sessions for disabled/deleted accounts. An account's role is re-read from SQLite. Restore or update account state only through an approved administrator/database procedure.

## 5. HTTP 413: file too large

The application rejects request bodies over 10 MiB.

- Confirm the file is below 10 MB.
- Confirm the proxy/server has a matching body limit.
- Use JPEG/PNG or an appropriate compressed format.

The limit applies to the request body, not only the image pixel count.

## 6. Unsupported file type

Allowed extension names are PNG, JPG, JPEG, WEBP, BMP and GIF.

- Confirm the filename extension.
- Rename only if the file content is truly in the claimed format.
- Do not use the extension check alone as MIME validation.

## 7. Could not analyze that image

This can indicate unreadable or unsupported image content. The file is saved before analysis and may remain in `static/uploads/` if analysis fails.

Checks:

- Open the file with Pillow locally.
- Confirm the file is not corrupted.
- Confirm memory/disk availability.
- Check console exception text.
- Remove or quarantine the orphaned upload with an approved data operation.

Do not blindly delete files; identify whether a database assessment or label references the path.

## 8. Upload exists but no result appears

The analysis route saves the file before running CV and AI processing. If processing throws or the session expires, a file may remain with no matching `analyses` row.

1. Confirm successful POST/redirect status.
2. Check the database for the filename.
3. Check owner and active account state.
4. Check `/static/uploads/` storage.
5. Review application exceptions.

## 9. AI score is missing

CLIP or NIMA can be unavailable. The system stores `NULL` or marks the component unavailable and continues with available components.

Checks:

- Confirm model caches/weights exist.
- Confirm network access on first download.
- Confirm CPU/memory/disk capacity.
- Check `DESIGNSCORE_CLIP_WARMUP`.
- Check process/log text for model loading errors.

An unavailable AI score is not evidence that the rule-based score is wrong or unavailable.

## 10. PDF download fails

Checks:

- Confirm ReportLab is installed.
- Confirm assessment ownership or administrator role.
- Confirm the analysis row exists.
- Confirm image file storage, if preview embedding is requested.
- Check write/proxy response limits.

The route creates a PDF in memory and sends it as `application/pdf`.

## 11. Forbidden or not found result/report

- Confirm login.
- Confirm active account state.
- Confirm the assessment belongs to the signed-in user.
- Confirm administrator role from SQLite.
- Confirm the assessment was not deleted by account deletion.

The upload privacy path returns 404 for unauthorized upload access rather than 403.

## 12. CSRF/session expired

AJAX upload:

- Reload the dashboard page.
- Acquire a fresh CSRF token.
- Retry the upload.

Browser form:

- Reload the page.
- Re-enter the form.
- Confirm the session secret did not rotate.

Do not disable CSRF to fix a browser issue.

## 13. Database locked or busy

- Stop duplicate application processes.
- Check database file permissions.
- Confirm no antivirus/backup holds the file open.
- Verify disk availability.
- Restart only after preserving logs.

Run `PRAGMA integrity_check` on an approved copy before acting on a suspected corruption.

## 14. Storage is full

Stop or limit new uploads. Preserve database and existing uploads. Expand approved storage, then verify free space and rerun a smoke test. Do not delete data without a backup and owner approval.

## 15. User deletion cleanup incomplete

After account deletion:

- Assessment rows should cascade.
- Matching upload files may remain if an `OSError` prevented removal.
- `design_labels` matching image paths should be removed.

Reconcile against a database/upload manifest and remove orphaned files only after confirming no other account or label references them.

## 16. Debugging checklist

| Item | Result |
|---|---|
| Incident reproduced | ______________________________ |
| Route/account documented | ______________________________ |
| Logs preserved | ______________________________ |
| Database backup taken | ______________________________ |
| Upload backup taken | ______________________________ |
| Root cause identified | ______________________________ |
| Fix deployed | ______________________________ |
| Smoke test passed | ______________________________ |
| Evidence location | ______________________________ |

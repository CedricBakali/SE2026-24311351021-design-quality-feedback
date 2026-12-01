# DesignScore Database Backup and Restore

**Document status:** As-built backup procedure  
**System owner:** ______________________________  
**Operator:** ______________________________

## 1. Data to protect

The core application data consists of:

- `app/models/designscore.db`
- `static/uploads/` uploaded design files
- `.designscore_secret` or the deployment's `DESIGNSCORE_SECRET` value
- `app/ai/weights/` model weights, if locally stored and costly to redownload

Do not back up plaintext secrets into normal source archives. Store secret material in an approved secret manager or access-controlled secret backup.

## 2. SQLite tables

The database contains:

- `users`
- `analyses`
- `design_labels`

Assessments reference users with `ON DELETE CASCADE`; uploaded files are not stored in SQLite. This means database and upload backups must be coordinated.

## 3. Pre-backup checks

Stop the application or ensure no application database write is active. Record:

- Date/time
- Application version/HEAD
- Database path
- Upload path
- Backup destination
- Operator

| Field | Entry |
|---|---|
| Application version/HEAD | ______________________________ |
| Date/time | ______________________________ |
| Database size | ______________________________ |
| Upload size/count | ______________________________ |
| Backup identifier | ______________________________ |

## 4. SQLite backup procedure

Preferred: use SQLite's backup API while the application is stopped.

```powershell
cd 'C:\Users\Cedric Bakali\Desktop\AI-Powered Graphic Design Quality Assessment Assistant\PROJECT\AI-Graphic-Design-Quality-Assessment'
python -c "import sqlite3; s=sqlite3.connect(r'app\models\designscore.db'); d=sqlite3.connect(r'designscore-backup.db'); s.backup(d); d.close(); s.close()"
```

Replace `designscore-backup.db` with an approved destination outside the source/upload directories. Copying the database file is also possible while the database connection is fully stopped, but the SQLite backup API is safer.

## 5. Upload backup

Use an approved Windows copy tool or PowerShell:

```powershell
Copy-Item -Recurse -Force '.\static\uploads' '<approved-backup-path>\uploads'
```

If the upload folder is large, use the organisation's encrypted backup system and preserve the file metadata and names.

## 6. Session secret backup

Back up `.designscore_secret` only to a restricted, encrypted location, or keep `DESIGNSCORE_SECRET` in the approved deployment secret store. Never place the key in the database backup alongside public material.

## 7. Backup verification

Verify:

1. Backup database opens.
2. Required tables exist.
3. Foreign key values are readable.
4. Backup row counts are plausible.
5. Upload files count and total size match the backup manifest.
6. The database and upload backup share the same backup identifier/time.

Example read-only database check:

```powershell
python -c "import sqlite3; c=sqlite3.connect(r'designscore-backup.db'); print(c.execute(\"select name from sqlite_master where type='table' order by name\").fetchall()); c.close()"
```

## 8. Restore procedure

Use this procedure only with approval and during a maintenance window.

1. Stop the application.
2. Back up the current database and uploads.
3. Confirm restore target paths.
4. Copy the approved database backup to `app/models/designscore.db`.
5. Restore `static/uploads/` to the project upload directory.
6. Restore the matching session secret, if required.
7. Start the application.
8. Check login, `/dashboard`, an existing assessment, `/history`, report/PDF access and admin access.

Do not restore a database and uploads from different times if referential or file consistency matters.

## 9. Restore verification

Record:

| Field | Entry |
|---|---|
| Restore backup ID | ______________________________ |
| Restore date/time | ______________________________ |
| Database integrity result | ______________________________ |
| Known user login result | ______________________________ |
| Existing assessment/result result | ______________________________ |
| Upload/privacy check | ______________________________ |
| Report/PDF check | ______________________________ |
| Operator | ______________________________ |
| Approver | ______________________________ |

Optional integrity check:

```powershell
python -c "import sqlite3; c=sqlite3.connect(r'app\models\designscore.db'); print(c.execute('PRAGMA integrity_check').fetchone()[0]); c.close()"
```

## 10. Recovery limitations

- A failed upload analysis can leave an orphaned file not represented by a successful assessment.
- Account deletion also attempts upload cleanup, so a restore may need upload reconciliation.
- Deleted database rows cannot be recovered if no prior backup exists.
- Session-secret loss may invalidate existing signed sessions.
- Model weight restoration is optional; caches may be redownloaded.

## 11. Retention

Use the system owner's approved retention schedule. Design files may contain confidential or client materials. Apply encryption and access control to backups.

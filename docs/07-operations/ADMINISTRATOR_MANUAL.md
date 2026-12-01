# DesignScore Administrator Manual

**Document status:** As-built implementation guide  
**Operator:** ______________________________  
**Date:** ______________________________

## 1. Administrative scope

Administrators use an account whose database `role` is `admin`. Role and account-active state are re-read from SQLite for protected routes. Administrators can:

- View the admin dashboard and recent activity
- List and inspect users
- Enable or disable another user
- Delete another user account
- Open another user's assessments and reports
- Access the experimental design-labelling interface

The registration form does not promote a new account to administrator.

## 2. Admin pages

| Page | Route | Purpose |
|---|---|---|
| Administration | `/admin/` | Overall counts and recent activity |
| Users | `/admin/users` | User list and account counts |
| User detail | `/admin/users/<id>` | Account state and up to 30 assessments |
| Experimental labelling | `/admin/label/` | Human good/weak labels for stored designs |

All routes require login and the current database role to be `admin`.

## 3. Administration dashboard

The dashboard reads the database for:

- System/user/assessment counts
- Recent assessments
- User rows and assessment counts

Treat dashboard values as database-derived information, not independently audited metrics.

## 4. User account review

Open **Users**, then select a user detail row. User detail shows the account email, username, role, active state and assessment history.

An administrator cannot disable or delete their own account.

## 5. Enable or disable a user

1. Open the target user's detail page.
2. Select **Enable** or **Disable**.
3. Confirm the browser action.

The route updates `is_active`. A disabled account cannot authenticate. Existing signed-in sessions are cleared by route guards when the account is re-read.

## 6. Delete a user

Deletion is permanent. It:

1. Refuses deletion of the administrator's own account.
2. Deletes the user row.
3. Cascades `analyses` rows through the database foreign key.
4. Attempts to remove uploaded design files associated with that account.
5. Removes matching entries from `design_labels`.

Before deletion, verify the target account and inform the account owner when appropriate. Retain a database and upload backup if recovery may be required.

Filesystem cleanup is not in the database transaction. A failed file-removal operation is ignored, so orphaned upload files may remain.

## 7. Experimental human labelling

The `/admin/label/` interface is an experimental workflow separate from report scoring. It lists stored uploaded designs, excluding unreadable or small/single-colour examples according to source checks.

An administrator can:

- Mark a design **Good** or **Weak**
- Undo the most recent label
- Reset all labels
- Export labels as JSON

Labels receive fixed scores: Good `8.0`, Weak `3.0`. Extracted features and labels are stored in `design_labels`. This workflow does not retrain or update a model automatically and is not the active report methodology.

## 8. Upload privacy

Uploaded files are stored under `static/uploads/`. Direct `/static/uploads/<filename>` access is owner/admin guarded. Owners can access their own files; administrators can access all. Active account state is rechecked.

Do not publish filenames or upload directories as public media. Backups may contain personal or client designs and must be access-controlled.

## 9. Session and CSRF management

- Forms contain a session-bound CSRF token.
- Non-safe methods require the token unless testing mode or `CSRF_ENABLED` disables enforcement.
- The session-signing key comes from `DESIGNSCORE_SECRET` if set, otherwise `.designscore_secret`.
- `FLASK_DEBUG` enables the debugger only when explicitly set.

Use a deployment-specific secret and keep it out of source control. Do not expose debug mode on a network-accessible server.

## 10. Database and files

The source database path is `app/models/designscore.db`. Stored uploads are under `static/uploads/`. Follow the database backup/restoration guide and the same scheduling/retention controls for uploads.

The database contains:

- `users`
- `analyses`
- `design_labels`

Password values are stored as Werkzeug password hashes, not plain text.

## 11. AI components

CLIP uses `openai/clip-vit-base-patch32`; NIMA uses its implemented pretrained NIMA/VGG-16 checkpoint. The weights are downloaded/cached into gitignored locations. Availability depends on local cache and network/process conditions.

Do not present CLIP or NIMA outputs as validated human ground truth. No project-specific human-rating study is documented in the inspected evidence.

## 12. Evidence and record keeping

For administrative incidents, preserve:

| Field | Entry |
|---|---|
| Incident/change | ______________________________ |
| Operator | ______________________________ |
| Date/time | ______________________________ |
| Affected user ID/email | ______________________________ |
| Action taken | ______________________________ |
| Backup ID/path | ______________________________ |
| Verification | ______________________________ |
| Approver | ______________________________ |

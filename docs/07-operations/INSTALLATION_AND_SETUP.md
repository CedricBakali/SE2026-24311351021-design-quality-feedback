# DesignScore Installation and Setup

**Document status:** As-built setup instructions  
**Prepared for:** ______________________________  
**Environment:** Windows / local development

## 1. Prerequisites

- Windows environment
- Python virtual environment
- Project source checkout
- Write access to the project root
- Internet access for first-time CLIP/NIMA weight downloads, if not already cached
- Sufficient disk space for model weights, database and uploads

The application has no database server dependency; it uses SQLite.

## 2. Inspect the source layout

The application entry point is `app.py`. Important locations:

| Path | Purpose |
|---|---|
| `app.py` | Flask app, core routes and startup |
| `config.py` | Secret resolution and defaults |
| `requirements.txt` | Python dependencies |
| `app/routes/` | Authentication, dashboard, admin and labelling routes |
| `app/templates/` | Jinja templates |
| `app/models/designscore.db` | SQLite database |
| `static/uploads/` | Uploaded design files |
| `.designscore_secret` | Optional persisted session key |

## 3. Create or activate the virtual environment

If a suitable `.venv` already exists:

```powershell
cd 'C:\Users\Cedric Bakali\Desktop\AI-Powered Graphic Design Quality Assessment Assistant\PROJECT\AI-Graphic-Design-Quality-Assessment'
.\.venv\Scripts\Activate.ps1
```

To create a new environment:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## 4. Configure the session secret

For development, the application can generate and persist `.designscore_secret`.

For a controlled environment, set a deployment secret before starting:

```powershell
$env:DESIGNSCORE_SECRET = '<generate-a-long-random-secret>'
```

Do not place the actual secret in source files or documentation. Preserve the same secret across restarts to preserve existing signed sessions.

Leave `FLASK_DEBUG` unset unless debugging is explicitly required:

```powershell
Remove-Item Env:FLASK_DEBUG -ErrorAction SilentlyContinue
```

## 5. Optional model and scoring settings

Skip CLIP background warm-up for resource-limited or test processes:

```powershell
$env:DESIGNSCORE_CLIP_WARMUP = '0'
```

Combined weights default to CV 50%, CLIP 25% and NIMA 25%:

```powershell
$env:DESIGNSCORE_W_CV = '0.50'
$env:DESIGNSCORE_W_CLIP = '0.25'
$env:DESIGNSCORE_W_NIMA = '0.25'
```

The process normalises weights to the available components. Weight overrides require deliberate retesting.

## 6. Initialize the database

Database initialization runs when `app.py` imports and starts. It creates tables and additively migrates known columns. Ensure write access to `app/models/`.

Before startup in an existing environment, record and back up:

- `app/models/designscore.db`
- `static/uploads/`
- `.designscore_secret`, if present

## 7. Start locally

```powershell
python app.py
```

Open the address printed by Flask, normally `http://127.0.0.1:5000`.

## 8. Verify installation

1. Open `/login`.
2. Create a normal test account.
3. Sign in.
4. Open `/dashboard`.
5. Upload a valid small PNG/JPG.
6. Confirm `/result/<id>` opens.
7. Confirm `/report/<id>` opens.
8. Download a PDF.
9. Confirm `/history` contains the assessment.
10. Log out.

Stop and preserve the test account as appropriate. Test uploads are copied to `static/uploads/`.

## 9. Create the first administrator

The registration route always creates a normal user. The source has no automatic first-admin setup routine. Provision an existing account as `admin` using an approved administrative/database procedure. Do not run ad hoc SQL without a backup.

If direct database modification is used by an authorised maintainer, verify:

- The target account is intended.
- `role='admin'`.
- `is_active=1`.
- Existing password hash and assessment data remain unchanged.

## 10. Run tests

The project test baseline is documented in `documentation/BASELINE_TEST_REPORT.md`. A normal collection command is:

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

Tests use isolated fixtures for database and upload paths. The source also sets `DESIGNSCORE_CLIP_WARMUP=0` in the test fixture. Test success does not prove production setup or model validation.

## 11. Installation record

| Field | Entry |
|---|---|
| Installer | ______________________________ |
| Date/time | ______________________________ |
| Python version | ______________________________ |
| Requirements installed | ______________________________ |
| Secret configured as environment/file | ______________________________ |
| Database location | ______________________________ |
| Upload location | ______________________________ |
| Local URL | ______________________________ |
| Verification evidence | ______________________________ |

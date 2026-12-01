# DesignScore Baseline Test Report

## 1. Purpose and Scope

This report distinguishes the complete verbose output for the latest full run from the earlier historical output. The preserved `TEST_RUN_2026-11-30.txt` lists all 295 tests as passed and ends with the summary `295 passed in 377.78s (0:06:17)`. The launching shell separately recorded exit code 0. A Windows cleanup `PermissionError` followed the summary during pytest's atexit cleanup; it was not a test failure. The historical `pytest_out.txt` output records 286 passed in 324.44 seconds; its exit code and separate failed/skipped counts were not preserved.

No other completed execution evidence was located. Executions reported elsewhere as lasting 218.85 s, 258.04 s, 222.95 s or 322.55 s have no preserved output and are **not** reported here as verified. A separate collection-only check collected 295 cases but did not execute them. The reported test results do not demonstrate that the complete application is free of defects or establish manual testing, coverage, expert agreement or any other unmeasured quality attribute.

## 2. Repository Baseline

| Property | State |
|---|---|
| Branch | `main` |
| HEAD short hash | `411b27c` |
| HEAD associated with the test evidence | `411b27c`; execution dates are not established |
| Git tags | Annotated tag `v0.7-asbuilt` (`ffd3003`, peeling to `411b27c`) exists locally and on origin; created retrospectively |
| Application source, tests, dependencies, weights and database | Unchanged by either run; the latest run was performed with documentation edits present in the working tree only |

The latest run recorded in Section 5 was executed after the historical run and is the current baseline. The historical repository-state notes retained from the earlier version of this report describe the snapshot around the 286-pass run; they are not the current Git status.

## 3. Test Environment

| Property | Verified state |
|---|---|
| Operating system | Windows (`win32`), 64-bit |
| Python environment | Project `.venv` |
| Python version | 3.14.10 |
| pytest version | 8.3.4 |
| pluggy version | 1.7.0 |

Commands:

```powershell
# Latest verified full run (launching-shell result)
.\.venv\Scripts\python.exe -m pytest -v

# Historical preserved run
.\.venv\Scripts\python.exe -m pytest -q
```

No packages were installed or upgraded for either run. The historical log does not record its environment header.

## 4. Test Collection

The preserved 30 November verbose transcript includes `collecting ... collected 295 items`, lists all 295 tests as `PASSED`, and ends with the `295 passed in 377.78s (0:06:17)` summary. This establishes the full test result; the transcript itself does not record the process exit code. The launching shell separately recorded exit code 0. The post-summary cleanup `PermissionError` is described in Section 7. A separate collection-only check also collected 295 cases without executing them; it is distinct from the full run.

## 5. Test Execution Results

| Result measure | Latest verified full run | Historical preserved run |
|---|---|---|
| Evidence source | Full verbose output: `documentation/TEST_RUN_2026-11-30.txt` (27,361 bytes; SHA-256 `14c939e8b99f794e70b87aa4daa9d7367225d34261024251663f7c15d2967601`); launching-shell result separately records the exit code | `pytest_out.txt` (3,208 bytes; local, ignored and not committed) |
| Collected | 295 | Not recorded in the log |
| Passed | 295 | 286 |
| Failed | 0 | Not separately recorded |
| Skipped | 0 | Not separately recorded |
| Test errors | 0 | Not separately recorded |
| Xfailed | 0 | Not separately recorded |
| Xpassed | 0 | Not separately recorded |
| Duration | 377.78 seconds (0:06:17) | 324.44 seconds (0:05:24) |
| Exit code | 0, recorded by the launching shell; not recorded in the pytest transcript | Not preserved |
| Cleanup | `PermissionError: [WinError 5]` after the passing summary | `PermissionError: [WinError 5]` after the passing summary |

Latest summary line:

```text
295 passed in 377.78s (0:06:17)
```

Historical summary line:

```text
286 passed in 324.44s (0:05:24)
```

The `pytest_out.txt` filesystem timestamp is not an independently authenticated run date. The latest log filename carries 2026-11-30, but the log itself does not record a date.

## 6. Test Isolation

Inspection of `tests/conftest.py` verified these isolation measures:

- The `tmp_db` fixture redirects the database module to a fresh `test.db` under pytest's per-test temporary directory and initializes that temporary database.
- The `test_app` fixture redirects application upload writes and the administrator route's upload path to a temporary `uploads` directory.
- The fixture sets `DESIGNSCORE_CLIP_WARMUP=0` before loading the application, disabling background CLIP warm-up during tests.

These observations support isolation of database and upload writes exercised through these fixtures. They do not establish that every possible side effect of every test or imported module is isolated.

## 7. Post-Test Cleanup Exception

After each run printed its passing summary, an exception occurred during pytest's atexit cleanup:

```text
PermissionError: [WinError 5] Access is denied
```

The traceback identifies `_pytest.pathlib.cleanup_numbered_dir` and an attempted unlink of the temporary `pytest-current` path. The launching shell recorded exit code 0 for the latest run despite this exception; the historical process exit code was not preserved.

This exception occurs after the test process has completed. It is not a test failure and does not alter the pass counts. The available output identifies the cleanup operation that received the access-denied error but does not establish why Windows denied that operation. The issue remains unresolved and is not claimed to be fixed.

## 8. Limitations

- This report covers automated pytest collection and execution only. Full verbose output for the latest run and the historical terminal output are preserved; the latest launching-shell exit code is separately recorded.
- No manual testing, performance measurement, coverage percentage or application-wide defect assessment was performed for this baseline.
- A passing test suite does not prove that the entire system is defect-free.
- The underlying cause of the Windows temporary-directory cleanup exception is unknown.
- The historical log did not separately record failed or skipped counts or an exit code.
- No preserved output exists for executions claiming 218.85 s, 258.04 s, 222.95 s or 322.55 s; they are not reported as verified.

## 9. Overall Assessment

**Latest full run verified; historical output preserved**

The preserved latest full execution output lists all 295 tests as passed and records the summary `295 passed in 377.78s (0:06:17)`. The launching shell separately recorded exit code 0. A post-summary cleanup `PermissionError` occurred and was not a test failure. The historical preserved output records 286 passed in 324.44 seconds; its exit code and separate failed/skipped counts were not preserved. Both runs were followed by the same unresolved, non-fatal cleanup exception.

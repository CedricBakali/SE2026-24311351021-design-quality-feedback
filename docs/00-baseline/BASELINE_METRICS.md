# DesignScore v0.7-asbuilt Baseline Metrics

## 1. Scope and evidence

This report records the repository and code-size snapshot, a custom static complexity estimate, and the previously executed automated test baseline. It does not claim test coverage, model accuracy, fairness, performance or production readiness. The underlying source-based audit is [AS_BUILT_SYSTEM_AUDIT.md](../../documentation/AS_BUILT_SYSTEM_AUDIT.md); test execution details are in [BASELINE_TEST_REPORT.md](../../documentation/BASELINE_TEST_REPORT.md).

## 2. Repository and baseline identity

| Measure | Recorded state |
|---|---|
| Branch | `main` |
| HEAD | `411b27cc4c3b9adc68ec3e0bea494cc66fb6e564` |
| Git tags | `v0.7-asbuilt` exists locally and on `origin`; created retrospectively |
| `v0.7-asbuilt` target | `411b27cc4c3b9adc68ec3e0bea494cc66fb6e564` |
| Application source changes relative to HEAD | None found during the assessment |

The assessment-time status included staged `.gitignore` and `documentation/DesignScore_Thesis.docx`; the thesis also had a working-copy modification relative to the staged version. `documentation/AS_BUILT_SYSTEM_AUDIT.md` and `documentation/BASELINE_TEST_REPORT.md` were untracked at that point. This paragraph records the state before creation of the files in this `docs/00-baseline/` directory; it is not a claim about the later working-tree status.

## 3. System size

Counts are based on Git-tracked source files in the selected code extensions. Physical lines include blank lines and comments. The nonblank count excludes blank lines but still includes comments.

| Group or measure | Files | Physical lines |
|---|---:|---:|
| Total tracked source files | 77 | 19,844 |
| Nonblank lines, total | — | 15,717 |
| Application/non-test/non-script group, including templates and static assets | 53 | 14,217 |
| Tests, including `conftest.py` | 22 | 5,127 |
| Scripts | 2 | 500 |

| Tracked language/file type | Files |
|---|---:|
| Python | 51 |
| HTML | 15 |
| CSS | 10 |
| JavaScript | 1 |

The count excludes generated files, virtual environments, model weights, documents and file types outside the selected source extensions. The “application” group includes non-test/non-script HTML, CSS and JavaScript as well as application code. It should not be interpreted as Python-only lines of code.

## 4. Complexity metrics

No installed Radon, Lizard or Xenon result was available. The following values come from a **custom Python AST estimate**, not a standard complexity tool.

| Measure | Estimate |
|---|---:|
| Application Python files analyzed | 27 |
| Functions and methods analyzed | 212 |
| Mean estimated complexity | 4.5 |
| Median estimated complexity | 3 |
| Maximum estimated complexity | 25 |
| Functions at or above 10 | 20 |
| Functions at or above 20 | 4 |

Highest individual estimates:

| Function | Estimated complexity | Source |
|---|---:|---|
| `assess_suitability` | 25 | [suitability.py](../../app/services/suitability.py) |
| `score_color_harmony` | 25 | [analysis.py](../../app/services/analysis.py) |
| `translate` | 24 | [plain_language.py](../../app/services/plain_language.py) |

The custom method starts each function at 1 and adds points for selected decision/control-flow constructs, including branches, loops, exception handlers, boolean operands and comprehensions. Function length estimates from source spans were 111 lines for `assess_suitability`, 63 for `score_color_harmony` and 97 for `translate`. Different complexity conventions can produce different values; comparisons with a standard tool or other projects are not warranted.

## 5. Test baseline and coverage

The historical `pytest_out.txt` output records 286 passed in 324.44 seconds; its exit code and separate failed/skipped counts were not preserved. The full verbose output in `TEST_RUN_2026-11-30.txt` lists all 295 tests as passed and ends with the 377.78-second summary; the launching shell separately recorded exit code 0. A post-summary cleanup `PermissionError` was not a test failure. A separate collection-only check on 30 November collected 295 cases without executing them.

| Test measure | Evidence |
|---|---|
| Latest verified full execution | 295 passed; 0 failed; 0 skipped; 0 errors; 0 xfailed; 0 xpassed; 377.78 seconds (0:06:17) |
| Latest execution exit code | 0, recorded by the launching shell; full verbose output is preserved |
| Historical preserved execution (`pytest_out.txt`, local and ignored) | 286 passed in 324.44 seconds (0:05:24) |
| Historical run failed/skipped counts | Not separately recorded in the preserved output |
| Historical run exit code | Not preserved |
| Collection-only check, 30 November | 295 collected; no tests executed |
| Unpreserved claims (218.85 s, 258.04 s, 222.95 s, 322.55 s) | No raw output located; not reported as verified executions |
| Test commands | Latest: `.\.venv\Scripts\python.exe -m pytest -v`; historical: `.\.venv\Scripts\python.exe -m pytest -q` |

**Line coverage: NOT MEASURED. Branch coverage: NOT MEASURED.** Coverage tooling was not available in the project environment during the metrics assessment. No coverage percentage is inferred from either test result or the collection count. Neither result establishes model accuracy or that the entire system is defect-free.

### Post-test cleanup exception

Both available summaries were followed by the same atexit cleanup exception. After the latest run printed `295 passed in 377.78s (0:06:17)`, and after the historical run printed `286 passed in 324.44s (0:05:24)`, pytest raised `PermissionError: [WinError 5] Access is denied` in `_pytest.pathlib.cleanup_numbered_dir` while attempting to unlink the temporary `pytest-current` path. The exception occurs after the passing summary and is not a test failure. The latest launching shell recorded exit code 0; the complete verbose output for that run is preserved. The historical exit code was not preserved. The reason Windows denied the operation has not been established; the issue remains unresolved.

## 6. Open limitations and risks

Priorities indicate recommended investigation order, not measured severity. “Potential” and “unvalidated” findings are not presented as confirmed exploitable defects.

| Finding | Evidence and classification | Priority |
|---|---|---|
| No completed human-rated validation for CLIP/NIMA or proof of agreement with the intended design population. | The validation scaffold states that no ratings dataset or results are supplied; inference tests do not prove accuracy. See [validate_clip.py](../../scripts/validate_clip.py). **Unvalidated model assumption.** | High |
| Required resized/recompressed ±5% score consistency has not been measured. | OpenCV k-means is not explicitly seeded in the analysis path. See [analysis.py](../../app/services/analysis.py). **Unvalidated reliability requirement; potential repeatability concern.** | High |
| No Malawian-design fairness audit or mitigation results were identified. | No audit dataset or result was established in the inspected evidence. **Unvalidated fairness requirement.** | High |
| Upload validation relies on extension and request-size checks; independent content-signature validation was not identified. Files are saved before decoding, so failed processing may leave an upload. | See [app.py](../../app.py). **Confirmed limitation.** | Medium |
| Administrator training-path handling uses a string-prefix check and does not establish canonical post-join containment. | See [training.py](../../app/routes/training.py). **Potential security weakness; not an exploit finding.** | High |
| Logout is a GET route; no login rate limit, lockout or backoff was identified. Explicit production cookie settings were not verified. | See [auth.py](../../app/routes/auth.py) and the [security audit](../../documentation/AS_BUILT_SYSTEM_AUDIT.md#12-security-assessment). **Confirmed route design / unverified or absent controls.** | Medium |
| Legacy database schema allows nullable `analyses.user_id` and lacks the fresh-schema role check. | See [database.py](../../app/models/database.py). **Confirmed data-integrity limitation.** | Medium |
| Broad exception handling and limited logging reduce diagnostic visibility; upload-analysis exception text may be exposed to the caller. | See [app.py](../../app.py) and the audit’s error-handling findings. **Confirmed implementation concern.** | Medium |
| Administrator data management does not include an identified workflow for editing or deleting individual assessment records. | See [admin.py](../../app/routes/admin.py) and the functional assessment in the [audit](../../documentation/AS_BUILT_SYSTEM_AUDIT.md#5-functional-implementation-assessment). **Incomplete functionality.** | Low/Medium |
| The VLM module is empty and no project-specific model validation study was identified. | See [vlm_analyzer.py](../../app/ai/vlm_analyzer.py) and [validate_clip.py](../../scripts/validate_clip.py). **Not implemented / not validated.** | Future enhancement |
| The pytest Windows cleanup `PermissionError` remains unexplained. | See [BASELINE_TEST_REPORT.md](../../documentation/BASELINE_TEST_REPORT.md). **Post-test cleanup issue, separate from test results.** | Low |
| Earlier README statements conflicted with the inspected source and recorded baseline: they referred to 128 passed tests, six principles in one place and no combined score. | See [README.md](../../README.md), compared with [combined.py](../../app/services/combined.py), the eight-principle assessment and the baseline report. **Historical documentation inconsistency.** | Medium |

Account deletion also performs filesystem cleanup outside the database transaction; failed file removals can leave files after database rows are deleted. This is a confirmed reliability limitation documented in the [as-built audit](../../documentation/AS_BUILT_SYSTEM_AUDIT.md#11-authentication-and-user-roles).

## 7. Measurement limitations

- Counts are tracked-file and physical-line counts under the stated extension and grouping rules; they are not generated by a standardized LOC analyzer.
- Complexity values are a custom AST estimate with a documented decision-point method; no standard complexity-tool version or score is available.
- Coverage is not measured. The baseline’s successful test result is historical and was not repeated for this report.
- Human agreement, model accuracy, image-transformation consistency, cultural fairness, throughput and production readiness were not measured.
- Model weights were present during the prior audit and test run, but their availability on another machine or deployment was not established.
- The reports distinguish source implementation, test evidence, unvalidated assumptions and unresolved concerns; no claim of defect-free operation is made.

## 8. Recommended measurement priorities

1. Conduct and document the expert-rating study required for the agreement target.
2. Measure scores across the specified resize/recompression transformations.
3. Perform the Malawian-design fairness audit and document mitigation or limitations.
4. Define region-grounded feedback acceptance criteria and test them.
5. Review upload validation/cleanup, administrator path containment and session protections.
6. Measure line and branch coverage when coverage tooling is available through the approved project workflow.
7. Investigate the pytest cleanup exception separately from test failures.

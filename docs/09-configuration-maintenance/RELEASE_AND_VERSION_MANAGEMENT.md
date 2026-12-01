# Release and Version Management

**Assignment token:** CB21-G3PN-TG26

# 1. As-built baseline and tag

The original as-built baseline is commit `411b27cc4c3b9adc68ec3e0bea494cc66fb6e564`, titled “Add administrator account deletion.”

The annotated Git tag `v0.7-asbuilt` was created retrospectively on 30 November 2026 and points to that original baseline commit. It was successfully pushed to `origin`. The tag records the baseline for traceability; it does not mean that the tag existed before the documentation work.

# 2. Semantic version recommendation

Future releases may use `MAJOR.MINOR.PATCH`:

- Major: incompatible database/API/security behavior.
- Minor: backward-compatible feature or module.
- Patch: fix or data migration correction.

# 3. Release gates

1. Requirements and traceability reconciled.
2. Characterisation and regression evidence available.
3. Database migration backup/restore verified.
4. Dependency/SBOM review current.
5. Security findings dispositioned.
6. Performance/reliability targets measured or explicitly deferred.
7. UAT and known limitations approved.

# 4. Release evidence

No release is complete without:

- revision and tag proposal;
- source checksum or commit;
- test report;
- migration report;
- dependency inventory;
- defect disposition;
- rollback instructions.

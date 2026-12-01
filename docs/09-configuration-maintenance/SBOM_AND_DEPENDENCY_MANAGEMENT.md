# SBOM and Dependency Management

**Assignment token:** CB21-G3PN-TG26

# 1. Existing dependencies

The inspected `requirements.txt` includes Flask, Werkzeug, OpenCV, Pillow, NumPy, pytest, PyTorch, torchvision, Transformers, timm, scikit-learn, joblib, ReportLab and pypdf.

# 2. SBOM procedure

Before release:

1. Export exact resolved package versions.
2. Record direct and transitive dependencies.
3. Record package manager, Python version and operating system.
4. Record package hashes if reproducible packaging is used.
5. Query approved vulnerability databases.
6. Record CVE, severity, fixed version and disposition.
7. Review model-weight provenance separately from Python packages.

# 3. Vulnerability management

No vulnerability scan result is available. Package versions shall not be described as vulnerability-free. Critical findings require remediation or documented risk acceptance.

# 4. Model assets

- CLIP: `openai/clip-vit-base-patch32`.
- NIMA: VGG-16 AVA checkpoint.
- Weights are runtime assets and shall not be committed.
- Record model source, checksum/version, license, download URL and validation status.

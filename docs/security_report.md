# Security Report — Week 10 DevSecOps Pipeline

## Executive Summary
This report documents the security assessment and remediation of an intentionally vulnerable Flask application (`app/app.py`) as part of the TechRise 3.0 DevSecOps Week 10 assignment. Three automated tools — Bandit (SAST), pip-audit (SCA), and Gitleaks (secret detection) — were integrated into a GitHub Actions pipeline that runs on every pull request to `main`. Bandit identified 11 findings across Low, Medium, and High severity. pip-audit identified 49 known CVEs across 7 outdated dependencies. Gitleaks detected 2 hardcoded secrets (an AWS-style key and a GitHub PAT) directly in source code, plus a third hardcoded database password caught manually before commit. All findings were remediated: vulnerable dependencies were upgraded, and hardcoded secrets were moved to environment variables. The pipeline is configured to fail the build whenever any of the three tools reports a finding.

## Security Tools Used
| Tool | Purpose | Category |
|---|---|---|
| Bandit | Scans Python source code for insecure coding patterns | SAST |
| pip-audit | Scans `requirements.txt` against known CVE databases | SCA |
| Gitleaks | Scans git history and working tree for hardcoded secrets | Secret Detection |

## Bandit Findings & Analysis
Initial scan (`docs/bandit_initial_scan.txt`) found **11 issues**: 4 Low, 3 Medium, 4 High severity.

| # | Issue | Severity | Location | CWE |
|---|---|---|---|---|
| 1 | Import of `subprocess` module | Low | app.py:3 | CWE-78 |
| 2 | Import of `pickle` module | Low | app.py:4 | CWE-502 |
| 3 | Hardcoded password string (`DB_PASSWORD`) | Low | app.py:11 | CWE-259 |
| 4 | MD5 used for password hashing | High | app.py:16 | CWE-327 |
| 5 | `os.system()` with unsanitized input (command injection) | High | app.py:22 | CWE-78 |
| 6 | `subprocess` call with `shell=True` (command injection) | High | app.py:29 | CWE-78 |
| 7 | Use of `eval()` on user input | Medium | app.py:36 | CWE-78 |
| 8 | `pickle.loads()` on untrusted data (insecure deserialization) | Medium | app.py:43 | CWE-502 |
| 9 | `random.random()` used for token generation (weak RNG) | Low | app.py:48 | CWE-330 |
| 10 | Flask app run with `debug=True` | High | app.py:55 | CWE-94 |
| 11 | App bound to all interfaces (`0.0.0.0`) | Medium | app.py:55 | CWE-605 |

## Dependency Findings & CVEs
pip-audit initial scan found **49 known vulnerabilities across 7 packages**:

| Package | Vulnerable Version | Fixed Version |
|---|---|---|
| flask | 0.12.2 | 3.1.3 |
| jinja2 | 2.10.1 | 3.1.6 |
| requests | 2.19.1 | 2.33.0 |
| werkzeug | 0.15.4 | 3.1.6 |
| pyyaml | 5.1 | 5.4 |
| idna | 2.7 | 3.15 |
| urllib3 | 1.23 | 2.7.0 |

**Remediation:** all packages in `requirements.txt` were upgraded to the fixed versions listed above. Re-running `pip-audit` after the upgrade confirmed the vulnerability count dropped to 0 (see `docs/pip_audit_after.txt`).

## Secret Findings
Three fake secrets were intentionally inserted into `app/app.py` to test Gitleaks detection:

| Secret | Type | Rule ID |
|---|---|---|
| `DB_PASSWORD` | Hardcoded database password | generic |
| `AWS_SECRET_ACCESS_KEY` | AWS-style secret key | generic-api-key |
| `GITHUB_PAT` | GitHub Personal Access Token | github-pat |

`gitleaks detect` (see `docs/gitleaks_before.json`) confirmed all three were detectable in the working tree/commit history.

## Remediation Steps Taken
1. Upgraded all vulnerable dependencies in `requirements.txt` to patched versions.
2. Replaced all three hardcoded secrets with `os.environ.get("VAR_NAME", "")` calls, and added a `.env.example` template documenting required environment variables without exposing real values.
3. Added `.env` to `.gitignore` to prevent future accidental commits of real secrets.
4. Re-ran `gitleaks detect` to confirm the current working file (`app/app.py`) contains zero hardcoded secrets (findings only remain in historical commits, which is expected and serves as before/after evidence).
5. Committed all fixes and verified via a pull request that the GitHub Actions pipeline runs Bandit, pip-audit, and Gitleaks on every PR to `main`.

## Final Result & Pipeline Verification
The GitHub Actions pipeline (`.github/workflows/security-pipeline.yml`) triggers on every pull request to `main` and runs Bandit, pip-audit, and Gitleaks independently (using `continue-on-error` per step), then fails the overall job if any tool reports a finding. This was verified with:
- **A failing run** — triggered against the vulnerable application, correctly failing due to Bandit findings.
- **A passing run** — after remediation, confirming the pipeline correctly reports success once all findings are resolved.

(See attached screenshots: Screenshot 1 — successful run, Screenshot 2 — failed run.)

## Lessons Learned
- Automated security scanning catches issues that are easy to miss in manual code review, particularly insecure deserialization and command injection patterns.
- Secrets should never be hardcoded even temporarily during development — `.env` + `.gitignore` from the start of a project prevents accidental exposure.
- Git history retains secrets even after they're removed from the current file version; true remediation requires either accepting the historical exposure (rotate the real credential) or rewriting history, which was out of scope here since these were fake demo secrets.
- Running each security tool independently (rather than stopping at the first failure) gives a complete picture of all issues in a single pipeline run, rather than requiring multiple round trips.
- Shifting security checks to the pull request stage (shift-left) catches problems before they reach `main`, which is far cheaper than finding them in production.

## Screenshots of Pipeline Runs
See attached: successful pipeline run and failed pipeline run screenshots from the GitHub Actions tab.

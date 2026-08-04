# Part 8 — CI/CD Analysis

**1. Why should security testing happen before deployment instead of after?**
Fixing a vulnerability before code reaches production is far cheaper and lower-risk than fixing it afterward. Post-deployment, a vulnerability may already have been exploited, requires an emergency patch and possible incident response, and can damage user trust or cause data loss. Catching issues pre-deployment means they're fixed in a controlled development environment with no live impact.

**2. Explain Shift Left Security.**
Shift Left Security means moving security testing earlier in the software development lifecycle — as close to the point where code is written as possible — rather than treating it as a final gate before release. In this pipeline, security checks (Bandit, pip-audit, Gitleaks) run automatically on every pull request, so vulnerabilities are caught during code review rather than after merge or deployment.

**3. What is the purpose of GitHub Actions in an automated workflow?**
GitHub Actions automates tasks in response to repository events (like a pull request or push). In this project, it automatically runs the security pipeline every time a PR targets `main`, removing the need for a developer to manually run Bandit, pip-audit, and Gitleaks — ensuring the checks are consistent and can't be skipped.

**4. What happens if Bandit returns a High severity finding during a pull request check?**
The Bandit step runs and reports its findings; because `continue-on-error: true` is set, later steps (pip-audit, Gitleaks) still run so a complete picture of all findings is gathered. However, the pipeline's final "Fail pipeline if any scan failed" step checks Bandit's outcome and exits with a non-zero code if it failed, which marks the overall check as failed on the pull request — blocking merge if branch protection is enabled.

**5. Why are pull requests an ideal place to perform automated security testing?**
A pull request represents a proposed change before it's merged into the main codebase, giving a natural checkpoint to validate the change is safe. Running scans at this stage means a reviewer sees security results alongside the code review, insecure code never reaches `main` in the first place, and developers get fast feedback while the change is still fresh in their mind — much easier to fix than a scan run days or weeks later.

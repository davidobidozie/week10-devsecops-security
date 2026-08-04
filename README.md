# Week 10 DevSecOps Security Pipeline

## Overview
This project demonstrates an automated DevSecOps security pipeline for a Python Flask application, built as part of TechRise 3.0 - Cybersecurity and DevSecOps. The pipeline integrates Static Application Security Testing (SAST), Software Composition Analysis (SCA), and Secret Detection into GitHub Actions, running automatically on every pull request to main.

## Structure
- app/ : Vulnerable Flask application (intentional flaws)
- .github/workflows/ : GitHub Actions CI/CD pipeline
- docs/ : Security scan reports and findings
- requirements.txt : Python dependencies

## Security Tools
- Bandit - SAST, scans Python code for insecure patterns
- pip-audit - SCA, scans dependencies for known CVEs
- Gitleaks - Secret detection, scans for hardcoded credentials

## Pipeline
The pipeline (.github/workflows/security-pipeline.yml) triggers on every pull request targeting main, runs all three scans, and fails the build if any tool reports findings.

## Setup / Run Locally
pip install -r requirements.txt
pip install bandit pip-audit
bandit -r app/ -ll
pip-audit -r requirements.txt
gitleaks detect --source .

## Security Report
See docs/security_report.md for full findings, remediation, and lessons learned.

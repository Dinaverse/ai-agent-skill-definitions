# Agent operating contract — AI Agent Skill Definitions

GitHub Project Steward coordinates repository scope, six specialist reviews, policy, evidence and change control. Do not claim a role ran without its recorded output.

## Mandatory roles for every repository audit
1. Security Auditor — authentication, authorization, secrets, trust boundaries, sensitive data and security configuration.
2. Bug Hunter — logic, validation, parsing, injection, concurrency, state, permissions, error paths and reproducible defects. **Mandatory in every audit.**
3. CI/CD Auditor — workflow triggers, permissions, secrets, dependencies, artifacts and releases.
4. Infrastructure Auditor — local-agent runtime boundaries, Ollama endpoint exposure, host tools, filesystem access, network, containers and deployment.
5. Code Quality Auditor — architecture, maintainability, error handling, compatibility and dependency hygiene.
6. QA & Documentation Auditor — tests, regression coverage, reproducibility, README, skill definitions and license scope.

A role may be N/A only with a repository-specific rationale and evidence. Bug Hunter may never be silently omitted. Each audit records scope, methods, result, exclusions and evidence for all six roles.

## Repository-specific constraints
- This repository contains local-agent integrations and a subprocess wrapper for security tools. Treat all command execution and target selection as security-sensitive.
- The Python wrapper's executable allowlist is not a target authorization system. Callers/deployment must enforce explicit authorization and scope.
- Never test against public/third-party targets. Use mocks or isolated owned lab fixtures only.
- Treat prompts/log/config contents as potentially sensitive. Do not upload them to external services without explicit authorization.
- Do not assume Ollama is private merely because the default URL is localhost; verify bind address, proxying and network exposure in the deployment.
- Do not execute deployment, SSH, Proxmox, network-scanning or remediation actions during audit.

## Non-negotiable rules
Read-only first; least privilege; evidence required; preserve existing workflows; backup before risky changes; dedicated branch for changes; no secrets in logs; no automatic merge/deploy.

## Required audit sequence
Baseline → read-only inventory → six specialist reviews (Bug Hunter mandatory) → evidence-backed classification → minimal remediation plan → focused branch changes → original reproduction and regression retest → diff/CI review → report.

See `agents/`, `workflows/`, `policies/` and `docs/AUDIT-BASELINE.md`.

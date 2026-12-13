# Initial Audit Findings

Baseline: `d305bfb2756b0b159649af3add917c41c1175ae5` (2026-12-13).

## F-001 — Ollama HTTP request has no timeout

- Type: Reliability
- Severity: Medium
- Confidence: Confirmed
- Status: Fixed-pending-retest
- Evidence: `ollama_suite.py` called `requests.post(OLLAMA_URL, ...)` without a timeout.
- Impact: A stalled local API connection/read could block a skill invocation indefinitely.
- Remediation: Add a bounded 30-second request timeout and call `raise_for_status()` so HTTP error responses are not silently treated as successful JSON.
- Retest: New mocked tests cover timeout parameter, timeout exception and HTTP error handling. Await CI result on the change branch.

## F-002 — Executable allowlist does not authorize targets or callers

- Type: Security design / authorization boundary
- Severity: Medium (provisional; depends on integration reachability)
- Confidence: Strong evidence for code-level absence; exploitability unverified
- Status: Open
- Evidence: `native_security_tools_function.py` checks `tool in self.allowed_tools` and invokes the executable with caller-supplied parsed arguments. This file contains no user/role authorization or target-scope validation.
- Impact: If the Open WebUI/tool registration exposes this function to an untrusted or insufficiently authorized caller, an allowed network tool may be directed at an out-of-scope target.
- Limitation: Open WebUI configuration, caller permissions, network egress controls and deployment policy are not in this repository snapshot. No remote vulnerability is confirmed.
- Remediation: Enforce authenticated caller authorization and explicit target scope at the actual invocation boundary; default deny when scope is absent. Test only with mocks and owned lab fixtures.

## F-003 — File contents are read without an upper bound

- Type: Reliability / data handling
- Severity: Low to Medium (context dependent)
- Confidence: Confirmed
- Status: Open
- Evidence: `document_code` and `audit_config` call `read()` without a size bound; `summarize_log` reads the entire file before slicing the last 5000 characters.
- Impact: Large files can cause memory pressure; log/config/code content is included in a prompt sent to the configured Ollama endpoint.
- Limitation: Endpoint bind/proxy exposure and practical file-size limits are not verified. No data exfiltration finding is asserted.
- Remediation: Bound reads before loading full content; document data handling and verify Ollama is restricted to trusted local access.

## F-004 — README contains unverified implementation and setup references

- Type: Documentation
- Severity: Low
- Confidence: Confirmed for absence from inspected tracked tree
- Status: Open
- Evidence: Baseline tree did not contain `requirements.txt`, `deploy.sh`, `gemini_cli_bridge.py`, `DEVELOPMENT.md`, `docs/INTEGRATION.md`, `samples/` or the documented `skills/` package.
- Impact: Users may follow setup/examples that are not executable from this repository alone.
- Limitation: These assets may exist in another deployment context; only the repository tree was inspected.
- Remediation: Distinguish examples/architecture intent from implemented and tracked capabilities; maintain a verified file inventory.

## Audit coverage and limitations

- Security Auditor: source-level invocation/target authorization and prompt/data-flow review.
- Bug Hunter: subprocess validation/error handling, HTTP behavior, file-read boundaries and README/code drift.
- CI/CD Auditor: existing workflow reviewed; it uses contents:read, Python 3.11/3.12, AST parse and unittest; no dependency install initially.
- Infrastructure Auditor: repository has no deployment/Open WebUI/Ollama host configuration; those boundaries remain unverified.
- Code Quality Auditor: small Python utilities; dependency declaration missing at baseline; file-reading and error-handling behavior noted.
- QA & Documentation Auditor: README references compared with tracked tree; skill files are non-UTF-8 and were not semantically reviewed.

No live tools, targets, lab services, credentials or network endpoints were accessed.

# Bug Hunting Procedure

## High-value paths
- Tool selection and executable resolution: allowlist bypass, PATH assumptions, missing executable.
- Argument parsing: malformed quotes, null bytes, non-string values, option confusion, shell operators.
- Process lifecycle: timeout, stderr/stdout handling, nonzero exit, oversized output and child processes.
- Ollama HTTP: connect/read timeout, HTTP error, invalid JSON, missing response key and unreachable endpoint.
- File operations: nonexistent/unreadable file, encoding, huge files, directory path and sensitive content.
- CLI: missing/unknown actions and argument count.
- Documentation: claimed modules, commands, files, metrics and deployment assets absent from tree.

## Safe reproduction
Use unittest mocks and temporary files only. Do not invoke real security tools, scan any target, access credentials, or send log/config content to external services.

## Finding record
Type; severity (Critical/High/Medium/Low/Informational); confidence (Confirmed/Strong evidence/Suspected/Unverified); status (Open/Accepted risk/Mitigated/Fixed-pending-retest/Retested/Closed); affected commit/path; prerequisites; expected/actual; sanitized evidence; impact; remediation; retest.

A code-level missing guard is a design finding unless a reachable deployment path and impact are demonstrated. Do not infer exploitability from a README diagram.

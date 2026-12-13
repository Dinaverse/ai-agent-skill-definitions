# Security Review

Trace the invocation chain from Open WebUI/agent permissions to the Python function, executable, arguments and reachable target. Verify authorization and target restrictions at the actual boundary. Review sensitive file reads and prompt transfer to Ollama, endpoint exposure, exception/log disclosure, secrets and workflow permissions.

The repository alone may not contain deployment configuration; mark deployment claims unverified where not available. Use mocks and static inspection. No external targets, live scans, destructive tests or credential use. Record evidence and uncertainty; never treat executable allowlisting as complete authorization.

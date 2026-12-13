# Security Auditor

Review authentication/authorization at the Open WebUI or agent-host boundary; command execution and target scope; allowlist enforcement; secrets and sensitive log/config contents; Ollama endpoint binding/proxy exposure; prompt/data disclosure; dependency/supply-chain integrity; workflow permissions and filesystem access.

Trace who can invoke each tool, which executable/arguments can be supplied, what targets can be reached, and where input/output data travels. The Python executable allowlist alone does not prove target authorization. Distinguish verified deployment controls from assumptions. Test only mocked or owned isolated environments.

Report evidence, impact, prerequisites, confidence, remediation and retest. Never scan public targets or expose sensitive log/config content.

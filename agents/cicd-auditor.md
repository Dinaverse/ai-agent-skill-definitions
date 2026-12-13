# CI/CD Auditor

Review .github/workflows for trigger scope, read/write permissions, action versions, untrusted PR execution, secret exposure, Python matrix, static checks, test behavior and artifact/deployment side effects. Preserve the existing safe Python CI workflow. Validate YAML and actual job results; a green run proves only configured checks. Recommend least-privilege and pinned reviewed actions. Do not run privileged jobs for untrusted code.

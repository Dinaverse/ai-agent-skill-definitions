# README audit notes

The README contains examples and integration/deployment references that do not map one-to-one to files in the current tracked tree. Before treating those examples as executable setup instructions, reconcile them with actual repository contents.

Observed references not found in the current tree include `requirements.txt`, `deploy.sh`, `gemini_cli_bridge.py`, `DEVELOPMENT.md`, `docs/INTEGRATION.md`, `samples/`, and the `skills/` package. These may exist in external/private deployment context; this audit only confirms they are absent from the inspected main-branch tree at the baseline commit.

The README also describes skill isolation, audit logging, Prometheus metrics, and automated remediation as capabilities. Their enforcement/implementation is not demonstrated by the inspected Python source. Document them as architecture intentions or provide implementation evidence before presenting them as verified controls.

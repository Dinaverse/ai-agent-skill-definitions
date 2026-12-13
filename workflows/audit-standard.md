# Audit Workflow — AI Agent Skill Definitions

All six roles in `agents/` are mandatory for each audit; Bug Hunter is mandatory and independently records its result.

1. Record repository, base commit, authorization, environment and exclusions.
2. Inventory README, AGENTS, Python source, skill files, tests, workflow, licensing and integration assumptions.
3. Review code read-only; do not execute security tools or connect to lab services.
4. Run six specialist reviews and record scope/method/result/evidence for each.
5. Classify findings by type, severity, confidence and status.
6. Propose minimal changes with rollback and regression criteria.
7. Use a dedicated branch; preserve existing workflows and license scope.
8. Run mocked/unit/static checks; no live third-party testing.
9. Retest each fix, inspect complete diff and Actions result.
10. Report findings, changed files, tests, limitations and residual risk.

N/A requires a reason. Missing evidence is not a pass.

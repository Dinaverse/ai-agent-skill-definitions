from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


class AuditContractTests(unittest.TestCase):
    def test_all_six_roles_are_defined(self):
        roles = [
            "security-auditor", "bug-hunter", "cicd-auditor",
            "infrastructure-auditor", "code-quality-auditor",
            "qa-documentation-auditor",
        ]
        for role in roles:
            with self.subTest(role=role):
                self.assertTrue((ROOT / "agents" / f"{role}.md").is_file())

    def test_bug_hunter_is_mandatory_in_operating_contract_and_workflow(self):
        agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8").lower()
        workflow = (ROOT / "workflows/audit-standard.md").read_text(encoding="utf-8").lower()
        self.assertIn("bug hunter", agents)
        self.assertIn("mandatory", agents)
        self.assertIn("bug hunter", workflow)
        self.assertIn("mandatory", workflow)

    def test_evidence_and_bug_hunting_procedures_exist(self):
        self.assertTrue((ROOT / "workflows/bug-hunting.md").is_file())
        self.assertTrue((ROOT / "policies/evidence-required.md").is_file())
        self.assertTrue((ROOT / "docs/AUDIT-BASELINE.md").is_file())


if __name__ == "__main__":
    unittest.main()

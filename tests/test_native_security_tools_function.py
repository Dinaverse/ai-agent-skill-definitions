import subprocess
import unittest
from unittest.mock import patch

from native_security_tools_function import Tools


class NativeSecurityToolsTests(unittest.TestCase):
    @patch("native_security_tools_function.shutil.which", return_value="/usr/bin/nmap")
    @patch("native_security_tools_function.subprocess.run")
    def test_invokes_allowlisted_tool_without_shell(self, run, _which):
        run.return_value = subprocess.CompletedProcess([], 0, "scan complete", "")
        self.assertEqual(Tools().run_security_tool("nmap", "-sV 'host name'"), "scan complete")
        args, kwargs = run.call_args
        self.assertEqual(args[0], ["/usr/bin/nmap", "-sV", "host name"])
        self.assertIs(kwargs["shell"], False)
        self.assertEqual(kwargs["timeout"], 120)

    @patch("native_security_tools_function.subprocess.run")
    def test_rejects_non_allowlisted_tool_before_execution(self, run):
        result = Tools().run_security_tool("bash", "-c 'id'")
        self.assertIn("not in the allowed list", result)
        run.assert_not_called()

    @patch("native_security_tools_function.shutil.which", return_value="/usr/bin/nmap")
    @patch("native_security_tools_function.subprocess.run")
    def test_shell_operators_are_passed_as_plain_arguments(self, run, _which):
        run.return_value = subprocess.CompletedProcess([], 0, "ok", "")
        Tools().run_security_tool("nmap", "-sV example.test ; id")
        argv = run.call_args.args[0]
        self.assertEqual(argv, ["/usr/bin/nmap", "-sV", "example.test", ";", "id"])
        self.assertFalse(run.call_args.kwargs["shell"])

    @patch("native_security_tools_function.subprocess.run")
    def test_missing_executable_is_reported(self, run):
        with patch("native_security_tools_function.shutil.which", return_value=None):
            self.assertIn("not installed", Tools().run_security_tool("nmap", "-sn 127.0.0.1"))
        run.assert_not_called()

    @patch("native_security_tools_function.shutil.which", return_value="/usr/bin/nmap")
    @patch("native_security_tools_function.subprocess.run", side_effect=subprocess.TimeoutExpired("nmap", 120))
    def test_timeout_is_reported(self, _run, _which):
        self.assertIn("exceeded the 120-second timeout", Tools().run_security_tool("nmap", "-sn example.test"))

    def test_rejects_non_string_arguments(self):
        self.assertIn("must be provided as a string", Tools().run_security_tool("nmap", ["-sV"]))

    def test_rejects_null_byte(self):
        self.assertIn("null byte", Tools().run_security_tool("nmap", "-sV\x00"))


if __name__ == "__main__":
    unittest.main()

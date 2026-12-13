"""
title: Native Security Tools Executor
description: A function that allows Open WebUI to execute local Kali security tools.
author: Dina
"""

import shlex
import shutil
import subprocess


class Tools:
    """Run explicitly allowlisted security tools without invoking a shell."""

    def __init__(self, timeout_seconds: int = 120):
        self.allowed_tools = [
            "nmap", "whois", "theHarvester", "shodan", "dnsrecon", "enum4linux",
            "gobuster", "dirb", "ffuf", "wpscan", "nikto", "openvas", "nuclei",
            "msfconsole", "sqlmap", "xsser", "commix", "hydra", "hashcat", "john",
            "medusa", "aircrack-ng", "bettercap", "mimikatz", "bloodhound",
            "impacket", "dradis", "serpico", "shannon"
        ]
        if not isinstance(timeout_seconds, int) or timeout_seconds < 1:
            raise ValueError("timeout_seconds must be a positive integer")
        self.timeout_seconds = timeout_seconds

    def run_security_tool(self, tool: str, args: str = "") -> str:
        """Run an allowlisted executable with parsed arguments and no shell.

        `args` remains a string for compatibility with existing callers, but is
        tokenized with shlex and passed as an argv list. Shell operators are
        therefore ordinary argument text, never commands to execute.
        """
        if tool not in self.allowed_tools:
            return f"Error: Tool '{tool}' is not in the allowed list."
        if not isinstance(args, str):
            return "Error: Arguments must be provided as a string."
        if "\x00" in args:
            return "Error: Arguments contain a null byte."

        executable = shutil.which(tool)
        if executable is None:
            return f"Error: Tool '{tool}' is not installed or not available in PATH."

        try:
            argv = [executable, *shlex.split(args, posix=True)]
            result = subprocess.run(
                argv,
                shell=False,
                capture_output=True,
                text=True,
                timeout=self.timeout_seconds,
                check=False,
            )
            return result.stdout if result.stdout else result.stderr
        except ValueError as exc:
            return f"Error parsing arguments for {tool}: {exc}"
        except subprocess.TimeoutExpired:
            return f"Error: Tool '{tool}' exceeded the {self.timeout_seconds}-second timeout."
        except OSError as exc:
            return f"Error executing {tool}: {exc}"

"""Run explicitly with FORMA_E2E=1 after npm ci at the repository root."""
import json
import os
from pathlib import Path
import subprocess
import unittest
import test_accounts


@unittest.skipUnless(os.environ.get("FORMA_E2E")=="1","Set FORMA_E2E=1 for browser checks")
class MTR(unittest.TestCase):
    setUp=test_accounts.Accounts.setUp
    client=test_accounts.Accounts.client
    register=test_accounts.Accounts.register
    remove_students=test_accounts.Accounts.remove_students

    def test_core_in_browser(self):
        _,credentials=self.register(self.a)
        self.a.post("logout").raise_for_status()
        subprocess.run(["node","check_mtr.cjs"],cwd=Path(__file__).parent,
                       input=json.dumps(credentials),text=True,check=True,timeout=115)

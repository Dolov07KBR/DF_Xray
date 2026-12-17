"""Focused tests for safer defaults and password handling."""

from __future__ import annotations

import unittest
from unittest.mock import patch

from app import auth, config
from app.server import Request


class SecurityHardeningTests(unittest.TestCase):
    def test_no_default_bootstrap_password(self) -> None:
        self.assertEqual(config.DEFAULT_PASSWORD, "")
        with self.assertRaises(ValueError):
            auth.create_admin("admin", "")

    def test_proxy_ip_is_ignored_unless_trusted(self) -> None:
        request = Request(
            method="GET",
            path="/",
            query={},
            headers={"x-forwarded-for": "203.0.113.5"},
            cookies={},
            body=b"",
            remote="192.0.2.10",
            scheme="http",
            host="localhost",
        )
        with patch.object(config, "TRUST_PROXY", False):
            self.assertEqual(request.ip, "192.0.2.10")
        with patch.object(config, "TRUST_PROXY", True):
            self.assertEqual(request.ip, "203.0.113.5")


if __name__ == "__main__":
    unittest.main()

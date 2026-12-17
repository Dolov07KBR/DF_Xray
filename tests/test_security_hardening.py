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

    def test_administrator_passwords_require_eight_characters(self) -> None:
        with self.assertRaisesRegex(ValueError, "8"):
            auth.create_admin("admin", "short7")
        with self.assertRaisesRegex(ValueError, "8"):
            auth.set_password(1, "short7")

    def test_proxy_ip_and_url_are_ignored_unless_trusted(self) -> None:
        request = Request(
            method="GET",
            path="/",
            query={},
            headers={
                "x-forwarded-for": "203.0.113.5",
                "x-forwarded-host": "spoofed.example",
                "x-forwarded-proto": "https",
            },
            cookies={},
            body=b"",
            remote="192.0.2.10",
            scheme="http",
            host="panel.example",
        )
        with patch.object(config, "TRUST_PROXY", False), patch(
            "app.server.db.get_setting", return_value=""
        ):
            self.assertEqual(request.ip, "192.0.2.10")
            self.assertEqual(request.base_url(), "http://panel.example")
        with patch.object(config, "TRUST_PROXY", True), patch(
            "app.server.db.get_setting", return_value=""
        ):
            self.assertEqual(request.ip, "203.0.113.5")
            self.assertEqual(request.base_url(), "https://spoofed.example")


if __name__ == "__main__":
    unittest.main()

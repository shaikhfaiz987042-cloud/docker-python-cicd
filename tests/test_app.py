import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import app  # noqa: E402


class TestPayloads(unittest.TestCase):
    def test_health_ok(self):
        payload = app.health_payload()
        self.assertEqual(payload["status"], "ok")
        self.assertIn("service", payload)
        self.assertIn("version", payload)

    def test_root_lists_endpoints(self):
        payload = app.root_payload()
        self.assertIn("/health", payload["endpoints"])


if __name__ == "__main__":
    unittest.main()

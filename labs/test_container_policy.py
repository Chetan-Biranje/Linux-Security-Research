"""Offline container configuration review; no Docker daemon or external host required."""
import unittest


def violations(config):
    issues = []
    if type(config.get("uid")) is not int or config["uid"] <= 0:
        issues.append("non_root_required")
    if config.get("privileged") is not False:
        issues.append("privileged_mode")
    if config.get("read_only_root") is not True:
        issues.append("writable_root")
    if config.get("host_network") is not False:
        issues.append("host_network")
    return issues

class ContainerTests(unittest.TestCase):
    def test_hardened(self):
        self.assertEqual(violations({"uid": 1000, "privileged": False, "read_only_root": True, "host_network": False}), [])
    def test_missing_fields(self):
        self.assertEqual(len(violations({})), 4)
    def test_privileged(self):
        self.assertIn("privileged_mode", violations({"uid": 1000, "privileged": True, "read_only_root": True, "host_network": False}))

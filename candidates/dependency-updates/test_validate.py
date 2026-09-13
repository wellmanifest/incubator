import copy
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("dependency_candidate", ROOT / "validate.py")
module = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(module)
NOW = "2026-09-13T10:10:00Z"


class PlanTests(unittest.TestCase):
    def setUp(self):
        self.plan = module.load(ROOT / "example-plan.json")
        self.registry = module.load(ROOT / "example-adapters.json")

    def result(self, now=NOW):
        return module.validate(self.plan, self.registry, now)

    def rejects(self, code):
        result = self.result()
        self.assertFalse(result["conformant"])
        self.assertIn(code, [f["code"] for f in result["findings"]])
        self.assertFalse(result["executionAuthorized"])

    def test_schema_is_valid(self):
        module.Draft202012Validator.check_schema(module.SCHEMA)

    def test_conformance_never_claims_authority_or_deployment(self):
        result = self.result()
        self.assertTrue(result["conformant"])
        for key in ("executionAuthorized", "evidenceVerified", "adapterDeploymentVerified"):
            self.assertFalse(result[key])

    def test_technology_neutral_opaque_versions(self):
        for ecosystem in ("python", "npm", "cargo", "go", "maven", "oci", "wellmanifest", "future-ecosystem"):
            with self.subTest(ecosystem=ecosystem):
                self.plan["dependency"]["ecosystem"] = ecosystem
                self.registry["adapters"][0]["ecosystems"] = [ecosystem]
                self.plan["candidate"]["version"] = "vendor-release-2026Q3"
                self.assertTrue(self.result()["conformant"])

    def test_unknown_adapter_or_revision_or_ecosystem(self):
        original = copy.deepcopy(self.plan)
        for mutation in ("id", "revision", "ecosystem"):
            self.plan = copy.deepcopy(original)
            if mutation == "id": self.plan["adapter"]["id"] = "urn:example:unregistered"
            elif mutation == "revision": self.plan["adapter"]["revision"]["digest"] = "e" * 64
            else: self.plan["dependency"]["ecosystem"] = "unregistered"
            self.rejects("DEP-ADAPTER-UNSUPPORTED")

    def test_duplicate_adapter_identity(self):
        self.registry["adapters"].append(copy.deepcopy(self.registry["adapters"][0]))
        self.rejects("DEP-ADAPTER-DUPLICATE")

    def test_missing_adapter_operation(self):
        self.registry["adapters"][0]["operations"].remove("verify")
        self.rejects("DEP-SCHEMA")

    def test_moving_pin(self):
        self.plan["candidate"]["pin"] = {"kind": "tag", "digest": "latest"}
        self.rejects("DEP-SCHEMA")

    def test_base_binding_required(self):
        del self.plan["subject"]["baseRevision"]
        self.rejects("DEP-SCHEMA")

    def test_noop(self):
        self.plan["candidate"]["pin"] = self.plan["current"]["pin"]
        self.rejects("DEP-NO-CHANGE")

    def test_downgrade_and_unknown_direction(self):
        for direction in ("downgrade", "unknown"):
            self.plan["assessment"]["direction"] = direction
            self.rejects("DEP-DIRECTION-UNSAFE")

    def test_incompatible_and_unknown(self):
        for compatibility in ("breaking", "unknown"):
            self.plan["assessment"]["compatibility"] = compatibility
            self.rejects("DEP-COMPATIBILITY")

    def test_stable_selection_excludes_prerelease_even_if_allowed(self):
        self.plan["assessment"]["prerelease"] = True
        self.plan["policy"]["allowPrerelease"] = True
        self.plan["policy"]["selection"] = "latest-stable"
        self.rejects("DEP-PRERELEASE")

    def test_no_prerelease_by_default(self):
        self.plan["assessment"]["prerelease"] = True
        self.rejects("DEP-PRERELEASE")

    def test_auto_merge_policy_does_not_authorize(self):
        self.plan["policy"]["mode"] = "verified-auto-merge"
        self.assertTrue(self.result()["conformant"])
        self.assertFalse(self.result()["executionAuthorized"])
        self.plan["policy"]["allowedCompatibility"].append("breaking")
        self.rejects("DEP-AUTO-MERGE-POLICY")

    def test_required_gates_cannot_be_empty(self):
        for field in ("requiredChecks", "requiredPlatforms"):
            original = self.plan["policy"][field]
            self.plan["policy"][field] = []
            self.rejects("DEP-SCHEMA")
            self.plan["policy"][field] = original

    def test_unknown_fields_and_embedded_authority_rejected(self):
        for field in ("grant", "executionAuthorized", "command"):
            self.plan[field] = True
            self.rejects("DEP-SCHEMA")
            del self.plan[field]

    def test_stale_future_and_expired_observations(self):
        original = copy.deepcopy(self.plan["observation"])
        for field, value in (("observedAt", "2026-09-13T09:00:00Z"),
                             ("observedAt", "2026-09-13T10:20:00Z"),
                             ("expiresAt", NOW)):
            self.plan["observation"] = {**original, field: value}
            self.rejects("DEP-OBSERVATION-STALE")

    def test_timestamp_needs_timezone(self):
        for value in ("2026-09-13T10:00:00", "2026-02-30T10:00:00Z", "2026-09-13T10:00:00-00:00"):
            self.plan["observation"]["observedAt"] = value
            self.rejects("DEP-SCHEMA")

    def test_uri_format_does_not_require_optional_extras(self):
        for uri in ("not-a-uri", "https:/missing-host", "urn:contains space"):
            self.plan["dependency"]["source"] = uri
            self.rejects("DEP-SCHEMA")

    def test_invalid_explicit_clock(self):
        result = self.result("2026-09-13T10:00:00")
        self.assertFalse(result["conformant"])
        self.assertIn("DEP-CLOCK", [f["code"] for f in result["findings"]])

    def test_digest_binds_subject_policy_pins_and_registry(self):
        before = self.result()
        self.plan["subject"]["baseRevision"]["digest"] = "e" * 40
        self.assertNotEqual(before["planDigest"], self.result()["planDigest"])
        self.registry["adapters"][0]["ecosystems"].append("new")
        self.assertNotEqual(before["registryDigest"], self.result()["registryDigest"])
        reordered = dict(reversed(list(self.plan.items())))
        self.assertEqual(module.digest(self.plan), module.digest(reordered))

    def test_cli_and_malformed_inputs(self):
        command = [sys.executable, str(ROOT / "validate.py"), str(ROOT / "example-plan.json"),
                   "--adapters", str(ROOT / "example-adapters.json"), "--now", NOW]
        result = subprocess.run(command, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertFalse(json.loads(result.stdout)["executionAuthorized"])
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / "invalid.json"
            for body in ('{"schema":1,"schema":2}', '{"x":NaN}', '{', ' ' * (1024 * 1024 + 1)):
                path.write_text(body)
                result = subprocess.run(command[:2] + [str(path)] + command[3:], capture_output=True, text=True)
                self.assertEqual(result.returncode, 1)
                self.assertEqual(json.loads(result.stdout)["findings"][0]["code"], "DEP-INPUT")


if __name__ == "__main__":
    unittest.main()

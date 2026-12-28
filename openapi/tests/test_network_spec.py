"""Check the outbound rule limits on both accepted network shapes."""
import unittest
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator


class NetworkSpecTests(unittest.TestCase):
    def test_outbound_rule_limits(self):
        spec = yaml.safe_load((Path(__file__).resolve().parents[1] / "box.openapi.yaml").read_text())
        rules = [f"host{i}.example" for i in range(65)]
        for schema, field in [
            ("NetworkSpec", "allow_net"),
            ("BoxOutboundNetwork", "allow_net"),
            ("BoxOutboundNetwork", "deny_net"),
            ("OutboundNetworkSpec", "allow_net"),
            ("OutboundNetworkSpec", "deny_net"),
        ]:
            with self.subTest(schema=schema, field=field):
                validator = Draft202012Validator(
                    {"$ref": f"#/components/schemas/{schema}", "components": spec["components"]}
                )
                validator.validate({"mode": "enabled", field: rules[:64]})
                self.assertFalse(validator.is_valid({"mode": "enabled", field: rules}))

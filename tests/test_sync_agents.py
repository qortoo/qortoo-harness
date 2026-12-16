"""Model selection in generated Codex agent definitions."""

import sys
import unittest
from unittest.mock import patch

from scripts import sync_agents


@unittest.skipIf(sys.version_info < (3, 11), "Parsing TOML requires Python 3.11+")
class CodexModelTests(unittest.TestCase):
    def rendered_role(self, name):
        import tomllib

        outputs = sync_agents.render_agent(name)
        return tomllib.loads(outputs[sync_agents.ROOT / ".codex/agents" / f"{name}.toml"])

    def test_writer_inherits_model_with_high_effort(self):
        writer = self.rendered_role("technical-writer")
        self.assertNotIn("model", writer)
        self.assertEqual(writer["model_reasoning_effort"], "high")

    def test_benchmark_uses_registry_model(self):
        expected = sync_agents.AGENT_REGISTRY["bench-agent"]["codex_model"]
        self.assertEqual(self.rendered_role("bench-agent")["model"], expected)

    def test_role_model_overrides_registry(self):
        source = "---\ncodex_model: custom-model\n---\nRole instructions"
        with patch.object(sync_agents.Path, "read_text", return_value=source):
            self.assertEqual(self.rendered_role("bench-agent")["model"], "custom-model")

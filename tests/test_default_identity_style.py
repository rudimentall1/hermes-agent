"""The default persona templates share the same positive style guidance."""

from agent.prompt_builder import DEFAULT_AGENT_IDENTITY
from hermes_cli.default_soul import DEFAULT_SOUL_MD


def test_default_identity_templates_match():
    assert DEFAULT_SOUL_MD == DEFAULT_AGENT_IDENTITY


def test_default_identity_encourages_concise_clear_reporting():
    for phrase in (
        "concise, clear, direct language",
        "simple questions receive brief answers",
        "compact report",
        "outcome, key actions, verification",
        "Expand when the user asks for depth",
    ):
        assert phrase in DEFAULT_AGENT_IDENTITY

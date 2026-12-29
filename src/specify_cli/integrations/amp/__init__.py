"""Amp CLI integration."""

from typing import Any, ClassVar

from ..base import MarkdownIntegration


class AmpIntegration(MarkdownIntegration):
    key = "amp"
    config: ClassVar[dict[str, Any]] = {
        "name": "Amp",
        "folder": ".agents/",
        "commands_subdir": "commands",
        "install_url": "https://ampcode.com/manual#install",
        "requires_cli": True,
    }
    registrar_config: ClassVar[dict[str, Any]] = {
        "dir": ".agents/commands",
        "format": "markdown",
        "args": "$ARGUMENTS",
        "extension": ".md",
    }

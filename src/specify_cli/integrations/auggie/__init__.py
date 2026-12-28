"""Auggie CLI integration."""

from typing import Any, ClassVar

from ..base import MarkdownIntegration


class AuggieIntegration(MarkdownIntegration):
    key = "auggie"
    config: ClassVar[dict[str, Any]] = {
        "name": "Auggie CLI",
        "folder": ".augment/",
        "commands_subdir": "commands",
        "install_url": "https://docs.augmentcode.com/cli/setup-auggie/install-auggie-cli",
        "requires_cli": True,
    }
    registrar_config: ClassVar[dict[str, Any]] = {
        "dir": ".augment/commands",
        "format": "markdown",
        "args": "$ARGUMENTS",
        "extension": ".md",
    }
    multi_install_safe = True

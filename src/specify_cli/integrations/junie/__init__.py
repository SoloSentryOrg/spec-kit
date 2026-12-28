"""Junie integration (JetBrains)."""

from typing import Any, ClassVar

from ..base import MarkdownIntegration


class JunieIntegration(MarkdownIntegration):
    key = "junie"
    config: ClassVar[dict[str, Any]] = {
        "name": "Junie",
        "folder": ".junie/",
        "commands_subdir": "commands",
        "install_url": "https://junie.jetbrains.com/",
        "requires_cli": True,
    }
    registrar_config: ClassVar[dict[str, Any]] = {
        "dir": ".junie/commands",
        "format": "markdown",
        "args": "$ARGUMENTS",
        "extension": ".md",
    }
    multi_install_safe = True

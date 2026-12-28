"""IBM Bob integration."""

from typing import Any, ClassVar

from ..base import MarkdownIntegration


class BobIntegration(MarkdownIntegration):
    key = "bob"
    config: ClassVar[dict[str, Any]] = {
        "name": "IBM Bob",
        "folder": ".bob/",
        "commands_subdir": "commands",
        "install_url": None,
        "requires_cli": False,
    }
    registrar_config: ClassVar[dict[str, Any]] = {
        "dir": ".bob/commands",
        "format": "markdown",
        "args": "$ARGUMENTS",
        "extension": ".md",
    }

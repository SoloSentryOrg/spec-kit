"""Qoder CLI integration."""

from typing import Any, ClassVar

from ..base import MarkdownIntegration


class QodercliIntegration(MarkdownIntegration):
    key = "qodercli"
    config: ClassVar[dict[str, Any]] = {
        "name": "Qoder CLI",
        "folder": ".qoder/",
        "commands_subdir": "commands",
        "install_url": "https://qoder.com/cli",
        "requires_cli": True,
    }
    registrar_config: ClassVar[dict[str, Any]] = {
        "dir": ".qoder/commands",
        "format": "markdown",
        "args": "$ARGUMENTS",
        "extension": ".md",
    }
    multi_install_safe = True

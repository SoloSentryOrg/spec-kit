"""CodeBuddy CLI integration."""

from typing import Any, ClassVar

from ..base import MarkdownIntegration


class CodebuddyIntegration(MarkdownIntegration):
    key = "codebuddy"
    config: ClassVar[dict[str, Any]] = {
        "name": "CodeBuddy",
        "folder": ".codebuddy/",
        "commands_subdir": "commands",
        "install_url": "https://www.codebuddy.cn/docs/cli/installation",
        "requires_cli": True,
    }
    registrar_config: ClassVar[dict[str, Any]] = {
        "dir": ".codebuddy/commands",
        "format": "markdown",
        "args": "$ARGUMENTS",
        "extension": ".md",
    }
    multi_install_safe = True

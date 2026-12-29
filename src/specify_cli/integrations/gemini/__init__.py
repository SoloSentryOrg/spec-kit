"""Gemini CLI integration."""

from typing import Any, ClassVar

from ..base import TomlIntegration


class GeminiIntegration(TomlIntegration):
    key = "gemini"
    config: ClassVar[dict[str, Any]] = {
        "name": "Gemini CLI",
        "folder": ".gemini/",
        "commands_subdir": "commands",
        "install_url": "https://github.com/google-gemini/gemini-cli",
        "requires_cli": True,
    }
    registrar_config: ClassVar[dict[str, Any]] = {
        "dir": ".gemini/commands",
        "format": "toml",
        "args": "{{args}}",
        "extension": ".toml",
    }
    multi_install_safe = True

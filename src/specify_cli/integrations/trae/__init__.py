"""Trae IDE integration. — skills-based agent.

Trae IDE uses ``.trae/skills/speckit-<name>/SKILL.md`` layout.
In the Specify CLI Trae integration, explicit command support was deprecated
since v0.5.1; ``--skills`` defaults to ``True``.
"""

from __future__ import annotations

from typing import Any, ClassVar

from ..base import IntegrationOption, SkillsIntegration


class TraeIntegration(SkillsIntegration):
    """Integration for Trae IDE."""

    key = "trae"
    config: ClassVar[dict[str, Any]] = {
        "name": "Trae",
        "folder": ".trae/",
        "commands_subdir": "skills",
        "install_url": None,
        "requires_cli": False,
    }
    registrar_config: ClassVar[dict[str, Any]] = {
        "dir": ".trae/skills",
        "format": "markdown",
        "args": "$ARGUMENTS",
        "extension": "/SKILL.md",
    }
    multi_install_safe = True

    @classmethod
    def options(cls) -> list[IntegrationOption]:
        return [
            IntegrationOption(
                "--skills",
                is_flag=True,
                default=True,
                help="Install as agent skills (default for trae since v0.5.1)",
            ),
        ]

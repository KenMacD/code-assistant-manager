"""OpenCode skill handler."""

from pathlib import Path

from .base import BaseSkillHandler


class OpenCodeSkillHandler(BaseSkillHandler):
    """Skill handler for OpenCode.ai CLI."""

    @property
    def app_name(self) -> str:
        return "opencode"

    @property
    def _default_skills_dir(self) -> Path:
        return Path.home() / ".config" / "opencode" / "skills"

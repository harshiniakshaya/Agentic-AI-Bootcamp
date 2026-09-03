from pathlib import Path
from typing import Dict, Any
from deepagents.backends.utils import create_file_data
from config import SKILL_NAMES

def load_virtual_skills_backend_files(base_dir: Path = None) -> Dict[str, Any]:
    """
    Scans skill directories on disk and formats them into in-memory file data
    structures for seeding StateBackend.
    """
    if base_dir is None:
        base_dir = Path(__file__).parent.parent / "skills"
        if not base_dir.exists():
            base_dir = Path(__file__).parent.parent.parent / "skills"

    skills_files = {}
    if not base_dir.exists():
        return skills_files

    for skill_name in SKILL_NAMES:
        skill_dir = base_dir / skill_name
        if not skill_dir.exists():
            continue

        # SKILL.md
        skill_md = skill_dir / "SKILL.md"
        if skill_md.exists():
            virtual_path = f"/skills/{skill_name}/SKILL.md"
            skills_files[virtual_path] = create_file_data(skill_md.read_text(encoding="utf-8"))

        # instruction.md
        inst_md = skill_dir / "instruction.md"
        if inst_md.exists():
            virtual_path = f"/skills/{skill_name}/instruction.md"
            skills_files[virtual_path] = create_file_data(inst_md.read_text(encoding="utf-8"))

        # examples/examples.md
        ex_md = skill_dir / "examples" / "examples.md"
        if ex_md.exists():
            virtual_path = f"/skills/{skill_name}/examples/examples.md"
            skills_files[virtual_path] = create_file_data(ex_md.read_text(encoding="utf-8"))

    return skills_files

def get_skill_overview(skill_name: str, base_dir: Path = None) -> Dict[str, str]:
    """
    Reads local skill files on disk and returns their text content for UI display.
    """
    if base_dir is None:
        base_dir = Path(__file__).parent.parent / "skills"
        if not base_dir.exists():
            base_dir = Path(__file__).parent.parent.parent / "skills"

    skill_dir = base_dir / skill_name
    result = {"SKILL.md": "", "instruction.md": "", "examples.md": ""}

    if (skill_dir / "SKILL.md").exists():
        result["SKILL.md"] = (skill_dir / "SKILL.md").read_text(encoding="utf-8")
    if (skill_dir / "instruction.md").exists():
        result["instruction.md"] = (skill_dir / "instruction.md").read_text(encoding="utf-8")
    if (skill_dir / "examples" / "examples.md").exists():
        result["examples.md"] = (skill_dir / "examples" / "examples.md").read_text(encoding="utf-8")

    return result

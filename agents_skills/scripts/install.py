"""Install only the reviewed skill files and append one protected instruction block."""

import argparse
import os
from pathlib import Path
import stat
import sys
import tempfile

SOURCE = Path(__file__).resolve().parent.parent
SKILLS = {
    "architect-preflight": "plan-template.md",
    "artisan-craftsman": "craftsmanship-checklist.md",
}
BEGIN = "<!-- BEGIN engineering-skills -->"
END = "<!-- END engineering-skills -->"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--agent", choices=["claude", "codex"], default="claude")
    parser.add_argument("--project", type=Path, help="Existing project root instead of user scope")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    config, skills = destinations(args.agent, args.project)
    original, updated = plan_config(config)
    additions = plan_skills(skills)
    if original == updated and not additions:
        print("Already installed. No changes.")
        return
    for path in additions:
        print("Install", path)
    if original != updated:
        print("Update" if original is not None else "Create", config)
    if args.dry_run:
        return

    # Back up private instructions outside the project before any change.
    if original is not None and original != updated:
        backup_root = Path.home() / ".engineering-skills-backups"
        check_path(backup_root)
        if args.project and backup_root.resolve().is_relative_to(args.project.resolve()):
            raise ValueError("Backup would be inside the project. Merge manually.")
        backup_root.mkdir(mode=0o700, exist_ok=True)
        with tempfile.NamedTemporaryFile(dir=backup_root, prefix=config.name + ".",
                                         suffix=".bak", delete=False) as backup:
            backup.write(original)
            print("Backup", backup.name)

    # Write the rules last. On interruption, an identical partial install can resume.
    for path, content in additions.items():
        write_file(path, content, None)
    if original != updated:
        write_file(config, updated, original)
    print("Installed. Verify in a new session.")


def check_path(path):
    for part in (path, *path.parents):
        try:
            info = part.lstat()
        except FileNotFoundError:
            continue
        reparse_point = getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT
        if stat.S_ISLNK(info.st_mode) or reparse_point:
            raise ValueError(f"Link or junction detected. Review manually: {part}")
        if not (stat.S_ISREG(info.st_mode) or stat.S_ISDIR(info.st_mode)):
            raise ValueError(f"Unexpected file type: {part}")


def destinations(agent, project):
    home = Path.home()
    if project:
        project = project.expanduser().absolute()
        check_path(project)
        if not project.is_dir():
            raise ValueError("Choose an existing project directory.")
    if agent == "claude":
        root = project / ".claude" if project else Path(os.environ.get("CLAUDE_CONFIG_DIR") or home / ".claude")
        config = (project or root) / "CLAUDE.md"
        if project and os.path.lexists(root / "CLAUDE.md"):
            raise ValueError("Existing .claude/CLAUDE.md. Merge manually to avoid duplicate guidance.")
        skills = root / "skills"
    else:
        root = project or Path(os.environ.get("CODEX_HOME") or home / ".codex")
        config = root / "AGENTS.md"
        if os.path.lexists(root / "AGENTS.override.md"):
            raise ValueError("AGENTS.override.md exists. Review the effective instructions first.")
        skills = (project or home) / ".agents" / "skills"
        if not project and any(os.path.lexists(root / "skills" / name) for name in SKILLS):
            raise ValueError("Existing skill in Codex home. Avoid duplicate installations.")
    if not config.is_absolute() or not skills.is_absolute():
        raise ValueError("Configuration paths must be absolute.")
    check_path(config)
    check_path(skills)
    return config, skills


def plan_config(path):
    template = SOURCE / "templates" / path.name
    check_path(template)
    rules = template.read_text(encoding="utf-8").strip()
    block = BEGIN + "\n" + rules + "\n" + END
    original = path.read_bytes() if path.exists() else None
    text = (original or b"").decode("utf-8-sig")
    if "\x00" in text:
        raise ValueError(f"Expected UTF-8 text: {path}")
    normalized = text.replace("\r\n", "\n")
    if BEGIN in text or END in text:
        if text.count(BEGIN) == text.count(END) == 1 and block in normalized:
            return original, original
        raise ValueError(f"Different or incomplete managed block. Merge manually: {path}")
    if rules in normalized:
        return original, original
    newline = "\r\n" if "\r\n" in text else "\n"
    suffix = ("\n\n" if text else "") + block + "\n"
    return original, (original or b"") + suffix.replace("\n", newline).encode("utf-8")


def plan_skills(root):
    additions = {}
    for name, reference in SKILLS.items():
        directory = root / name
        check_path(directory)
        expected = {Path("SKILL.md"), Path("references") / reference}
        if directory.exists():
            if not directory.is_dir():
                raise ValueError(f"Expected a directory: {directory}")
            for parent in (directory, directory / "references"):
                check_path(parent)
                if parent.exists():
                    for child in parent.iterdir():
                        if child.relative_to(directory) not in expected | {Path("references")}:
                            raise ValueError(f"Unmanaged skill content. Review manually: {child}")
        for relative in (Path("references") / reference, Path("SKILL.md")):
            origin = SOURCE / name / relative
            target = directory / relative
            check_path(origin)
            check_path(target)
            content = origin.read_bytes()
            if not target.exists():
                additions[target] = content
            elif target.read_bytes() != content:
                raise ValueError(f"Different skill already exists. Merge manually: {target}")
    return additions


def write_file(path, data, expected):
    path.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    check_path(path)
    temp = tempfile.NamedTemporaryFile(dir=path.parent, delete=False)
    staged = Path(temp.name)
    try:
        with temp:
            temp.write(data)
        if expected is None:
            # Exclusive creation prevents replacing a file created after preflight.
            os.link(staged, path)
        else:
            if path.read_bytes() != expected:
                raise ValueError(f"Configuration changed. Retry after review: {path}")
            os.replace(staged, path)
    finally:
        staged.unlink(missing_ok=True)


if __name__ == "__main__":
    if sys.version_info < (3, 10):
        sys.exit("Python 3.10+ required.")
    try:
        main()
    except (OSError, ValueError) as error:
        sys.exit(f"Stopped: {error}")

"""Install the skills in this repository for Codex."""
import argparse
import os
import shutil
from pathlib import Path


def install_skill(source, target, update):
    if target.is_symlink():
        raise SystemExit(f"Destination is a symlink: {target}")
    if target.exists():
        source_files = sorted(p.relative_to(source) for p in source.rglob("*") if p.is_file())
        target_files = sorted(p.relative_to(target) for p in target.rglob("*") if p.is_file())
        if source_files == target_files and all(
            (source / path).read_bytes() == (target / path).read_bytes()
            for path in source_files
        ):
            print(f"Already installed: {target}")
            return
        if not update:
            raise SystemExit(f"Existing skill differs: {target}. Use --update to replace its files.")
    shutil.copytree(source, target, dirs_exist_ok=update)
    print(f"Installed: {target}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", type=Path, help="Install into this project's .agents/skills")
    parser.add_argument("--update", action="store_true", help="Allow replacing existing skill files")
    args = parser.parse_args()
    source_root = Path(__file__).resolve().parent / "skills"
    user_root = Path.home() / ".agents" / "skills"
    legacy_root = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex") / "skills"

    for source in sorted(source_root.iterdir()):
        if not (source / "SKILL.md").is_file():
            continue
        if args.project is not None:
            target = args.project.resolve() / ".agents" / "skills" / source.name
        elif (legacy_root / source.name).exists() and not (user_root / source.name).exists():
            target = legacy_root / source.name
        else:
            target = user_root / source.name
        target.parent.mkdir(parents=True, exist_ok=True)
        install_skill(source, target, args.update)


if __name__ == "__main__":
    main()

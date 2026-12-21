"""Install portable Agent Skills for Codex, Claude, or another agent."""
import argparse
import os
import shutil
from pathlib import Path


def install_skill(source, target, update):
    if target.is_symlink():
        raise SystemExit(f"Destination is a symlink: {target}")

    if target.exists():
        source_files = sorted(
            path.relative_to(source) for path in source.rglob("*") if path.is_file()
        )
        target_files = sorted(
            path.relative_to(target) for path in target.rglob("*") if path.is_file()
        )
        if source_files == target_files and all(
            (source / path).read_bytes() == (target / path).read_bytes()
            for path in source_files
        ):
            print(f"Already installed: {target}")
            return

        if not update:
            raise SystemExit(
                f"Existing skill differs: {target}. Use --update to replace its files."
            )

    if update and target.exists():
        shutil.rmtree(target)

    shutil.copytree(source, target)
    print(f"Installed: {target}")


def project_roots(project, agents):
    root = project.expanduser().resolve()
    roots = []
    for agent in agents:
        folder = ".agents" if agent == "codex" else ".claude"
        roots.append(root / folder / "skills")
    return roots


def user_roots(agents):
    home = Path.home()
    roots = []
    for agent in agents:
        folder = ".agents" if agent == "codex" else ".claude"
        roots.append(home / folder / "skills")
    return roots


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--agent",
        choices=("codex", "claude", "all"),
        default="all",
        help="Agent to install for (default: Codex and Claude).",
    )
    parser.add_argument(
        "--project",
        type=Path,
        help="Install in this project using each agent's standard project directory.",
    )
    parser.add_argument(
        "--destination",
        type=Path,
        help="Install in a custom skills directory for another agent.",
    )
    parser.add_argument(
        "--update",
        action="store_true",
        help="Replace existing skill directories with the repository versions.",
    )
    args = parser.parse_args()

    if args.project is not None and args.destination is not None:
        parser.error("--project and --destination cannot be used together")

    source_root = Path(__file__).resolve().parent / "skills"
    agents = ("codex", "claude") if args.agent == "all" else (args.agent,)

    if args.destination is not None:
        roots = [args.destination.expanduser()]
    elif args.project is not None:
        roots = project_roots(args.project, agents)
    else:
        roots = user_roots(agents)

    sources = sorted(
        source for source in source_root.iterdir()
        if source.is_dir() and (source / "SKILL.md").is_file()
    )

    legacy_root = Path(
        os.environ.get("CODEX_HOME") or Path.home() / ".codex"
    ) / "skills"
    codex_user_root = user_roots(("codex",))[0]

    for root in roots:
        root.mkdir(parents=True, exist_ok=True)
        for source in sources:
            target = root / source.name

            if (
                args.destination is None
                and args.project is None
                and "codex" in agents
                and root == codex_user_root
            ):
                legacy_target = legacy_root / source.name
                if legacy_target.exists() and not target.exists():
                    target = legacy_target
                    target.parent.mkdir(parents=True, exist_ok=True)

            install_skill(source, target, args.update)


if __name__ == "__main__":
    main()

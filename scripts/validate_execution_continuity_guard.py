from pathlib import Path


REQUIRED_FILES = [
    "skills/execution-continuity-guard/SKILL.md",
    "skills/execution-continuity-guard/references/trigger-checklist.md",
    "skills/execution-continuity-guard/references/recovery-patterns.md",
]

REPO_ROOT = Path(__file__).resolve().parent.parent


def missing_files() -> list[str]:
    return [path for path in REQUIRED_FILES if not (REPO_ROOT / path).is_file()]


def main() -> None:
    missing = missing_files()
    if missing:
        raise SystemExit("Missing required files:\n" + "\n".join(missing))

    print("execution continuity guard files verified")


if __name__ == "__main__":
    main()

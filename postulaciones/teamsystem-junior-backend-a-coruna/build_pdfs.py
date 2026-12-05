from pathlib import Path
import subprocess
import sys


def main() -> int:
    kit_dir = Path(__file__).resolve().parent
    repo_root = kit_dir.parent.parent
    renderer = repo_root / ".agents" / "skills" / "empleo-kit-ats" / "scripts" / "render_ats_kit.py"
    cmd = [sys.executable, str(renderer), str(kit_dir)]
    if "--verify-only" in sys.argv[1:]:
        cmd.append("--verify-only")
    return subprocess.call(cmd)


if __name__ == "__main__":
    raise SystemExit(main())

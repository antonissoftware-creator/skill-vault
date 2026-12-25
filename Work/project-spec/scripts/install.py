"""Install project-scoped prompt hooks without merging existing settings."""
import argparse
import json
from pathlib import Path
import shlex
import subprocess
import sys

parser = argparse.ArgumentParser()
parser.add_argument("root", type=Path)
parser.add_argument("--node", type=Path)
parser.add_argument("--homelab-db", action="store_true")
args = parser.parse_args()
root = args.root.resolve(strict=True)
if not root.is_dir() or root in (Path.home(), Path("/")):
    sys.exit("Choose a project directory")
cmd = [sys.executable, "-I", str(Path(__file__).resolve().with_name("refresh.py")), str(root)]
if args.node:
    cmd.extend(["--node", str(args.node.absolute())])
if args.homelab_db:
    cmd.append("--homelab-db")
subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL)
hook = {"type":"command","command":shlex.join(cmd + ["--hook"]),"timeout":10}
config = {"hooks":{"UserPromptSubmit":[{"hooks":[hook]}]}}
for name in (".codex/hooks.json", ".claude/settings.local.json"):
    path = root / name
    if path.parent.is_symlink() or path.is_symlink() or path.exists():
        print("Preserved", name, "Merge manually", json.dumps(config))
        continue
    path.parent.mkdir(exist_ok=True)
    with path.open("x") as f:
        json.dump(config, f, indent=2)
        f.write("\n")
    print("Created", name)

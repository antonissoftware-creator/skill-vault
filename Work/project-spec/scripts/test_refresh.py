"""Run without network, credentials or application services."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile

here = Path(__file__).resolve().parent
with tempfile.TemporaryDirectory(prefix="skill test ") as temp:
    root = Path(temp).resolve()
    spec = root / ".spec"
    subprocess.run([sys.executable, "-I", here/"install.py", root], check=True)
    assert "unknown" in spec.read_text()
    (root/"package.json").write_text('{"engines":{"node":"18"},"dependencies":{"react":"^18.3.1","pg":"https://SECRET"}}')
    (root/".nvmrc").write_text("20")
    (root/".env").write_text("PASSWORD=SECRET")
    for config, version in [(".codex/hooks.json","5.7"),(".claude/settings.local.json","8.0")]:
        (root/"compose.yaml").write_text("services:\n  db:\n    image: mysql:" + version)
        command = json.loads((root/config).read_text())["hooks"]["UserPromptSubmit"][0]["hooks"][0]["command"]
        def run(cwd):
            return subprocess.run(command, shell=True, text=True, capture_output=True, input=json.dumps({"cwd":str(cwd)}))
        result = run(root)
        context = json.loads(result.stdout)["hookSpecificOutput"]["additionalContext"]
        assert "MySQL " + version in context and "conflicting" in context and "SECRET" not in context
        assert "react ^18.3.1" in spec.read_text()
        assert "Database server and version unknown" in context
        stamp = spec.stat().st_mtime_ns
        assert run(root).returncode == 0 and spec.stat().st_mtime_ns == stamp
        assert not run(root.parent).stdout
    spec.write_text("custom")
    assert run(root).returncode and spec.read_text() == "custom"
    spec.unlink()
    spec.symlink_to(root/".env")
    assert run(root).returncode and (root/".env").read_text() == "PASSWORD=SECRET"
    excluded = root / "BWMS-fixture"
    excluded.mkdir()
    assert subprocess.run([sys.executable, "-I", here/"install.py", excluded], capture_output=True).returncode
    assert not list(excluded.iterdir())
    print("Fixture checks passed")

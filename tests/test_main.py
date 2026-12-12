"""El puntero --demo indica make demo y sale en cero."""

import subprocess
import sys


def test_demo_pointer():
    proc = subprocess.run(
        [sys.executable, "-m", "prove_mcp", "--demo"], capture_output=True, text=True
    )
    assert proc.returncode == 0
    assert "make demo" in proc.stdout

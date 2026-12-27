"""Runs the three scripts in order and checks the JSON that comes out."""
import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_round_trip(tmp_path):
    shutil.copy(ROOT / "examples" / "form.json", tmp_path)
    for script in ("json_to_excel.py", "auto_translate.py", "excel_to_json.py"):
        subprocess.run([sys.executable, str(ROOT / script)], cwd=tmp_path, check=True)

    result = json.loads((tmp_path / "output_json_malay" / "form.json").read_text(encoding="utf-8"))
    assert result == {
        "button": {"save": "Simpan", "cancel": "Batal"},
        "form": {"label": {"email": "E-mel", "password": "Kata Laluan"}},
        "note": "Not in the dictionary",  # falls back to English
    }

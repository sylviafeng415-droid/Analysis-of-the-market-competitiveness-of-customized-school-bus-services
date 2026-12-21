"""Run all analyses outside the published folders."""
from pathlib import Path
import os, shutil, sys, subprocess
base = Path(__file__).resolve().parent
out = base.parent / "reproduced"
out.mkdir(exist_ok=True)
for name in ["送学时间与费用","小区内外设站","票价与费用分摊","检验","整合"]:
    script = Path(shutil.copy(base / (name + ".py"), out))
    python = os.getenv("DOCX_PYTHON", sys.executable) if name == "整合" else sys.executable
    subprocess.run([python, str(script)], check=True, cwd=out, env=dict(os.environ, MPLBACKEND="Agg"))
for suffix, folder in [("csv","data"), ("png","figures"), ("pdf","figures")]:
    files = {f.name for f in (base.parent/folder).glob("*."+suffix)}
    assert files == {f.name for f in out.glob("*."+suffix)}, suffix
for path in (base.parent/"data").glob("*.csv"):
    assert path.read_text(encoding="utf-8-sig") == (out/path.name).read_text(encoding="utf-8-sig"), path.name
print("CSV and figure inventory verified. Output:",out)

import json
import subprocess
import sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]

def test_sample_cli():
    p=subprocess.run([sys.executable,str(ROOT/'main.py'),str(ROOT/'example.json')],capture_output=True,text=True)
    assert p.returncode==0
    assert isinstance(json.loads(p.stdout),dict)

def test_missing_input_is_nonzero():
    p=subprocess.run([sys.executable,str(ROOT/'main.py'),str(ROOT/'missing-file.json')],capture_output=True,text=True)
    assert p.returncode==2 and 'Input error:' in p.stderr

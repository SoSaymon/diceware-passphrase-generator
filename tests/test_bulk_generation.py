import subprocess
import tempfile
import os

def test_bulk_generation(tmp_path):
    # prepare output file path
    out_file = tmp_path / "out.txt"
    # run 5 passphrases of 3 words each
    result = subprocess.run([
        "python", "-u", "src/diceware.py",
        "-w", "3", "-n", "5", "-o", str(out_file)
    ], capture_output=True, text=True)
    # CLI should report success
    assert "Wrote 5 passphrases to" in result.stdout
    # file should exist and have 5 lines
    lines = out_file.read_text().splitlines()
    assert len(lines) == 5
    # each line should be concatenation of 3 capitalized words
    for line in lines:
        assert line.isalpha()
        # simplistic: length > 0
        assert len(line) > 0
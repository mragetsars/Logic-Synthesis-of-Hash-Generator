"""Run the supplied benches and compare the top module with the course vectors."""
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "Source"
TOP = "tb_HG_top_module"


def run(work, *cmd):
    result = subprocess.run(cmd, cwd=work, stdout=subprocess.PIPE,
                            stderr=subprocess.STDOUT, text=True, timeout=60)
    if result.returncode or re.search(r"(?im)^(?:ERROR|FATAL|Timeout):", result.stdout):
        raise SystemExit(f"{cmd[0]} failed\n{result.stdout}")
    return result.stdout


def vectors(filename):
    rows = (ROOT / "Description" / filename).read_text().lower().splitlines()
    if len(rows) != 64 or not all(re.fullmatch(r"[0-9a-f]{8}", row) for row in rows):
        raise SystemExit(f"Expected 64 hexadecimal words in {filename}")
    return rows


def main():
    inputs = vectors("testcase.txt")
    expected = vectors("out_hw.txt")
    with tempfile.TemporaryDirectory() as folder:
        work = Path(folder)
        shutil.copyfile(ROOT / "Project" / "k.mem", work / "k.mem")
        sources = sorted(SOURCE.glob("*.v"))
        for bench in sorted(SOURCE.glob("tb_*.v")):
            name = re.search(r"^\s*module\s+(\w+)", bench.read_text(), re.M)[1]
            if name == TOP:
                continue
            run(work, "iverilog", "-g2012", "-s", name, "-o", "sim", *sources)
            run(work, "vvp", "-n", "sim")
            print(f"Ran {name}")
        # Use a fresh simulation for each input, preserving the original reset sequence.
        run(work, "iverilog", "-g2012", "-s", TOP, "-o", "top", *sources)
        for row, (word, reference) in enumerate(zip(inputs, expected), 1):
            log = run(work, "vvp", "-n", "top", f"+VECTOR={word}")
            result = re.search(r"^out_put = ([0-9a-fA-F]+)$", log, re.M)
            if not result or int(result[1], 16) != int(reference, 16):
                raise SystemExit(f"Row {row}, input {word}, expected {reference}\n{log}")
        print(f"PASS {TOP}  {len(inputs)}/{len(expected)} reference outputs")


if __name__ == "__main__":
    main()

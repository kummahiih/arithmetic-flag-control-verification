"""Verify the as-distributed v2 archive with Python's standard library."""
from pathlib import Path
import hashlib
import json
import re
import subprocess
import sys

root = Path(__file__).resolve().parent


def check(ok, message):
    if not ok:
        raise SystemExit(message)


def read(name):
    return (root / name).read_text(encoding="utf-8")


for line in read("SHA256SUMS").splitlines():
    digest, filename = line.split("  ", 1)
    check(Path(filename).name == filename, "Unexpected file path")
    check(hashlib.sha256((root / filename).read_bytes()).hexdigest() == digest,
          "Checksum mismatch for " + filename)
print("File checksums passed", flush=True)

tex = read("arithmetic-flag-control-v2.tex")
keys = re.findall(r"@\w+\{(\w+),", read("references-v2.bib"))
cites = re.findall(r"\\cite(?:\[[^\]]*\])?\{([^}]+)\}", tex)
used = {key.strip() for group in cites for key in group.split(",")}
check(len(keys) == len(set(keys)) == 11 and used == set(keys), "Citation mismatch")
check(r"\bibitem" not in tex and tex.count(r"\bibliography{references-v2}") == 1,
      "Unexpected bibliography")
print("11 unique keys, all cited, one bibliography", flush=True)

scripts = ["verify_arithmetic_flag_control.py", "verify_review_regressions.py",
           "verify_cubic_v2.py"]
checks = json.loads(read("certxiv.json"))["checks"]
check([entry["run"] for entry in checks] == scripts, "Check list mismatch")
out = []
for script in scripts:
    result = subprocess.run([sys.executable, "-X", "utf8", "-B", script],
                            cwd=root, check=True, stdout=subprocess.PIPE,
                            encoding="utf-8")
    out.append(result.stdout)
    print(result.stdout, end="", flush=True)
check("".join(out) == read("verification-output.txt"), "Unexpected verifier output")
print("All three outputs match")

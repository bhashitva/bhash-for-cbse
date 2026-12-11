"""Rebuild in an isolated folder and verify all examples before copying results."""
import argparse, hashlib, shutil, subprocess, sys, tempfile, zipfile
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("jar", type=Path)
parser.add_argument("--write", action="store_true", help="replace generated files after a successful build")
args = parser.parse_args()
if hashlib.sha256(args.jar.read_bytes()).hexdigest() != "b4e7a77b197131dfe12bd309d5315e535ba196d05f21a6dd383d4d55ceda5790":
    sys.exit("Expected the Bhash 0.33.0 compiler JAR")
root = Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as folder:
    work = Path(folder)
    shutil.copytree(root / "source", work, dirs_exist_ok=True)
    shutil.copy(root / "library.sql", work)
    shutil.copy(args.jar, work / "compiler.jar")
    for name in ("examples","results","downloads"):
        (work / name).mkdir()
    def run(*cmd):
        subprocess.run([sys.executable, *cmd], cwd=work, check=True)
    run("run.py")
    for grade in ("11","12"):
        for draft in ("0","1"):
            run("build.py",grade,draft)
    run("pack.py")
    files = {p:root/d/p.name for d in ("results","examples","downloads") for p in (work/d).glob("*")}
    for pattern, dest in (("NCERT-Proposal.*","proposal"),("Hindi-Bhash-*","books"),("Parallel-*","editorial"),("Review-*","editorial"),("page-audit.csv","editorial"),("examples.csv","."),("labs.json","source")):
        for p in work.glob(pattern):
            files[p]=root/dest/p.name
    for folder in ("examples","results"):
        generated = list((work/folder).glob("*"))
        if len(generated)!=58:
            sys.exit("Expected 58 files in "+folder)
        if not args.write:
            for p in generated:
                if p.read_text()!=files[p].read_text():
                    sys.exit("Mismatch in "+p.name)
    if args.write:
        for p,target in files.items():
            shutil.copyfile(p,target)
    print("58 examples, SQL checks and both packages completed.")


# Demo usage (optional): python demo.py
import os, json, subprocess, sys, pathlib

out = pathlib.Path("data")
out.mkdir(exist_ok=True)
subprocess.run([sys.executable, "-m", "promptsec_toolkit.collector", "--out", "data/demo.jsonl", "--n", "100"])
print("Done. See data/demo.jsonl")

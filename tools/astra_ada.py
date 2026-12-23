#!/usr/bin/env python3
"""Give Astra 6.3 Advanced Data Analysis (code_interpreter) and fetch what it makes.
usage: astra_ada.py "instructions" [files...] [--out DIR] [--mem 1g|4g|16g|64g]
The API key is added by the environment's network proxy, or read from OPENAI_API_KEY."""
import argparse, json, os, pathlib, subprocess, sys

API = "https://api.openai.com/v1"

def curl(*args):
    auth = ["-H", "Authorization: Bearer " + os.environ["OPENAI_API_KEY"]] if os.environ.get("OPENAI_API_KEY") else []
    return subprocess.run(["curl", "-sS", "--max-time", "900", *auth, *args], capture_output=True, check=True).stdout

p = argparse.ArgumentParser()
p.add_argument("prompt"); p.add_argument("files", nargs="*")
p.add_argument("--out", default="astra-out"); p.add_argument("--mem", default="1g", choices=["1g", "4g", "16g", "64g"])
a = p.parse_args()
out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True)

ids = []
for f in a.files:
    r = json.loads(curl(API + "/files", "-F", "purpose=user_data", "-F", "file=@" + f))
    if "id" not in r: sys.exit("upload failed: " + json.dumps(r))
    ids.append(r["id"])

req = {"model": "gpt-6.3-astra", "input": a.prompt,
       "tools": [{"type": "code_interpreter", "container": {"type": "auto", "memory_limit": a.mem, "file_ids": ids}}]}
(out / "request.json").write_text(json.dumps(req))
res = json.loads(curl(API + "/responses", "-H", "Content-Type: application/json", "-d", "@" + str(out / "request.json")))
(out / "response.json").write_text(json.dumps(res, indent=1))
if res.get("error"): sys.exit("Astra error: " + json.dumps(res["error"]))

for item in res.get("output", []):
    for c in item.get("content") or []:
        if c.get("type") != "output_text": continue
        print(c["text"])
        for n in c.get("annotations", []):
            if n.get("type") == "container_file_citation":
                name = pathlib.Path(n["filename"]).name
                (out / name).write_bytes(curl(f"{API}/containers/{n['container_id']}/files/{n['file_id']}/content"))
                print("saved", out / name)

u = res.get("usage", {})
cached = (u.get("input_tokens_details") or {}).get("cached_tokens", 0)
tokens = ((u.get("input_tokens", 0) - cached) * 8 + cached * 0.4 + u.get("output_tokens", 0) * 40) / 1e6
box = {"1g": .03, "4g": .12, "16g": .48, "64g": 1.92}[a.mem]
print(f"status: {res.get('status')} | tokens ${tokens:.3f} + container up to ${box:.2f}")

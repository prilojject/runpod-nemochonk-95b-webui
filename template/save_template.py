import json, os, sys, urllib.request
readme = open(os.path.join(os.path.dirname(__file__), "template-readme.md")).read()
inp = {
  "id": "w23uslny65",
  "name": "NemoChonk-Nano-95B-A7B Uncensored Chat (llama.cpp + Open WebUI)",
  "imageName": "ghcr.io/prilojject/runpod-nemochonk-95b-webui:latest",
  "isPublic": True,
  "isServerless": False,
  "containerDiskInGb": 30,
  "volumeInGb": 60,
  "volumeMountPath": "/workspace",
  "ports": "8080/http,8000/http,22/tcp",
  "dockerArgs": "",
  "env": [
    {"key": "MODEL_REPO", "value": "AtomicChat/NemoChonk-Nano-95B-A7B-Uncensored-GGUF"},
    {"key": "MODEL_REVISION", "value": "main"},
    {"key": "MODEL_INCLUDE", "value": "*Uncensored-IQ2_M/*.gguf"},
    {"key": "CTX_SIZE", "value": "65536"},
    {"key": "PARALLEL", "value": "2"},
    {"key": "REASONING_EFFORT", "value": "low"},
    {"key": "LLAMA_API_KEY", "value": ""},
  ],
  "readme": readme,
  "category": "NVIDIA",
}
json.dump(inp, open(os.path.join(os.path.dirname(__file__), "runpod-template.json"), "w"), indent=2)
q = """mutation($i: SaveTemplateInput){ saveTemplate(input:$i){ id name isPublic imageName containerDiskInGb volumeInGb volumeMountPath ports isServerless env { key value } } }"""
r = urllib.request.Request("https://api.runpod.io/graphql", json.dumps({"query": q, "variables": {"i": inp}}).encode(),
    {"Authorization": "Bearer " + os.environ["RUNPOD_API_KEY"], "Content-Type": "application/json", "User-Agent": "rp-helper"})
out = urllib.request.urlopen(r, timeout=60).read().decode()
print(out)
open(os.path.join(os.path.dirname(__file__), "saved.json"), "w").write(out)

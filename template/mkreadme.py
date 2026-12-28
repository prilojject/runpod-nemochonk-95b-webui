t = open("/workspace/runpod-nemochonk-95b-webui/README.md").read()
lines = [l for l in t.splitlines() if "<p align" not in l and l.strip() != "</p>" and "<a href" not in l]
open("/workspace/runpod-nemochonk-95b-webui/template/template-readme.md", "w").write("\n".join(lines).strip() + "\n\nSource and issues: https://github.com/prilojject/runpod-nemochonk-95b-webui\n")

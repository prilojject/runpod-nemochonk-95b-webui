# Progress log — 5 public RunPod Pod templates (times BKK, UTC+7)

## Step 1/5: NemoChonk-Nano-95B-A7B Uncensored Chat (llama.cpp + Open WebUI)

- 2026-12-28 11:17 — baseline RunPod balance $51.3143739171, 0 pods, 0 network volumes, currentSpendPerHr 0.
- 2026-12-28 11:20 — model inspection done.
  - AtomicChat/NemoChonk-Nano-95B-A7B-Uncensored-GGUF (main 2d97c7f, not gated): IQ1_S 23.51 GB, IQ2_S 28.79, IQ2_XXS 28.95, IQ2_M 34.71 (single file), Q3_K_M 47.57, MXFP4_MOE 53.38 (2 shards), Q4_K_M 59.05 (2 shards); mmproj BF16 3.375 GB. No IQ3/IQ4 quants in this repo.
  - GGUF: arch nemochonk, 40 blocks, only 9 attention (KV) layers with 1 KV head (rest SSM/linear) -> small KV cache; ctx train 1,048,576; embedded chat template (787 chars, default reasoning_effort low).
  - Authors tested llama.cpp 80ca635 (= merge of PR #35028 "add Mistral NemoChonk Nano and Flash support", 2026-12-17); recommend --jinja + official template models/templates/mistralai-NemoChonk.jinja + --reasoning-effort low. IQ2_M peak 36.11 GiB with mmproj at c=2048 on RTX A6000. IQ2_M answers were reliable; IQ2_S/IQ1_S marked experimental.
  - unsloth recommended sampling: temp 1.0, top_p 1.0, min_p 0.005.
  - llama.cpp image: ghcr.io/ggml-org/llama.cpp:server-cuda = b13728 (built 2026-12-27), commit 3aac6b7 is 284 commits ahead of 80ca635 -> supports nemochonk. Pinned server-cuda-b13728.
  - Choice: IQ2_M 34.71 GB, text-only by default (mmproj optional via MMPROJ_FILE), 1x 48 GB GPU (A40/L40S/RTX A6000). Q3_K_M 47.57 GB does not fit 48 GB with cache; Q4_K_M needs 80 GB.
- 2026-12-28 11:17 — repo scaffold /workspace/runpod-nemochonk-95b-webui: Dockerfile (llama.cpp server-cuda-b13728 + Open WebUI 0.14.0 in uv venv, CPU torch, official NemoChonk chat template), start.sh (MODEL_FILE/MODEL_INCLUDE override, repeated --include for hf CLI 2.x, --reasoning-effort), GHA build. Pushed to public repo https://github.com/prilojject/runpod-nemochonk-95b-webui (topics set).
- 2026-12-28 11:23 — image ghcr.io/prilojject/runpod-nemochonk-95b-webui:latest built by GHA (run 52222988143, success), GHCR package visibility public, anonymous pull 200. GPU spend so far $0.00.
- 2026-12-28 11:25 — GPU smoke test: balance before $51.3143739171, 0 pods, 0 volumes. Stock: COMMUNITY A40/L40S/A6000 none; COMMUNITY RTX 6000 Ada 48GB $0.74/h (Low); SECURE A40 48GB $0.59/h (Medium). Plan: try COMMUNITY RTX 6000 Ada, fallback SECURE A40.
- 2026-12-28 11:24 — GPU smoke test pod 56ow3u9lnkmgfl started: COMMUNITY RTX 6000 Ada 48GB, $0.74/h, 30 GB container + 60 GB volume at /workspace, image :latest.
- 2026-12-28 11:31 — smoke test OK on pod 56ow3u9lnkmgfl (COMMUNITY RTX 6000 Ada 48 GB): llama-server /health first 200 at 11:31:49 BKK = ~7 min 50 s after rental (04:23:58 UTC), includes image pull + 34.7 GB download + load. Build b13728-3aac6b710, model IQ2_M 2.7 bpw, 95.19B params, n_ctx 65536, 2 slots. Generation ~110–112 tok/s (400–4000 token runs). Long prompt 17,524 tokens: pp 3,806 tok/s, gen 104.3 tok/s, correct summary. Open WebUI GET / 200 (v0.14.0, "NemoChonk Uncensored Chat"), signup -> admin, /api/models lists nemochonk-nano-95b-a7b-uncensored, /api/chat/completions answered "Mars, Venus, and Jupiter." Reasoning is separated into reasoning_content by the official template.
- 2026-12-28 11:32 — caveat: with default reasoning the model can loop inside [THINK] on some creative prompts ("Write a 250-word story...") and hit max_tokens with empty content; "short story" prompt finished in 1,306 tokens. Not a crash; documented.
- 2026-12-28 11:34 — pod 56ow3u9lnkmgfl terminated. Balance after $51.210287956 => spend $0.1041. 0 pods, 0 network volumes, 0 endpoints.

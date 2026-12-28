# NemoChonk-Nano-95B-A7B Uncensored — llama.cpp + Open WebUI (RunPod Pod template)

<p align="center">
  <a href="https://console.runpod.io/deploy?template=w23uslny65"><img src="assets/deploy-on-runpod.svg" alt="Deploy on RunPod" height="40"></a>
</p>

**[▶ Deploy on RunPod](https://console.runpod.io/deploy?template=w23uslny65)** · template `w23uslny65` · public Pod template

Zero-config private chat: deploy the template, wait for the model to download, open the chat. Nothing to configure.

## What you get

- **A private chat in the browser.** Open WebUI is pre-wired to NemoChonk-Nano-95B-A7B Uncensored; sign up (the first account becomes admin) and start chatting.
- **An OpenAI-compatible API** on port 8000 for scripts, SillyTavern, n8n, Continue, etc.
- **64k context per chat, 2 parallel chats**, all layers on the GPU. The model's reasoning is returned separately (`reasoning_content`), so the chat shows the final answer.
- **Measured on 1x RTX 6000 Ada 48 GB (2026-12-28):** ~110–112 tok/s generation; a 17.5k-token prompt is read at ~3,800 tok/s and summarized correctly. First boot (image pull + 34.7 GB download + load) took ~8 min from pod rental on our test host (slower hosts take longer).
- Needs one **48 GB GPU** (RTX A6000, A40, L40S, RTX 6000 Ada) or bigger.

- **Model:** [AtomicChat/NemoChonk-Nano-95B-A7B-Uncensored-GGUF](https://huggingface.co/AtomicChat/NemoChonk-Nano-95B-A7B-Uncensored-GGUF) (`IQ2_M`, 34.71 GB, imatrix). Mistral 5 Nano Preview, 95.2B total / 6.7B active MoE, uncensored refusal-direction edit by AtomicChat. License: Mistral 5 Ecosystem Open-Weight License.
- **Inference:** [llama.cpp](https://github.com/ggml-org/llama.cpp) `llama-server` b13728 (CUDA, all layers on GPU, flash attention, official NemoChonk chat template, reasoning effort `low` by default).
- **UI:** [Open WebUI](https://github.com/open-webui/open-webui) 0.14, pre-wired to the local model.
- **Image:** `ghcr.io/prilojject/runpod-nemochonk-95b-webui:latest` (built by GitHub Actions from this repo).

## Quick start on RunPod

**Deploy:** https://console.runpod.io/deploy?template=w23uslny65

1. Deploy the template on a **48 GB GPU** (RTX A6000, A40, L40S, RTX 6000 Ada) or bigger.
2. Open **Connect → HTTP 8080**. The chat UI loads immediately; the model appears in the model list after the first-boot download (~35 GB, usually 5–15 min) and load. Restarts reuse the files in `/workspace`.
3. The first account you create becomes the **admin**. Sign up right away — later sign-ups need admin approval.

OpenAI-compatible API (for scripts, SillyTavern, n8n, etc.): **HTTP 8000**, `https://<POD_ID>-8000.proxy.runpod.net/v1`, model name `nemochonk-nano-95b-a7b-uncensored`. Set `LLAMA_API_KEY` to protect it.

```bash
curl https://<POD_ID>-8000.proxy.runpod.net/v1/chat/completions \
  -H 'Content-Type: application/json' \
  -d '{"model":"nemochonk-nano-95b-a7b-uncensored","messages":[{"role":"user","content":"Hello!"}],"reasoning_effort":"low"}'
```

Same call from Python (OpenAI SDK):

```python
from openai import OpenAI
client = OpenAI(base_url="https://<POD_ID>-8000.proxy.runpod.net/v1", api_key="none")  # or LLAMA_API_KEY
for chunk in client.chat.completions.create(
    model="nemochonk-nano-95b-a7b-uncensored",
    messages=[{"role": "user", "content": "Write a short story about a lighthouse keeper."}],
    extra_body={"reasoning_effort": "low"},
    stream=True,
):
    print(chunk.choices[0].delta.content or "", end="")
```

Progress and logs: `/workspace/logs/status.txt`, `download.log`, `llama-server.log`, `open-webui.log` (web terminal or SSH).

## Environment variables

| Variable | Default | Meaning |
|---|---|---|
| `MODEL_REPO` | `AtomicChat/NemoChonk-Nano-95B-A7B-Uncensored-GGUF` | Any Hugging Face GGUF repo |
| `MODEL_REVISION` | `main` | Branch / tag / commit |
| `MODEL_INCLUDE` | `*Uncensored-IQ2_M/*.gguf` | Glob of the GGUF file(s). Other quants: `*Uncensored-IQ2_XXS/*.gguf` (29 GB), `*Uncensored-Q3_K_M/*.gguf` (47.6 GB, needs ~60 GB+ VRAM or partial offload), `*Uncensored-MXFP4_MOE/*.gguf` (53.4 GB, 80 GB GPU), `*Uncensored-Q4_K_M/*.gguf` (59 GB, 80 GB GPU) |
| `MODEL_FILE` | empty | Exact file path inside the repo (or glob); overrides `MODEL_INCLUDE` when set |
| `MMPROJ_FILE` | empty | `mmproj-NemoChonk-Nano-95B-A7B-Preview-BF16.gguf` to enable image input (adds ~3.4 GB; experimental, not enabled in the tested default) |
| `CTX_SIZE` | `65536` | Context per chat slot |
| `PARALLEL` | `2` | Concurrent requests (slots) |
| `REASONING_EFFORT` | `low` | `low`, `high` or `max`; empty = template default. Can be overridden per request with `reasoning_effort` |
| `CHAT_TEMPLATE_FILE` | `/opt/templates/mistralai-NemoChonk.jinja` | Official NemoChonk template; set empty to use the template embedded in the GGUF |
| `LLAMA_API_KEY` | empty | Bearer key for port 8000 (Open WebUI is wired automatically) |
| `SAMPLING_ARGS` | `--temp 1.0 --top-p 1.0 --min-p 0.005` | Default sampling recommended by unsloth for this model |
| `LLAMA_EXTRA_ARGS` | empty | Extra `llama-server` flags |
| `HF_TOKEN` | empty | Only needed for gated/private repos |
| `WEBUI_AUTH` | Open WebUI default (on) | `False` = single-user mode without login (only for private use!) |

## Notes

- Reasoning model: it thinks before answering. On some open-ended creative prompts (e.g. "write a 250-word story") it can keep reasoning until `max_tokens` and return empty `content`; raise `max_tokens` or rephrase. Short and factual prompts answered normally in our test.
- Uncensored model: you are responsible for how you use it and for complying with laws and the RunPod terms of service.
- Storage: put `/workspace` on the pod volume (template default 60 GB) so the model is downloaded only once.
- Build: `.github/workflows/build.yml` builds the image on GitHub Actions (no GPU needed).

License: MIT (this repo). Model and software keep their own licenses.

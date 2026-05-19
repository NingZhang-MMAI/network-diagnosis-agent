---
title: Network Diagnosis Agent
emoji: 🌐
colorFrom: blue
colorTo: green
sdk: gradio
sdk_version: 5.23.1
app_file: app.py
pinned: false
license: apache-2.0
---

# Network Diagnosis Agent

Chat assistant for network troubleshooting, powered by **Claude** (Anthropic API) via [Qwen-Agent](https://github.com/QwenLM/Qwen-Agent) and Gradio.

## Local setup

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows
pip install -r requirements.txt
copy .env.example .env          # add ANTHROPIC_API_KEY
python test_agent.py            # smoke test
python agent.py                 # Gradio UI at http://127.0.0.1:7860
```

Terminal UI: `set MODE=tui` then `python agent.py`.

## Hugging Face Space

1. Log in: `hf auth login`
2. Create the Space (once): `hf repo create network-diagnosis-agent --type space --space_sdk gradio`
3. Upload from this folder (PowerShell):

```powershell
.\deploy_to_hf.ps1 -Username YOUR_HF_USERNAME
```

4. In the Space: **Settings → Repository secrets** → add `ANTHROPIC_API_KEY` (your Anthropic key).
5. Open `https://huggingface.co/spaces/YOUR_HF_USERNAME/network-diagnosis-agent` and wait for the build to finish.

## Environment variables

| Variable | Required | Description |
|----------|----------|-------------|
| `ANTHROPIC_API_KEY` | Yes | Anthropic API key |
| `CLAUDE_MODEL` | No | Default: `claude-sonnet-4-6` |
| `PORT` | No | HF sets this automatically |
| `GRADIO_SERVER_NAME` | No | Default `127.0.0.1` locally; use `0.0.0.0` on HF via `app.py` |

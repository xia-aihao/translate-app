# Translate App

A simple translation web app powered by [TranslateGemma 4B](https://huggingface.co/google/translategemma-4b-it), running locally via [LM Studio](https://lmstudio.ai/).

Features:

- Two-column layout with source and target text areas
- 14 language pairs supported (English, Traditional Chinese, Simplified Chinese, Japanese, Korean, French, German, Spanish, Portuguese, Italian, Russian, Vietnamese, Thai, Indonesian)
- Swap languages with one click
- Real-time character count
- SSE (Server-Sent Events) streaming output for real-time translation display
- Keyboard shortcut: `Ctrl+Enter` to translate

## Tech Stack

- **Backend**: Python / FastAPI + SSE streaming
- **Frontend**: HTML / CSS / JS (single file, no framework)
- **LLM Inference**: [LM Studio](https://lmstudio.ai/) running `translategemma-4b-it` locally, exposed via OpenAI-compatible API

## Prerequisites

- [uv](https://docs.astral.sh/uv/) - Python package manager
- [LM Studio](https://lmstudio.ai/) - Local LLM inference server

## Setup LM Studio

1. Download and install LM Studio
2. Search and download the `translategemma-4b-it` model (e.g. `mradermacher/translategemma-4b-it`)
3. **Important**: You need to change the Jinja chat template in LM Studio for this model to work correctly. See [this discussion](https://huggingface.co/mlx-community/translategemma-4b-it-8bit/discussions/1) for the proper template that parses language pairs and generates appropriate system prompts.
4. Start the local server in LM Studio (default port: 1234)

## Run

```bash
uv run uvicorn main:app --host 0.0.0.0 --port 8002
```

Open http://localhost:8002 in your browser.

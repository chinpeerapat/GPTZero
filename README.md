---
title: SG-GPTZero
emoji: 🧐
colorFrom: green
colorTo: blue
sdk: docker
app_port: 7860
pinned: false
---

# Check out our new project: Faz, a safety layer between AI agents and databases: https://github.com/fazhq/faz

# GPTZero

GPTZero is an AI model with some mathematical formulation to determine if a particular text fed to it is written by AI or a human being.

## The motivation for it

Recently, GPTZero gotten a lot of hype/traction from media to be able to determine whether a set of sentences are generated from ChatGPT. It was indeed a great initative for Education Institutes. However, the implementation is closed-source. We tried to construct identical solutioning and voila!! :tada: our implementation gets the exact same results mostly lol. :joy: :joy: :joy:

## Implementation video
[![GPTZero Implementation](https://i.imgur.com/6Xtakve.png)](https://www.youtube.com/watch?v=x9H-aY5sCDA)

## Installation
```bash
pip install -r requirements.txt
```

## Usage
### Using Python function
```bash
python3 infer.py
```
#### example
```python
from model import GPT2PPL
model = GPT2PPL()
sentence = "your text here"
model(sentence)
```
### Using Python input
```bash
python3 local_infer.py
```
#### example
```
Please enter your sentence: (Press Enter twice to start processing)
Hello World.
My name is mike.
(empty line)
```

## Run the web app locally
```bash
cd webapp
PYTHONPATH=.. DEVICE=cpu PORT=7860 python main.py
```

Open `http://localhost:7860`. Health check: `GET /health`. JSON API: `GET /infer?sentence=...`.

## Deploy to the cloud

The app is packaged as a **CPU Docker image** so it runs on common cloud hosts without a GPU.

### Option A — Hugging Face Spaces (easiest free demo)
1. Create a new Space → Docker SDK.
2. Push this repo (or connect the GitHub repo).
3. Spaces reads the root `Dockerfile` and serves port `7860`.

### Option B — Render
1. New → Blueprint → select this repo (`render.yaml` is included).
2. Or New Web Service → Environment: Docker → root directory `.`.

### Option C — Railway / Fly.io / Google Cloud Run / any Docker host
```bash
docker build -t gptzero .
docker run --rm -p 7860:7860 -e DEVICE=cpu gptzero
```

Then map the platform’s `$PORT` if required (the container already honors `PORT`).

### Environment variables
| Variable | Default | Meaning |
|----------|---------|---------|
| `DEVICE` | auto (`cuda` if available else `cpu`) | Torch device |
| `MODEL_ID` | `gpt2` | Hugging Face model id |
| `PORT` | `7860` | HTTP port |
| `HOST` | `0.0.0.0` | Bind address |
| `STRIDE` | `512` | Perplexity window stride |

## Note
Our implementation produces 100% same results as <a href="https://gptzero.me">gptzero.me</a>. We've compared extensively on a large corpus of text to compare our values with them, and surprisingly got the same results.

> **Update:** gptzero.me now uses a proprietary detector (Model 4.8b) and no longer exposes the old perplexity/burstiness UI. This repo remains an open GPT-2 perplexity baseline, useful for demos and self-hosting, not a drop-in match for the current commercial product.

## Acknowledgement
1. This repository is built based on the hugging face
https://huggingface.co/docs/transformers/perplexity

2. Liu, Yinhan, et al. "Roberta: A robustly optimized bert pretraining approach." arXiv preprint arXiv:1907.11692 (2019).

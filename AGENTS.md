# AGENTS.md

## Cursor Cloud specific instructions

### What this is
GPTZero — a small Python AI-text detector. It loads GPT-2 via HuggingFace
`transformers` and classifies text as AI vs human using perplexity/burstiness.
Core logic lives in `model.py` (class `GPT2PPL`). There is **one** app plus two
CLI entrypoints:

- Web app (primary): `webapp/main.py` — FastAPI + Gradio UI, plus `GET /infer`
  and `POST /postdb`. It has its own copy of `model.py` in `webapp/`.
- CLI: `infer.py` (hardcoded sample text) and `local_infer.py` (interactive stdin).

There are **no automated tests, no linter config, and no build step** in this repo
(the only "build" is the GPU Docker image in `webapp/Dockerfile`, which is not used
on the Cloud VM). Dependencies are `requirements.txt` (torch is not pinned there).

### Python version / virtualenv (important)
The pinned deps are early-2023 (`gradio==3.16.2`, `fastapi==0.89.1`,
`transformers==4.26.0`). They do **not** install cleanly on the system Python 3.12
(old `tokenizers`/`gradio` have no cp312 wheels and try to build from Rust source).
The environment therefore uses **Python 3.10** in a virtualenv at `.venv/`
(installed via the deadsnakes PPA; the update script recreates the venv and installs
CPU torch + `requirements.txt`). Always run with `.venv/bin/python`.

### CPU-only caveat (important)
`model.py` defaults to `device="cuda"` and `webapp/main.py` both instantiates
`GPT2PPL()` (CUDA) at import time and binds port **80**. The Cloud VM has **no GPU**,
so running `python infer.py`, `python local_infer.py`, or `webapp/main.py` **as
written will crash** with a CUDA error (and port 80 needs root). To run on CPU
without editing repo code, instantiate `GPT2PPL(device="cpu")`, or use a launcher
that patches the default device before importing `main`, and bind an unprivileged
port. Example launcher (run with `.venv/bin/python`):

```python
import os, sys
sys.path.insert(0, "/workspace/webapp"); os.chdir("/workspace/webapp")
import model as m
_o = m.GPT2PPL.__init__
m.GPT2PPL.__init__ = lambda self, device="cpu", model_id="gpt2": _o(self, device=device, model_id=model_id)
import main, uvicorn
uvicorn.run(main.app, host="0.0.0.0", port=7860, forwarded_allow_ips="*", proxy_headers=True)
```

Then the UI is at `http://localhost:7860/`, `GET /infer?sentence=...` returns the
JSON result, and `POST /postdb` (form field `email`) returns "Email Sent" (the DB
is a no-op stub in `webapp/database.py`).

### Other notes
- First model use downloads GPT-2 weights from HuggingFace (needs internet); cached
  under `~/.cache/huggingface` afterwards.
- Detection needs ≥100 alphanumeric characters of input, else it returns
  "Please input more text (min 100 characters)".
- Reinstalling deps does not affect an already-running server; restart the process
  to pick up changes.

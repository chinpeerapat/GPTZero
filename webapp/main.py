"""
Cloud-ready FastAPI + Gradio app for GPTZero-style detection.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

# webapp dir for local components; repo root for shared model.py
WEBAPP_DIR = Path(__file__).resolve().parent
ROOT = WEBAPP_DIR.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(WEBAPP_DIR))

from fastapi import FastAPI, Form, Request
from fastapi.responses import JSONResponse
import gradio as gr
import uvicorn

from model import GPT2PPL, resolve_device
from HTML_MD_Components import noticeBoardMarkDown, bannerHTML, emailHTML, discordHTML

CUSTOM_PATH = "/"
HOST = os.getenv("HOST", "0.0.0.0")
PORT = int(os.getenv("PORT", "7860"))

app = FastAPI(title="SG-GPTZero", version="1.0.0")

# Load once at startup so cold requests don't re-download weights mid-request.
model = GPT2PPL()


@app.get("/health")
def health():
    return {
        "status": "ok",
        "device": resolve_device(),
        "model_id": model.model_id,
    }


@app.post("/postdb")
def upload_database(email: str = Form(), request: Request = None):
    # Email capture is intentionally a no-op stub for open-source / cloud demos.
    _ = (email, getattr(request, "client", None))
    return "Email Sent"


def inference(sentence: str):
    return model(sentence)


@app.get("/infer")
def infer(sentence: str):
    results, label = model(sentence)
    return JSONResponse({"results": results, "label": label})


with gr.Blocks(
    title="SG-GPTZero",
    css=(
        "#discord {text-align: center} "
        "#submit {background-color: #FF8C00} "
        "#advertisment {text-align: center;} "
        "#email {height:120%; background-color: LightSeaGreen} "
        "#blank {margin:150px} "
        "#code_feedback { margin-left:-0.3em;color:gray;text-align: center;"
        "margin-bottom:-100%;padding-bottom:-100%}"
    ),
) as io:
    with gr.Row():
        gr.HTML(bannerHTML, visible=True)
    with gr.Row():
        with gr.Column(scale=1):
            pass
        with gr.Column(scale=8):
            gr.Markdown(
                '<h1 style="text-align: center;">SG-GPTZero '
                '<a style="text-decoration:none" '
                'href="https://github.com/BurhanUlTayyab/GPTZero">(Code)</a></h1>'
            )
        with gr.Column(scale=1, elem_id="discord"):
            gr.HTML(discordHTML, visible=True)
    with gr.Row():
        gr.Markdown("Use SG-GPTZero to determine if the text is written by AI or Human.")
    with gr.Row(elem_id="row1"):
        with gr.Column(scale=1):
            InputTextBox = gr.Textbox(
                lines=7,
                placeholder="Please Insert your text(s) here",
                label="Texts",
            )
            submit_btn = gr.Button("Submit", elem_id="submit")
        with gr.Column(scale=1):
            OutputLabels = gr.JSON(label="Output")
            OutputTextBox = gr.Textbox(show_label=False)
        submit_btn.click(
            inference,
            inputs=InputTextBox,
            outputs=[OutputLabels, OutputTextBox],
            api_name="infer",
        )
    with gr.Row():
        with gr.Box():
            gr.Markdown(noticeBoardMarkDown(), visible=True)
    with gr.Row():
        gr.Markdown('# <span style="color:#006400">Register</span> here for updates.')
    with gr.Row():
        with gr.Column(scale=1):
            gr.HTML(emailHTML)
        with gr.Column(scale=1):
            pass
    with gr.Row():
        gr.Markdown(
            '<span style="color:red">Do you want to train Computer vision models '
            "faster and with less data?. Visit "
            "[Ailiverse](https://ailiverse.com)</span> <br> "
            '<span style="color:gray"><p>Powered by Ailiverse </p></span>',
            elem_id="advertisment",
        )
    with gr.Row():
        gr.Markdown(
            'For <a style="text-decoration:none;color:gray" '
            'href="mailto:gptzero@ailiverse.com" target="_blank">feedback</a>, '
            "contact us at gptzero@ailiverse.com",
            elem_id="code_feedback",
        )

app = gr.mount_gradio_app(app, io, path=CUSTOM_PATH)


if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host=HOST,
        port=PORT,
        reload=os.getenv("RELOAD", "false").lower() in {"1", "true", "yes"},
        forwarded_allow_ips="*",
        proxy_headers=True,
    )

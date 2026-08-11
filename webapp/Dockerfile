# Hugging Face Spaces / Docker still prefer the root Dockerfile.
# Kept for backward compatibility when building from webapp/.
FROM python:3.11-slim-bookworm

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PORT=7860 \
    DEVICE=cpu

WORKDIR /app
COPY requirements.txt /app/requirements.txt
RUN pip install --upgrade pip && \
    pip install --index-url https://download.pytorch.org/whl/cpu torch && \
    pip install -r /app/requirements.txt

COPY . /app/webapp
# Expect model.py mounted/copied at /app when used; for standalone webapp builds
# the shim imports parent model if present.
WORKDIR /app/webapp
ENV PYTHONPATH=/app

EXPOSE 7860
CMD uvicorn main:app --host 0.0.0.0 --port ${PORT}

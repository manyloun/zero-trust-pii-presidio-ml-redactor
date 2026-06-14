from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from app.client import analyze_text, anonymize_text

app = FastAPI(
    title="PII Redaction Service",
    description="Presidio-based PII detection and redaction service",
    version="1.0.0"
)

# Serve UI at /ui instead of /
app.mount("/ui", StaticFiles(directory="app/static", html=True), name="static")


@app.post("/test-pii")
async def test_pii(payload: dict):
    text = payload.get("text", "")
    analysis = await analyze_text(text)
    return {
        "original": text,
        "analysis": analysis
    }


@app.post("/test-redact")
async def test_redact(payload: dict):
    text = payload.get("text", "")
    analysis = await analyze_text(text)
    redacted = await anonymize_text(text, analysis)
    return {
        "original": text,
        "analysis": analysis,
        "redacted": redacted
    }


@app.get("/health")
async def health():
    return {"status": "ok"}

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

router = APIRouter()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)

def call_gemini(prompt: str) -> str:
    if not GEMINI_API_KEY:
        raise HTTPException(status_code=503, detail="Gemini API key not configured")
    model = genai.GenerativeModel("gemini-2.0-flash")
    resp = model.generate_content(prompt)
    return resp.text

class SummarizeRequest(BaseModel):
    text: str
    length: str = "medium"
    style: str = "paragraph"

class GrammarRequest(BaseModel):
    text: str

class RewriteRequest(BaseModel):
    text: str
    tone: str = "professional"

class BulletsRequest(BaseModel):
    text: str
    count: int = 5

@router.post("/summarize")
async def summarize(req: SummarizeRequest):
    if len(req.text) > 5000:
        raise HTTPException(status_code=400, detail="Text exceeds 5000 character limit")
    prompt = f"Summarize the following text in a {req.style} format ({req.length} length):\n\n{req.text}"
    try:
        summary = call_gemini(prompt)
        return {"summary": summary.strip()}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/grammar")
async def grammar_check(req: GrammarRequest):
    if len(req.text) > 5000:
        raise HTTPException(status_code=400, detail="Text exceeds 5000 character limit")
    prompt = (
        "Check the following text for grammar and spelling errors. "
        "Return a JSON array of objects with keys: 'original', 'corrected', 'explanation'. "
        "If no errors, return an empty array.\n\n"
        f"Text:\n{req.text}"
    )
    try:
        result = call_gemini(prompt)
        import json
        import re
        match = re.search(r'\[.*\]', result, re.DOTALL)
        errors = json.loads(match.group() if match else "[]")
        return {"errors": errors}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/rewrite")
async def rewrite(req: RewriteRequest):
    if len(req.text) > 5000:
        raise HTTPException(status_code=400, detail="Text exceeds 5000 character limit")
    prompt = f"Rewrite the following text in a {req.tone} tone. Keep the same meaning:\n\n{req.text}"
    try:
        rewritten = call_gemini(prompt)
        return {"rewritten": rewritten.strip()}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/bullets")
async def bullets(req: BulletsRequest):
    if len(req.text) > 5000:
        raise HTTPException(status_code=400, detail="Text exceeds 5000 character limit")
    count = max(1, min(req.count, 20))
    prompt = f"Convert the following into {count} concise bullet points. Return as a JSON array of strings:\n\n{req.text}"
    try:
        result = call_gemini(prompt)
        import json
        import re
        match = re.search(r'\[.*\]', result, re.DOTALL)
        bullets = json.loads(match.group() if match else "[]")
        return {"bullets": bullets}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

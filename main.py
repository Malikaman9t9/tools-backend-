from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import ai, converters, seo, admin
from admin_db import init_db
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="ToolVerse API", version="1.0.0")

origins_str = os.getenv("ALLOWED_ORIGINS", "https://tools.nexgenweblab.com,https://tools-chi-pied.vercel.app,http://localhost:5173,http://localhost:3000")
allow_origins = [o.strip() for o in origins_str.split(",") if o.strip()]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allow_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(ai.router, prefix="/api/ai")
app.include_router(converters.router, prefix="/api/convert")
app.include_router(seo.router, prefix="/api/seo")
app.include_router(admin.router)


@app.on_event("startup")
def startup():
    init_db()


@app.get("/")
def root():
    return {"message": "ToolVerse API is running", "status": "ok"}


@app.get("/health")
def health():
    return {"status": "ok"}

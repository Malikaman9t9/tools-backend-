import os
import sys
import json
from datetime import datetime, timedelta
from fastapi import APIRouter, HTTPException, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel
from jose import jwt, JWTError
from dotenv import load_dotenv

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

load_dotenv()

router = APIRouter(prefix="/admin/api")
security = HTTPBearer(auto_error=False)

SECRET_KEY = os.getenv("JWT_SECRET", "toolverse-jwt-secret-change-in-production")
ALGORITHM = "HS256"
ADMIN_USERNAME = os.getenv("ADMIN_USERNAME", "admin")
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "ToolVerse@2025")

from admin_db import get_db


# --- Auth ---

def create_token(username: str) -> str:
    exp = datetime.utcnow() + timedelta(hours=8)
    return jwt.encode({"sub": username, "exp": exp}, SECRET_KEY, algorithm=ALGORITHM)


def verify_token(credentials: HTTPAuthorizationCredentials = Depends(security)):
    if credentials is None:
        raise HTTPException(status_code=401, detail="Missing authorization header")
    try:
        payload = jwt.decode(credentials.credentials, SECRET_KEY, algorithms=[ALGORITHM])
        return payload["sub"]
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid or expired token")


class LoginBody(BaseModel):
    username: str
    password: str


@router.post("/login")
def login(body: LoginBody):
    if body.username == ADMIN_USERNAME and body.password == ADMIN_PASSWORD:
        token = create_token(body.username)
        return {"token": token, "username": body.username}
    raise HTTPException(status_code=401, detail="Invalid credentials")


@router.get("/verify")
def verify(username: str = Depends(verify_token)):
    return {"valid": True, "username": username}


# --- SEO ---

@router.get("/seo")
def list_seo(username: str = Depends(verify_token)):
    db = get_db()
    rows = db.execute("SELECT * FROM seo_meta ORDER BY page_slug").fetchall()
    db.close()
    return [dict(r) for r in rows]


@router.get("/seo/{slug}")
def get_seo(slug: str, username: str = Depends(verify_token)):
    db = get_db()
    row = db.execute("SELECT * FROM seo_meta WHERE page_slug = ?", (slug,)).fetchone()
    db.close()
    if not row:
        raise HTTPException(status_code=404, detail="Not found")
    return dict(row)


class SEOBody(BaseModel):
    title: str = ""
    meta_description: str = ""
    keywords: str = ""
    og_title: str = ""
    og_description: str = ""


@router.put("/seo/{slug}")
def update_seo(slug: str, body: SEOBody, username: str = Depends(verify_token)):
    now = datetime.utcnow().isoformat()
    db = get_db()
    db.execute(
        """INSERT INTO seo_meta (page_slug, title, meta_description, keywords, og_title, og_description, updated_at)
           VALUES (?, ?, ?, ?, ?, ?, ?)
           ON CONFLICT(page_slug) DO UPDATE SET
               title = excluded.title,
               meta_description = excluded.meta_description,
               keywords = excluded.keywords,
               og_title = excluded.og_title,
               og_description = excluded.og_description,
               updated_at = excluded.updated_at""",
        (slug, body.title, body.meta_description, body.keywords, body.og_title, body.og_description, now),
    )
    db.commit()
    db.close()
    return {"success": True}


# Public SEO endpoint (no auth)
@router.get("/seo/public/{slug}")
def get_public_seo(slug: str):
    db = get_db()
    row = db.execute("SELECT * FROM seo_meta WHERE page_slug = ?", (slug,)).fetchone()
    db.close()
    if not row:
        return {"title": None, "meta_description": None, "keywords": None, "og_title": None, "og_description": None}
    return dict(row)


# --- Blog ---

@router.get("/blog")
def list_blog(username: str = Depends(verify_token)):
    db = get_db()
    rows = db.execute("SELECT * FROM blog_posts ORDER BY created_at DESC").fetchall()
    db.close()
    return [dict(r) for r in rows]


@router.get("/blog/{post_id}")
def get_blog(post_id: int, username: str = Depends(verify_token)):
    db = get_db()
    row = db.execute("SELECT * FROM blog_posts WHERE id = ?", (post_id,)).fetchone()
    db.close()
    if not row:
        raise HTTPException(status_code=404, detail="Not found")
    return dict(row)


class BlogBody(BaseModel):
    title: str
    slug: str
    excerpt: str = ""
    content: str = ""
    cover_image_url: str = ""
    status: str = "draft"


@router.post("/blog")
def create_blog(body: BlogBody, username: str = Depends(verify_token)):
    now = datetime.utcnow().isoformat()
    published_at = now if body.status == "published" else None
    db = get_db()
    try:
        cur = db.execute(
            "INSERT INTO blog_posts (title, slug, excerpt, content, cover_image_url, status, published_at, created_at, updated_at) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (body.title, body.slug, body.excerpt, body.content, body.cover_image_url, body.status, published_at, now, now),
        )
        db.commit()
        post_id = cur.lastrowid
        db.close()
        return {"id": post_id, "slug": body.slug}
    except Exception as e:
        db.close()
        if "UNIQUE" in str(e):
            raise HTTPException(status_code=400, detail="Slug already exists")
        raise HTTPException(status_code=500, detail=str(e))


@router.put("/blog/{post_id}")
def update_blog(post_id: int, body: BlogBody, username: str = Depends(verify_token)):
    now = datetime.utcnow().isoformat()
    db = get_db()
    existing = db.execute("SELECT * FROM blog_posts WHERE id = ?", (post_id,)).fetchone()
    if not existing:
        db.close()
        raise HTTPException(status_code=404, detail="Not found")

    published_at = existing["published_at"]
    if body.status == "published" and not published_at:
        published_at = now

    db.execute(
        "UPDATE blog_posts SET title=?, slug=?, excerpt=?, content=?, cover_image_url=?, status=?, published_at=?, updated_at=? WHERE id=?",
        (body.title, body.slug, body.excerpt, body.content, body.cover_image_url, body.status, published_at, now, post_id),
    )
    db.commit()
    db.close()
    return {"success": True}


@router.delete("/blog/{post_id}")
def delete_blog(post_id: int, username: str = Depends(verify_token)):
    db = get_db()
    db.execute("DELETE FROM blog_posts WHERE id = ?", (post_id,))
    db.commit()
    db.close()
    return {"success": True}


# --- Page Content ---

@router.get("/pages")
def list_pages(username: str = Depends(verify_token)):
    db = get_db()
    rows = db.execute("SELECT * FROM page_content ORDER BY page_slug").fetchall()
    db.close()
    return [dict(r) for r in rows]


class PageBody(BaseModel):
    content_json: str


@router.put("/pages/{slug}")
def update_page(slug: str, body: PageBody, username: str = Depends(verify_token)):
    now = datetime.utcnow().isoformat()
    db = get_db()
    db.execute(
        "INSERT INTO page_content (page_slug, content_json, updated_at) VALUES (?, ?, ?) ON CONFLICT(page_slug) DO UPDATE SET content_json = excluded.content_json, updated_at = excluded.updated_at",
        (slug, body.content_json, now),
    )
    db.commit()
    db.close()
    return {"success": True}

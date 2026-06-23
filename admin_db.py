import sqlite3
import os
import json
from datetime import datetime

DB_PATH = os.path.join(os.path.dirname(__file__), "admin.db")

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    conn.executescript("""
        CREATE TABLE IF NOT EXISTS seo_meta (
            page_slug TEXT PRIMARY KEY,
            title TEXT,
            meta_description TEXT,
            keywords TEXT,
            og_title TEXT,
            og_description TEXT,
            updated_at TEXT
        );

        CREATE TABLE IF NOT EXISTS blog_posts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            slug TEXT UNIQUE NOT NULL,
            excerpt TEXT,
            content TEXT,
            cover_image_url TEXT,
            status TEXT DEFAULT 'draft',
            published_at TEXT,
            created_at TEXT DEFAULT (datetime('now')),
            updated_at TEXT
        );

        CREATE TABLE IF NOT EXISTS page_content (
            page_slug TEXT PRIMARY KEY,
            content_json TEXT,
            updated_at TEXT
        );
    """)
    conn.commit()

    # Seed SEO data if table is empty
    row = conn.execute("SELECT COUNT(*) as cnt FROM seo_meta").fetchone()
    if row["cnt"] == 0:
        _seed_seo(conn)
    conn.close()

def _seed_seo(conn):
    now = datetime.utcnow().isoformat()
    pages = {
        "home": {"title": "ToolVerse - Free Online Tools", "meta_description": "25+ free online tools for AI, calculators, SEO, converters, and generators. No sign-up required.", "keywords": "free online tools, AI tools, calculators, SEO tools, converters, generators"},
        "about": {"title": "About ToolVerse - Free Online Tools Platform", "meta_description": "Learn about ToolVerse, the free online tools platform. AI, calculators, SEO, converters, and generators.", "keywords": "about ToolVerse, free online tools, about us"},
        "contact": {"title": "Contact ToolVerse - Get in Touch", "meta_description": "Contact ToolVerse for questions, suggestions, or bug reports.", "keywords": "contact ToolVerse, support, feedback"},
        "privacy": {"title": "Privacy Policy - ToolVerse", "meta_description": "ToolVerse privacy policy. How we collect, use, and protect your information.", "keywords": "privacy policy, data protection, GDPR"},
        "terms": {"title": "Terms of Service - ToolVerse", "meta_description": "ToolVerse terms of service. Rules and guidelines for using our platform.", "keywords": "terms of service, terms, conditions"},
        "disclaimer": {"title": "Disclaimer - ToolVerse", "meta_description": "ToolVerse disclaimer. Limitations of liability for tool usage.", "keywords": "disclaimer, liability, terms"},
        "blog": {"title": "ToolVerse Blog - Tips & Updates", "meta_description": "Read the latest articles about productivity, AI, SEO, and online tools.", "keywords": "blog, articles, productivity, AI, SEO tips"},
    }

    tools = [
        {"slug": "text-summarizer", "title": "AI Text Summarizer - Free Online Tool", "meta_description": "Condense long articles into concise AI-powered summaries using Google Gemini.", "keywords": "AI summarizer, text summarizer, summarize text, Gemini AI"},
        {"slug": "grammar-checker", "title": "AI Grammar Checker - Free Online Tool", "meta_description": "Check your writing for grammar, spelling, and punctuation errors with AI.", "keywords": "grammar checker, spell check, AI grammar, writing assistant"},
        {"slug": "tone-rewriter", "title": "AI Tone Rewriter - Free Online Tool", "meta_description": "Rewrite text in professional, casual, friendly, formal, or persuasive tones.", "keywords": "tone rewriter, rewrite text, AI writing, tone changer"},
        {"slug": "bullet-point-gen", "title": "Bullet Point Generator - Free AI Tool", "meta_description": "Convert long paragraphs into clean, scannable bullet points using AI.", "keywords": "bullet point generator, AI bullet points, text to bullet points"},
        {"slug": "gst-calculator", "title": "GST Calculator - Free Online Tax Calculator", "meta_description": "Calculate GST amounts, total prices, and CGST/SGST breakdown for Indian tax rates.", "keywords": "GST calculator, tax calculator, CGST, SGST, Indian tax"},
        {"slug": "salary-calculator", "title": "Salary Calculator - Free Take-Home Calculator", "meta_description": "Calculate monthly take-home salary, annual tax estimates, and PF deductions.", "keywords": "salary calculator, take-home salary, tax calculator, PF deduction"},
        {"slug": "emi-calculator", "title": "EMI Calculator - Free Loan Calculator", "meta_description": "Calculate monthly EMI, total interest, and total payment for any loan.", "keywords": "EMI calculator, loan calculator, home loan, car loan EMI"},
        {"slug": "age-calculator", "title": "Age Calculator - Free Online Age Tool", "meta_description": "Calculate your exact age in years, months, days, and days until next birthday.", "keywords": "age calculator, birthday calculator, age tool"},
        {"slug": "percentage-calc", "title": "Percentage Calculator - Free Online Math Tool", "meta_description": "Quickly calculate percentages — find X% of Y, X as % of Y, or % change.", "keywords": "percentage calculator, math tool, percentage change"},
        {"slug": "currency-converter", "title": "Currency Converter - Free Exchange Rate Tool", "meta_description": "Convert between 10+ major world currencies using real-time exchange rates.", "keywords": "currency converter, exchange rates, money converter, forex"},
        {"slug": "meta-tag-generator", "title": "Meta Tag Generator - Free SEO Tool", "meta_description": "Generate SEO-optimized HTML meta tags with live SERP preview.", "keywords": "meta tag generator, SEO tags, Open Graph, Twitter cards"},
        {"slug": "robots-generator", "title": "Robots.txt Generator - Free SEO Tool", "meta_description": "Generate robots.txt files with custom rules for any crawler.", "keywords": "robots.txt generator, SEO, crawler, search engine"},
        {"slug": "sitemap-generator", "title": "Sitemap Generator - Free XML Sitemap Tool", "meta_description": "Generate XML sitemaps with custom URLs, change frequencies, and priorities.", "keywords": "sitemap generator, XML sitemap, SEO, search indexing"},
        {"slug": "word-counter", "title": "Word Counter - Free Online Word Count Tool", "meta_description": "Count words, characters, sentences, paragraphs, and reading time.", "keywords": "word counter, character count, word count tool, reading time"},
        {"slug": "slug-generator", "title": "URL Slug Generator - Free SEO Tool", "meta_description": "Convert titles into SEO-friendly URL slugs with multiple format options.", "keywords": "slug generator, URL slug, permalink, SEO-friendly URL"},
        {"slug": "pdf-to-word", "title": "PDF to Word Converter - Free Online Tool", "meta_description": "Upload PDF files and download them as editable Word documents.", "keywords": "PDF to Word, convert PDF, PDF converter, DOCX"},
        {"slug": "image-converter", "title": "Image Converter - Free Online Image Tool", "meta_description": "Upload images and convert between JPG, PNG, WebP, and GIF formats.", "keywords": "image converter, convert image, JPG to PNG, PNG to WebP"},
        {"slug": "base64-tool", "title": "Base64 Encoder/Decoder - Free Online Tool", "meta_description": "Encode text to Base64 or decode Base64 back to readable text.", "keywords": "Base64 encoder, Base64 decoder, encode, decode, binary"},
        {"slug": "json-formatter", "title": "JSON Formatter - Free Online JSON Tool", "meta_description": "Format, minify, and validate JSON with syntax highlighting.", "keywords": "JSON formatter, JSON validator, pretty-print JSON, JSON beautifier"},
        {"slug": "password-generator", "title": "Password Generator - Free Security Tool", "meta_description": "Generate strong, secure passwords with customizable options and strength meter.", "keywords": "password generator, strong password, secure password, random password"},
        {"slug": "uuid-generator", "title": "UUID Generator - Free Online UUID Tool", "meta_description": "Generate UUID v1, v4, or v5 identifiers in bulk.", "keywords": "UUID generator, GUID generator, UUID v4, unique ID"},
        {"slug": "color-picker", "title": "Color Picker & Converter - Free Online Tool", "meta_description": "Pick colors and get HEX, RGB, HSL, HSV, and CMYK values.", "keywords": "color picker, color converter, HEX to RGB, color palette"},
        {"slug": "qr-code-generator", "title": "QR Code Generator - Free Online Tool", "meta_description": "Generate QR codes from any text or URL and download as PNG.", "keywords": "QR code generator, QR creator, QR code PNG, scan QR"},
        {"slug": "lorem-ipsum", "title": "Lorem Ipsum Generator - Free Placeholder Text", "meta_description": "Generate placeholder text in paragraphs, sentences, or words.", "keywords": "lorem ipsum generator, placeholder text, dummy text, filler text"},
        {"slug": "markdown-previewer", "title": "Markdown Previewer - Free Online Editor", "meta_description": "Write and preview Markdown in real time with a split-pane editor.", "keywords": "markdown previewer, markdown editor, markdown to HTML"},
    ]

    for slug, data in pages.items():
        conn.execute(
            "INSERT INTO seo_meta (page_slug, title, meta_description, keywords, og_title, og_description, updated_at) VALUES (?, ?, ?, ?, ?, ?, ?)",
            (slug, data["title"], data["meta_description"], data["keywords"], data["title"], data["meta_description"], now),
        )

    for tool in tools:
        conn.execute(
            "INSERT INTO seo_meta (page_slug, title, meta_description, keywords, og_title, og_description, updated_at) VALUES (?, ?, ?, ?, ?, ?, ?)",
            (tool["slug"], tool["title"], tool["meta_description"], tool["keywords"], tool["title"], tool["meta_description"], now),
        )

    conn.commit()

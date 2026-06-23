"""
One-time script to seed initial SEO data into Supabase.
Run: python backend/seed_seo.py

Requires SUPABASE_URL and SUPABASE_SERVICE_KEY in backend/.env
"""

import os
import sys
from dotenv import load_dotenv

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_SERVICE_KEY = os.getenv("SUPABASE_SERVICE_KEY")

if not SUPABASE_URL or not SUPABASE_SERVICE_KEY:
    print("ERROR: SUPABASE_URL and SUPABASE_SERVICE_KEY must be set in backend/.env")
    sys.exit(1)

TOOLS_SEO = {
    "gst-calculator": {"page_title": "GST Calculator — Free Online Tax Calculator | ToolVerse", "meta_description": "Calculate GST amounts and total prices instantly with our free online GST calculator. Supports CGST, SGST, and IGST for India. No sign-up required."},
    "salary-calculator": {"page_title": "Salary Calculator — Free Take-Home Pay Calculator | ToolVerse", "meta_description": "Calculate your take-home salary after tax and deductions with our free online salary calculator. Accurate in-hand salary calculation."},
    "emi-calculator": {"page_title": "EMI Calculator — Free Loan EMI Calculator | ToolVerse", "meta_description": "Calculate your monthly loan EMI, total interest, and payment schedule with our free EMI calculator. Supports home, car, and personal loans."},
    "age-calculator": {"page_title": "Age Calculator — Free Online Age Calculator | ToolVerse", "meta_description": "Calculate your exact age in years, months, days, hours, and minutes with our free online age calculator. Accurate date difference tool."},
    "percentage-calculator": {"page_title": "Percentage Calculator — Free Online Percentage Tool | ToolVerse", "meta_description": "Calculate percentages easily with our free online percentage calculator. Find percentage increase, decrease, and value from percentage."},
    "currency-converter": {"page_title": "Currency Converter — Free Exchange Rate Tool | ToolVerse", "meta_description": "Convert between 160+ currencies with real-time exchange rates using our free online currency converter. Accurate and up-to-date."},
    "meta-tags-generator": {"page_title": "Meta Tags Generator — Free SEO Tool | ToolVerse", "meta_description": "Generate optimized meta title, description, and OG tags for your web pages with our free SEO meta tags generator. Boost your search rankings."},
    "robots-txt-generator": {"page_title": "Robots.txt Generator — Free SEO Tool | ToolVerse", "meta_description": "Generate a robots.txt file for your website with our free online robots.txt generator. Control search engine crawler access."},
    "sitemap-generator": {"page_title": "Sitemap Generator — Free XML Sitemap Tool | ToolVerse", "meta_description": "Generate an XML sitemap for your website with our free online sitemap generator. Improve search engine indexing and SEO."},
    "word-counter": {"page_title": "Word Counter — Free Online Word Count Tool | ToolVerse", "meta_description": "Count words, characters, sentences, and paragraphs in your text with our free online word counter. Accurate and instant results."},
    "slug-generator": {"page_title": "URL Slug Generator — Free SEO Tool | ToolVerse", "meta_description": "Generate clean, SEO-friendly URL slugs from your text with our free online slug generator. Perfect for WordPress and web content."},
    "password-generator": {"page_title": "Password Generator — Free Strong Password Tool | ToolVerse", "meta_description": "Generate strong, secure random passwords with our free online password generator. Customize length, symbols, numbers, and uppercase."},
    "uuid-generator": {"page_title": "UUID Generator — Free Online UUID v4 Tool | ToolVerse", "meta_description": "Generate random UUID v4 identifiers instantly with our free online UUID generator. Bulk generate multiple UUIDs at once."},
    "qr-code-generator": {"page_title": "QR Code Generator — Free Online QR Tool | ToolVerse", "meta_description": "Generate custom QR codes for URLs, text, and more with our free online QR code generator. Download as PNG or SVG."},
    "color-picker": {"page_title": "Color Picker — Free Online Color Tool | ToolVerse", "meta_description": "Pick colors, get HEX, RGB, and HSL values with our free online color picker. Color wheel, eyedropper, and palette tools."},
    "lorem-ipsum": {"page_title": "Lorem Ipsum Generator — Free Dummy Text Tool | ToolVerse", "meta_description": "Generate Lorem Ipsum placeholder text for your designs and layouts with our free online generator. Customize paragraphs and words."},
    "markdown-previewer": {"page_title": "Markdown Previewer — Free Online Editor | ToolVerse", "meta_description": "Write and preview Markdown in real-time with our free online Markdown previewer. Supports headings, lists, code blocks, and more."},
    "pdf-to-word": {"page_title": "PDF to Word Converter — Free Online Tool | ToolVerse", "meta_description": "Convert PDF files to editable Word documents with our free online PDF to Word converter. No sign-up, fast, and secure."},
    "image-converter": {"page_title": "Image Converter — Free Online Image Tool | ToolVerse", "meta_description": "Convert images between PNG, JPG, WebP, and GIF formats with our free online image converter. Batch convert and resize images."},
    "base64-tool": {"page_title": "Base64 Encoder/Decoder — Free Online Tool | ToolVerse", "meta_description": "Encode and decode Base64 strings instantly with our free online Base64 tool. Supports text and file encoding and decoding."},
    "json-formatter": {"page_title": "JSON Formatter — Free Online JSON Tool | ToolVerse", "meta_description": "Format, validate, and minify JSON data with our free online JSON formatter. Tree view and error detection included."},
    "summarizer": {"page_title": "AI Text Summarizer — Free Online Tool | ToolVerse", "meta_description": "Summarize long text into concise summaries with our free AI-powered text summarizer. Choose short, medium, or long summaries."},
    "grammar-checker": {"page_title": "AI Grammar Checker — Free Online Tool | ToolVerse", "meta_description": "Check and correct grammar, spelling, and punctuation with our free AI grammar checker. Get explanations for every correction."},
    "rewrite-tool": {"page_title": "AI Rewrite Tool — Free Online Paraphrasing Tool | ToolVerse", "meta_description": "Rewrite and paraphrase text with different tones using our free AI rewrite tool. Improve clarity and style instantly."},
    "bullet-points": {"page_title": "AI Bullet Points Generator — Free Online Tool | ToolVerse", "meta_description": "Convert text into clear bullet points with our free AI bullet points generator. Perfect for presentations and summaries."},
}

PAGES_SEO = {
    "home": {"page_title": "ToolVerse — 25+ Free Online Tools | No Sign-Up Required", "meta_description": "Access 25+ free online tools for AI text processing, SEO optimization, calculators, file conversion, and content generation. No sign-up required, fast results."},
    "about": {"page_title": "About — ToolVerse | Free Online Tools Platform", "meta_description": "Learn about ToolVerse, a free collection of 25+ online tools for productivity, SEO, calculations, file conversion, and AI-powered text processing."},
    "contact": {"page_title": "Contact — ToolVerse | Get In Touch", "meta_description": "Contact the ToolVerse team. Send us your feedback, suggestions, or questions. We aim to respond within 24 hours."},
    "privacy": {"page_title": "Privacy Policy — ToolVerse", "meta_description": "ToolVerse privacy policy. We do not store your data or track your activity beyond essential analytics. Your privacy matters to us."},
    "terms": {"page_title": "Terms of Service — ToolVerse", "meta_description": "Terms and conditions for using ToolVerse free online tools. By using our tools, you agree to these terms."},
    "disclaimer": {"page_title": "Disclaimer — ToolVerse", "meta_description": "Disclaimer for ToolVerse free online tools. Tools are provided 'as is' for informational purposes only. No guarantees of accuracy."},
    "blog": {"page_title": "Blog — ToolVerse | Tips, Guides & Insights", "meta_description": "Read the latest articles, tips, and guides about online tools, SEO, productivity, and more from the ToolVerse team."},
}


def main():
    try:
        from supabase import create_client, Client
    except ImportError:
        print("Installing supabase-py...")
        os.system(f"{sys.executable} -m pip install supabase")
        from supabase import create_client, Client

    sb: Client = create_client(SUPABASE_URL, SUPABASE_SERVICE_KEY)

    # Seed pages
    print("Seeding page SEO...")
    for slug, data in PAGES_SEO.items():
        sb.table("seo_meta").upsert({
            "slug": slug,
            "page_title": data["page_title"],
            "meta_description": data["meta_description"],
            "keywords": "",
            "og_title": "",
            "og_description": "",
            "updated_at": "2025-06-01T00:00:00Z",
        }).execute()
        print(f"  ✓ {slug}")

    # Seed tools
    print("Seeding tool SEO...")
    for slug, data in TOOLS_SEO.items():
        sb.table("seo_meta").upsert({
            "slug": slug,
            "page_title": data["page_title"],
            "meta_description": data["meta_description"],
            "keywords": "",
            "og_title": "",
            "og_description": "",
            "updated_at": "2025-06-01T00:00:00Z",
        }).execute()
        print(f"  ✓ {slug}")

    print(f"\nDone! Seeded {len(PAGES_SEO)} pages and {len(TOOLS_SEO)} tools.")


if __name__ == "__main__":
    main()

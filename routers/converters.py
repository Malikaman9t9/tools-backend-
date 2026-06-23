from fastapi import APIRouter, HTTPException, UploadFile, File, Form
from fastapi.responses import Response
import io
from PIL import Image

router = APIRouter()

ALLOWED_IMAGE_FORMATS = {"png": "PNG", "jpg": "JPEG", "jpeg": "JPEG", "webp": "WEBP", "gif": "GIF"}

@router.post("/image")
async def convert_image(file: UploadFile = File(...), format: str = Form(...)):
    ext = format.lower().replace(".", "")
    if ext not in ALLOWED_IMAGE_FORMATS:
        raise HTTPException(status_code=400, detail=f"Unsupported format: {format}")
    try:
        contents = await file.read()
        img = Image.open(io.BytesIO(contents))
        buf = io.BytesIO()
        save_format = ALLOWED_IMAGE_FORMATS[ext]
        if img.mode in ("RGBA", "P") and save_format == "JPEG":
            img = img.convert("RGB")
        img.save(buf, format=save_format)
        buf.seek(0)
        filename = file.filename or "image"
        name_without_ext = filename.rsplit(".", 1)[0]
        return Response(
            content=buf.getvalue(),
            media_type=f"image/{ext}",
            headers={"Content-Disposition": f'attachment; filename="{name_without_ext}.{ext}"'}
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/pdf-to-word")
async def pdf_to_word(file: UploadFile = File(...)):
    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are supported")
    try:
        from pdf2docx import Converter
        contents = await file.read()
        input_pdf = io.BytesIO(contents)
        output_docx = io.BytesIO()
        cv = Converter(input_pdf)
        cv.convert(output_docx, start=0, end=None)
        cv.close()
        output_docx.seek(0)
        name_without_ext = file.filename.rsplit(".", 1)[0]
        return Response(
            content=output_docx.getvalue(),
            media_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
            headers={"Content-Disposition": f'attachment; filename="{name_without_ext}.docx"'}
        )
    except ImportError:
        raise HTTPException(status_code=503, detail="pdf2docx library not installed")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

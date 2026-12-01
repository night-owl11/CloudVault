
from pathlib import Path
from fastapi.middleware.cors import CORSMiddleware

from fastapi import FastAPI, File, HTTPException, UploadFile

app = FastAPI(title="CloudVault API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Local testing only
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)

ALLOWED_EXTENSIONS = {
    ".pdf", ".txt", ".png", ".jpg", ".jpeg",
    ".doc", ".docx", ".csv", ".xlsx"
}


@app.get("/")
def home():
    return {
        "message": "CloudVault backend is running!",
        "status": "success"
    }


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/api/files/upload")
async def upload_file(file: UploadFile = File(...)):
    extension = Path(file.filename or "").suffix.lower()

    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="File type not allowed"
        )

    safe_name = Path(file.filename or "upload").name
    destination = UPLOAD_DIR / safe_name

    try:
        with destination.open("wb") as output:
            while chunk := await file.read(1024 * 1024):
                output.write(chunk)
    except Exception:
        destination.unlink(missing_ok=True)
        raise HTTPException(
            status_code=500,
            detail="File upload failed"
        )
    finally:
        await file.close()

    return {
        "message": "File uploaded successfully",
        "filename": safe_name,
        "size_bytes": destination.stat().st_size,
        "storage": "local"
    }


@app.get("/api/files")
def list_files():
    files = [
        {
            "filename": path.name,
            "size_bytes": path.stat().st_size
        }
        for path in UPLOAD_DIR.iterdir()
        if path.is_file()
    ]

    return {"files": files, "count": len(files)}

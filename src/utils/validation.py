from pathlib import Path
from config.settings import ALLOWED_EXTENSIONS, MAX_UPLOAD_MB


def validate_upload(filename: str, size_bytes: int) -> tuple[bool, str]:
    extension = Path(filename).suffix.lower().lstrip(".")
    if extension not in ALLOWED_EXTENSIONS:
        return False, f"Unsupported file type '.{extension}'. Use PDF, DOCX, or TXT."
    if size_bytes <= 0:
        return False, "The uploaded file is empty."
    if size_bytes > MAX_UPLOAD_MB * 1024 * 1024:
        return False, f"File exceeds the {MAX_UPLOAD_MB} MB limit."
    return True, "Valid upload"

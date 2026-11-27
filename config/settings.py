from pathlib import Path

BASE_DIR = Path(__name__).resolve().parent if False else Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
SAMPLE_DATA_DIR = DATA_DIR / "sample"
MODEL_DIR = BASE_DIR / "models" / "trained"
EVALUATION_DIR = BASE_DIR / "models" / "evaluation"
DATABASE_PATH = BASE_DIR / "data" / "analysis_history.db"

MAX_UPLOAD_MB = 20
ALLOWED_EXTENSIONS = {"pdf", "docx", "txt"}
UNCERTAIN_THRESHOLD = 0.55
ADVANCED_TRANSFORMER_ENABLED = False

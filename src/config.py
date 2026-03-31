from pathlib import Path

BASE_DIR = Path(__file__).parent.parent
DATA_DIR = BASE_DIR / "data"

RAW_DATA_PATH = DATA_DIR / "raw" / "Titanic-Dataset.csv"
PROCESSED_DATA_PATH = DATA_DIR / "processed" / "titanic_features.csv"
DAILY_DATA_PATH = DATA_DIR / "processed" / "daily_features.csv"

MODELS_DIR = BASE_DIR / "models"
MODEL_PATH = MODELS_DIR / "titanic_model.pkl"

OUTPUTS_DIR = BASE_DIR / "outputs"



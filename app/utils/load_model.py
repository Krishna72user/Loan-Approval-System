import joblib
from pathlib import Path
def load():
    try:
        BASE_DIR = Path(__file__).resolve().parents[2]
        model_path = BASE_DIR / "model" / "model.joblib"
        model = joblib.load(model_path)
        return model
    except Exception as e:
        raise e
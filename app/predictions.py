from pathlib import Path
from ultralytics import YOLO

BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "models" / "best.pt"

model = YOLO(MODEL_PATH)

def predict_damage(image):
    results = model.predict(
        source=image,
        conf=0.25,
        save=False
    )
    return results[0]
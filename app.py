from pathlib import Path
import pandas as pd
from flask import Flask, render_template, request, jsonify
from src.predictor import SynergyPredictor

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "sample_drug_combinations.csv"

app = Flask(__name__)
predictor = SynergyPredictor(DATA_PATH)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/metadata")
def metadata():
    return jsonify({
        "model": predictor.model_name,
        "dataset_rows": predictor.dataset_rows,
        "dataset_note": "Demonstration dataset containing synthetic example records; not clinical evidence."
    })

@app.route("/api/predict", methods=["POST"])
def predict():
    payload = request.get_json(silent=True) or {}
    try:
        result = predictor.predict(
            drug_a=str(payload.get("drug_a", "")).strip(),
            drug_b=str(payload.get("drug_b", "")).strip(),
            cell_line=str(payload.get("cell_line", "General")).strip(),
            dose_a=float(payload.get("dose_a", 1.0)),
            dose_b=float(payload.get("dose_b", 1.0)),
        )
        return jsonify(result)
    except (ValueError, TypeError) as exc:
        return jsonify({"error": str(exc)}), 400
    except Exception:
        app.logger.exception("Prediction failed")
        return jsonify({"error": "Prediction could not be completed. Check the server log."}), 500

@app.route("/api/dataset")
def dataset():
    df = pd.read_csv(DATA_PATH)
    return jsonify(df.head(20).to_dict(orient="records"))

if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)

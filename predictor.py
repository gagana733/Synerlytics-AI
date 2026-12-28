"""Small educational synergy-regression pipeline.

The included CSV is synthetic. The model demonstrates an end-to-end workflow and
must not be interpreted as a biological, clinical, or treatment recommendation.
"""
from pathlib import Path
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestRegressor
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split

FEATURES_NUMERIC = ["dose_a", "dose_b"]
FEATURES_CATEGORICAL = ["drug_a", "drug_b", "cell_line"]
TARGET = "synergy_score"

class SynergyPredictor:
    def __init__(self, data_path: Path):
        self.data = pd.read_csv(data_path)
        required = set(FEATURES_NUMERIC + FEATURES_CATEGORICAL + [TARGET])
        missing = required - set(self.data.columns)
        if missing:
            raise ValueError(f"Dataset is missing columns: {', '.join(sorted(missing))}")
        self.dataset_rows = len(self.data)
        self.model_name = "Random Forest Regressor (educational demo)"
        self.pipeline = self._build_pipeline()
        self._fit()

    @staticmethod
    def _build_pipeline():
        numeric = Pipeline([("imputer", SimpleImputer(strategy="median"))])
        categorical = Pipeline([
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("onehot", OneHotEncoder(handle_unknown="ignore"))
        ])
        prep = ColumnTransformer([
            ("numeric", numeric, FEATURES_NUMERIC),
            ("categorical", categorical, FEATURES_CATEGORICAL)
        ])
        return Pipeline([
            ("preprocess", prep),
            ("model", RandomForestRegressor(
                n_estimators=160, random_state=42, min_samples_leaf=2
            ))
        ])

    def _fit(self):
        X = self.data[FEATURES_NUMERIC + FEATURES_CATEGORICAL]
        y = self.data[TARGET]
        if len(self.data) >= 10:
            X_train, X_test, y_train, y_test = train_test_split(
                X, y, test_size=0.25, random_state=42
            )
            self.pipeline.fit(X_train, y_train)
            pred = self.pipeline.predict(X_test)
            self.metrics = {
                "mae": round(float(mean_absolute_error(y_test, pred)), 3),
                "r2": round(float(r2_score(y_test, pred)), 3)
            }
        else:
            self.pipeline.fit(X, y)
            self.metrics = {"mae": None, "r2": None}
        # Refit on all available demo rows for the app's illustrative predictions.
        self.pipeline.fit(X, y)

    def predict(self, drug_a, drug_b, cell_line, dose_a, dose_b):
        if not drug_a or not drug_b:
            raise ValueError("Enter both drug labels.")
        if drug_a.lower() == drug_b.lower():
            raise ValueError("Choose two different drug labels.")
        if not (0 < dose_a <= 100 and 0 < dose_b <= 100):
            raise ValueError("Dose inputs must be greater than 0 and no more than 100 (arbitrary demo units).")
        row = pd.DataFrame([{
            "drug_a": drug_a, "drug_b": drug_b, "cell_line": cell_line or "General",
            "dose_a": dose_a, "dose_b": dose_b
        }])
        score = float(self.pipeline.predict(row)[0])
        score = max(-100.0, min(100.0, score))
        if score >= 10:
            interpretation = "Model-estimated positive interaction in this demo"
        elif score <= -10:
            interpretation = "Model-estimated negative interaction in this demo"
        else:
            interpretation = "Model-estimated near-neutral interaction in this demo"
        return {
            "synergy_score": round(score, 2),
            "interpretation": interpretation,
            "model": self.model_name,
            "warning": "Educational estimate from synthetic data only. Not validated, not clinical evidence, and must not guide treatment."
        }

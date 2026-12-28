# Synerlytics AI — Drug Combination Synergy Research Prototype

A college-level full-stack demonstration project exploring a machine-learning workflow for drug-combination interaction analysis. It includes a Flask backend, a responsive HTML/CSS/JavaScript frontend, a scikit-learn regression pipeline, and a small example CSV dataset.

> **Research and safety notice:** The included dataset is synthetic and exists only to demonstrate software architecture and a machine-learning workflow. The predictions are not scientifically validated, are not clinical evidence, and must never be used to select treatments, combine medicines, or make patient-care decisions.

## Features

- Responsive web interface for entering two drug labels, a context label, and two dose values.
- Flask JSON API for prediction and dataset preview.
- scikit-learn pipeline with numeric imputation, categorical one-hot encoding, and Random Forest regression.
- Basic hold-out MAE and R² metrics calculated on the synthetic sample dataset.
- Input validation and clear safety disclaimer.

## Project structure

```text
Synerlytics-AI/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── data/
│   └── sample_drug_combinations.csv
├── src/
│   ├── __init__.py
│   └── predictor.py
├── static/
│   ├── script.js
│   └── style.css
└── templates/
    └── index.html
```

## Run locally

Python 3.10 or newer is recommended.

### 1. Create and activate a virtual environment

Windows PowerShell:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

Windows Command Prompt:

```bat
py -m venv .venv
.venv\Scripts\activate.bat
```

macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 3. Start the app

```bash
python app.py
```

Open http://127.0.0.1:5000 in your browser.

## API endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Frontend application |
| GET | `/api/metadata` | Model name and dataset information |
| GET | `/api/dataset` | First 20 example dataset records |
| POST | `/api/predict` | Returns a demo synergy estimate |

Example request:

```json
{
  "drug_a": "Drug Alpha",
  "drug_b": "Drug Beta",
  "cell_line": "Example-Cell-1",
  "dose_a": 1.0,
  "dose_b": 1.0
}
```

## Dataset and model notes

`data/sample_drug_combinations.csv` is a fabricated teaching dataset. Drug labels, cell-line labels, dose values, and target scores are illustrative placeholders; they do not represent real compounds, experimental measurements, or known biological effects.

The Random Forest model is trained when the Flask application starts. The displayed hold-out metrics are calculated from a random split of this tiny synthetic dataset. They are included to demonstrate evaluation code only; they do not establish generalization or model quality.

## How to extend this into a research project

1. Obtain a legally accessible, well-documented drug-combination dataset from a trusted research source.
2. Read and follow that dataset's licence, terms of use, citation requirements, and data dictionary.
3. Replace the synthetic CSV only after verifying column definitions, units, assay conditions, and target-score meaning.
4. Split evaluation data by drug pair, study, or cell line where appropriate to reduce data leakage.
5. Compare suitable baselines and report MAE, RMSE, and R² with uncertainty and limitations.
6. Have domain experts review the methodology before making scientific claims.

## Suggested academic report sections

- Abstract and problem statement
- Literature survey and related work
- Dataset provenance and ethics
- Data preprocessing and feature engineering
- Model design and evaluation
- Results and limitations
- Future scope and references

## Disclaimer

This repository is an educational software prototype. It is not a medical device, diagnostic system, clinical decision-support tool, or substitute for qualified professional judgement.

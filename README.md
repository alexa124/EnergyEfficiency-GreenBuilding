# Energy Efficiency of Buildings (Green Building Analysis)

Predicts **heating load** and **cooling load** of a building from 8 design inputs, so energy-efficient designs can be compared before construction.

**Live app:** https://energy-efficiency-green-building.vercel.app/

Built during the **Edunet × Shell India (AICTE) internship** — AI & Data Analytics (Green Skills), 4 weeks.

## What it does

- Enter 8 building design inputs (relative compactness, surface area, wall area, roof area, overall height, orientation, glazing area, glazing distribution)
- Predicts heating load and cooling load in kWh/m²/year, with total load and an A–E efficiency rating
- 3D building preview that changes colour with efficiency (green = efficient, red = inefficient)
- Actual vs Predicted graph on 154 test buildings, with your building marked
- Design A vs B comparison, prediction history, dark/light mode

## Model

- Dataset: **ENB2012** (Tsanas & Xifara, UCI) — 768 simulated buildings, 8 inputs, 2 targets
- Algorithm: **Linear Regression** (scikit-learn), separate models for heating (Y1) and cooling (Y2)
- Split: 80/20 train/test (614 train, 154 test), `random_state=42`
- Results: Heating **R² 0.91, RMSE 3.0** · Cooling **R² 0.89, RMSE 3.1**
- Trained coefficients and test predictions are saved in `model.json` by `train.py`

## Tech stack

- **Python** — pandas, scikit-learn (`train.py`)
- **Flask** — serves the app and `/api/predict` endpoint (`app.py`)
- **HTML, CSS, JavaScript** — frontend in `templates/index.html`, charts drawn on canvas
- **Vercel** — deployment

## Project structure

```
├── app.py                  # Flask app + prediction API
├── train.py                # Trains Linear Regression, writes model.json
├── model.json              # Coefficients, test predictions, R²/RMSE
├── templates/index.html    # Frontend UI
├── data/ENB2012_data.xlsx  # Dataset
├── week1_preprocessing.py  # Week 1 exploration & preprocessing
└── requirements.txt
```

## Run locally

```bash
pip install flask pandas scikit-learn openpyxl
python train.py   # optional: retrain and regenerate model.json
python app.py     # open http://127.0.0.1:5000
```

## Internship journey

- **Week 1** — Problem statement, dataset exploration, preprocessing, correlation heatmap, train/test split
- **Week 2** — Linear Regression baseline for heating and cooling, MSE/RMSE/R² evaluation, Actual vs Predicted plots
- **Week 3** — Compared Decision Trees, Random Forests and Gradient Boosting (XGBoost/LightGBM) with hyperparameter tuning
- **Week 4** — Final model selection and interactive web app deployment

## Why this matters

Heating and cooling are the largest contributors to building energy consumption. Features like compactness, surface area, wall area and glazing ratio strongly affect these loads — for example, compact buildings need less heating energy. Predicting the load from design inputs helps choose designs that consume less energy while maintaining comfort.

# Green Building Energy Efficiency

Predicts heating and cooling load of a building (ENB2012 dataset, Linear Regression).
Built with Python (Flask + scikit-learn). Edunet x Shell internship project by Aman Pandey.

## Run locally
    pip install -r requirements.txt
    python app.py          # http://127.0.0.1:5000

## Retrain (optional)
    pip install -r requirements-train.txt
    python train.py        # rewrites model.json

## Deploy
Import this repo on vercel.com (New Project) and click Deploy.

## API
    /api/predict?rc=0.76&sa=671.7&wa=318.5&ra=176.6&h=5.25&orient=3&ga=0.23&gad=1

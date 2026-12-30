"""Train Linear Regression on ENB2012 and save the results to model.json."""
import json
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.model_selection import train_test_split

df = pd.read_excel("data/ENB2012_data.xlsx")
X = df[[f"X{i}" for i in range(1, 9)]]
out = {}
for name, col in (("heat", "Y1"), ("cool", "Y2")):
    Xtr, Xte, ytr, yte = train_test_split(X, df[col], test_size=0.2, random_state=42)
    model = LinearRegression().fit(Xtr, ytr)
    pred = model.predict(Xte)
    out[name] = {
        "coef": [round(float(v), 5) for v in (model.intercept_, *model.coef_)],
        "test": [[round(float(a), 2), round(float(p), 2)] for a, p in zip(yte, pred)],
        "r2": round(float(r2_score(yte, pred)), 2),
        "rmse": round(float(mean_squared_error(yte, pred) ** 0.5), 1),
    }
    print(name, out[name]["coef"], "R2", out[name]["r2"], "RMSE", out[name]["rmse"])

with open("model.json", "w") as f:
    json.dump(out, f, separators=(",", ":"))

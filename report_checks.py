"""Reproduces the report's extra statistics and plain versions of Figures 2 and 3.
Run from the repository root:  pip install pandas matplotlib statsmodels lightgbm xgboost
                               python report_checks.py
"""
import numpy as np, pandas as pd, matplotlib.pyplot as plt
import xgboost as xgb
from lightgbm import LGBMRegressor
from statsmodels.tsa.stattools import adfuller, kpss

df = pd.read_csv("Ritvik/ie_datasets_combined.csv", parse_dates=["timestamp_utc"], index_col="timestamp_utc")
y = df["demand_mw"]
print(y.describe(), "\nSkew:", round(y.skew(), 2))

# Stationarity: level and first difference
for name, s in [("level", y), ("first difference", y.diff().dropna())]:
    print(name, "| ADF p:", adfuller(s, maxlag=48, autolag=None)[1],
          "| KPSS p:", kpss(s, nlags=48)[1])

# Same features and split as the final notebook
for k in (1, 24, 168):
    df[f"lag_{k}h"] = y.shift(k)
df["hour_sin"] = np.sin(2 * np.pi * df["hour"] / 24)
df["hour_cos"] = np.cos(2 * np.pi * df["hour"] / 24)
df["naive_weekly_change"] = y.shift(1) + y.shift(168) - y.shift(169)
data = df.dropna(subset=["lag_168h"])
features = ["lag_1h", "lag_24h", "lag_168h", "hour", "hour_sin", "hour_cos", "day_of_week",
            "month", "is_weekend", "is_holiday", "is_christmas_period"]
train, test = data[data.year <= 2024], data[data.year == 2025].copy()

lgb = LGBMRegressor(num_leaves=63, n_estimators=700, learning_rate=0.05, min_child_samples=20,
                    reg_lambda=1, random_state=42, n_jobs=4, verbosity=-1)
lgb.fit(train[features], train.demand_mw - train.lag_1h)
test["lgb"] = lgb.predict(test[features]) + test.lag_1h
xg = xgb.XGBRegressor(n_estimators=300, max_depth=6, learning_rate=0.05, random_state=42)
xg.fit(train[features], train.demand_mw)
test["xgb"] = xg.predict(test[features])

err = test.lgb - test.demand_mw
print("MAE", err.abs().mean(), "bias", err.mean(), "95th pct", err.abs().quantile(0.95), "max", err.abs().max())
print("Share within 2%:", (err.abs() / test.demand_mw < 0.02).mean())
for col in ["hour", "is_holiday", "is_christmas_period"]:
    print(err.abs().groupby(test[col]).mean().round(1))
print("Naive weekly-change MAE:", (test.naive_weekly_change - test.demand_mw).abs().mean())
print("Test hours above training max:", (test.demand_mw > train.demand_mw.max()).sum())

# Figures: daily demand and daily profile
day_type = np.where(df.is_holiday == 1, "Holiday", np.where(df.is_weekend == 1, "Weekend", "Weekday"))
fig, ax = plt.subplots(2, 1, figsize=(8, 7), layout="constrained")
y.resample("D").mean().plot(ax=ax[0], ylabel="Daily mean (MW)")
df.groupby(["hour", day_type]).demand_mw.mean().unstack().plot(ax=ax[1], ylabel="Mean (MW)")
fig.savefig("fig_eda.png", dpi=300)

# Figures: one week of predictions and error by hour
fig, ax = plt.subplots(2, 1, figsize=(8, 7), layout="constrained")
test.loc["2025-02-03":"2025-02-09", ["demand_mw", "lgb"]].plot(ax=ax[0], ylabel="MW")
pd.DataFrame({"XGBoost": (test.xgb - test.demand_mw).abs(), "LightGBM (change)": err.abs()}
             ).groupby(test.hour).mean().plot(ax=ax[1], ylabel="MAE (MW)")
fig.savefig("fig_results.png", dpi=300)
